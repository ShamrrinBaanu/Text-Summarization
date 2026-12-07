# AI Text Summarizer using Hugging Face BART

An AI-powered text summarization web application built using **Python, FastAPI, and Hugging Face Transformers**. It uses the pretrained `facebook/bart-large-cnn` model to generate concise summaries from user-provided text and uploaded PDF or TXT documents.

Users can choose between short, medium, and long summaries based on their requirements.

## Features

- **Text Summarization:** Summarize text entered directly by the user.
- **PDF Summarization:** Upload PDF documents and extract their text for summarization.
- **TXT Summarization:** Upload text files and generate summaries.
- **Summary Length Selection:** Choose between short, medium, and long summaries.
- **Word Count:** Displays the original and summarized word counts.
- **AI-Powered Summarization:** Uses the pretrained BART model from Hugging Face.
- **GPU Support:** Automatically uses a CUDA-compatible GPU when available; otherwise, it uses the CPU.
- **Web Interface:** Provides a user-friendly interface for summarization.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend API development |
| Hugging Face Transformers | Loading and using the pretrained model |
| BART (facebook/bart-large-cnn) | Text summarization |
| PyTorch | Deep learning framework |
| PyPDF | Extracting text from PDF files |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend interactions |
| Jinja2 | HTML template rendering |

## Model Used

**Model:** `facebook/bart-large-cnn`

BART (Bidirectional and Auto-Regressive Transformers) is a sequence-to-sequence transformer model developed by Facebook AI.

The model is pretrained and fine-tuned for summarization using the CNN/DailyMail dataset.

It consists of:
- **Encoder:** Processes and understands the input text.
- **Decoder:** Generates the summarized text.

The Hugging Face Transformers library is used to load the pretrained model and tokenizer.

[View BART Model on Hugging Face](https://huggingface.co/facebook/bart-large-cnn)

## Project Structure

```text
AI-Text-Summarizer/
│
├── main.py
│
├── model/
│   └── summarizer.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── requirements.txt
│
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ShamrrinBaanu/Text-Summarization
```

### 2. Navigate to the Project Directory

```bash
cd AI-Text-Summarizer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
uvicorn main:app --reload
```

### 7. Open the Application

Visit the following URL in your browser:

```text
http://127.0.0.1:8000
```

The FastAPI documentation is also available at:

```text
http://127.0.0.1:8000/docs
```

## How It Works

The application follows these steps to generate summaries:

1. The user enters text or uploads a PDF/TXT file.
2. FastAPI receives the input through the appropriate API endpoint.
3. For uploaded documents, the application extracts readable text using PyPDF or Python's file decoding functionality.
4. The extracted or entered text is passed to the summarization function.
5. The Hugging Face tokenizer converts the input text into numerical tokens.
6. The pretrained BART model processes the tokens and generates a summary.
7. The tokenizer converts the generated token IDs back into readable text.
8. FastAPI returns the summary and word counts to the frontend.
9. The frontend displays the original text and generated summary.

## Summary Length Configuration

The application provides three summary length options:

| Summary Type | Minimum Tokens | Maximum Tokens |
|---|---:|---:|
| Short | 10 | 35 |
| Medium | 40 | 90 |
| Long | 70 | 150 |

*Note: These values represent model generation token limits, not exact word counts.*

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays the home page |
| POST | `/summarize` | Summarizes user-entered text |
| POST | `/upload` | Uploads and summarizes PDF or TXT files |

### Example API Response

```json
{
    "original_text": "Artificial intelligence is transforming...",
    "summary": "Artificial intelligence is changing...",
    "original_words": 500,
    "summary_words": 75
}
```


## Author

Developed as an AI-based text summarization project using Python and Hugging Face Transformers.
