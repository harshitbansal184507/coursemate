from fastapi import FastAPI, UploadFile, File
import uvicorn
import os
from ingestion.pdf_parser import extract_text_by_page
from ingestion.chunker    import chunk_text
from ingestion.embedder   import get_embedder, embed_chunks , embed_query
from ingestion.vector_store import build_index, load_index, retrieve_top_k
from rag_engine          import build_prompt, call_groq

app = FastAPI()

@app.post("/upload_pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    # save
    file_location = f"data/uploads/{file.filename}"
    with open(file_location, "wb") as f:
        f.write(await file.read())
    # process
    pages     = extract_text_by_page(file_location)
    chunks    = chunk_text(pages, chunk_size=150)
    embed_model = get_embedder()
    embeddings  = embed_chunks(chunks, embed_model)
    index = build_index(embeddings, chunks)
    return {"status": "success", "file": file.filename, "num_chunks": len(chunks)}

@app.post("/query/")
async def query(question: str):
    index, chunks = load_index()
    if index is None:
        return {"error": "No index available. Upload a PDF first."}
    
    embed_model = get_embedder()
    query_emb   = embed_query(question, embed_model)  # ✅ fixed
    top_chunks  = retrieve_top_k(query_emb, index, chunks, k=3)

    prompt      = build_prompt(question, top_chunks)
    answer      = call_groq(prompt)
    
    sources     = sorted({c["page_num"] for c in top_chunks})

    return {"answer": answer, "sources": sources}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
