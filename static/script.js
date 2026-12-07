
const inputText = document.getElementById("inputText");
const fileInput = document.getElementById("fileInput");
const summaryOutput = document.getElementById("summaryOutput");

const summarizeBtn = document.getElementById("summarizeBtn");
const loading = document.getElementById("loading");


// Display selected filename
fileInput.addEventListener("change", function () {

    const file = fileInput.files[0];

    document.getElementById("fileName").textContent =
        file ? file.name : "No file selected";

});


// Generate summary
async function summarizeText() {

    const text = inputText.value.trim();
    const file = fileInput.files[0];

    const length = document.getElementById("summaryLength").value;

    if (!text && !file) {
        alert("Please enter text or upload a file.");
        return;
    }

    summarizeBtn.disabled = true;
    loading.classList.remove("hidden");
    summaryOutput.textContent = "Generating summary...";

    try {

        let response;

        if (file) {

            const formData = new FormData();

            formData.append("file", file);
            formData.append("summary_length", length);

            response = await fetch("/upload", {
                method: "POST",
                body: formData
            });

        } else {

            const formData = new FormData();

            formData.append("text", text);
            formData.append("summary_length", length);

            response = await fetch("/summarize", {
                method: "POST",
                body: formData
            });

        }

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Summarization failed");
        }

        // Display summary
        summaryOutput.textContent = data.summary;

        // Display word counts
        document.getElementById("originalWords").textContent =
            data.original_words;

        document.getElementById("summaryWords").textContent =
            data.summary_words;

        // Calculate compression ratio
        const compression = data.original_words > 0
            ? ((1 - data.summary_words / data.original_words) * 100).toFixed(2)
            : 0;

        document.getElementById("compression").textContent =
            compression + "%";

    }

    catch (error) {

        summaryOutput.textContent = "Error: " + error.message;

    }

    finally {

        loading.classList.add("hidden");
        summarizeBtn.disabled = false;

    }

}
