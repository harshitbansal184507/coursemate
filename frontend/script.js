const uploadBtn = document.getElementById("uploadBtn");
const pdfUpload = document.getElementById("pdfUpload");
const uploadStatus = document.getElementById("uploadStatus");
const askSection = document.getElementById("ask-section");
const questionInput = document.getElementById("questionInput");
const askBtn = document.getElementById("askBtn");
const answerArea = document.getElementById("answerArea");

uploadBtn.onclick = async () => {
  const file = pdfUpload.files[0];
  if (!file) return;
  const form = new FormData();
  form.append("file", file);
  uploadStatus.innerText = "Uploading...";
  const resp = await fetch("/upload_pdf/", {
    method: "POST",
    body: form,
  });
  const data = await resp.json();
  if (data.status === "success") {
    uploadStatus.innerText = `Uploaded ${data.file}, chunks: ${data.num_chunks}`;
    askSection.style.display = "block";
  } else {
    uploadStatus.innerText = "Upload failed";
  }
};

askBtn.onclick = async () => {
  const question = questionInput.value;
  answerArea.innerText = "Thinking…";
  const resp = await fetch("/query/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question }),
  });
  const data = await resp.json();
  if (data.answer) {
    answerArea.innerHTML = `<p>${
      data.answer
    }</p><p><strong>Sources:</strong> Pages ${data.sources.join(", ")}</p>`;
  } else {
    answerArea.innerText = "No answer received";
  }
};
