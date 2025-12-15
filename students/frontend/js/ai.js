async function generateQuestions() {
    const fileInput = document.getElementById("pdfFile");
    const count = document.getElementById("count").value || 5;

    if (!fileInput.files.length) {
        alert("Please select a PDF file");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);
    formData.append("count", count);

    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/ai/generate-questions",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();
        console.log("AI RESPONSE:", data);

        if (!data.success) {
            alert("Failed to generate questions");
            return;
        }

        // TODO: render questions in UI
    } catch (err) {
        console.error("FETCH ERROR:", err);
        alert("Server not reachable. Is backend running?");
    }
}