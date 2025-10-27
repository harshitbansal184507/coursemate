def chunk_text(pages: list[dict], chunk_size: int = 150) -> list[dict]:
    """Split page text into chunks of approx chunk_size words. Return chunks list with metadata."""
    chunks = []
    for page in pages:
        words = page["text"].split()
        for i in range(0, len(words), chunk_size):
            chunk_words = words[i : i + chunk_size]
            chunk_text = " ".join(chunk_words)
            chunks.append({
                "page_num": page["page_num"],
                "text": chunk_text,
            })
    return chunks
