
from fastapi import FastAPI, Form, File, UploadFile, HTTPException,Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from model.summarizer import summarize_text

from pypdf import PdfReader
from io import BytesIO


# Initialize FastAPI
app = FastAPI(title="AI Text Summarizer")


# Connect static and template folders
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


# Home page
@app.get("/", response_class=HTMLResponse)
async def home(request:Request):
    return templates.TemplateResponse(
        name="index.html",
        request= request
    )


# Text summarization endpoint
@app.post("/summarize")
async def summarize(
    text: str = Form(...),
    summary_length: str = Form("medium")
):

    try:

        summary = summarize_text(text, summary_length)

        return {
            "original_text": text,
            "summary": summary,
            "original_words": len(text.split()),
            "summary_words": len(summary.split())
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# File upload endpoint
@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    summary_length: str = Form("medium")
):

    content = await file.read()

    filename = file.filename.lower()

    # Extract text from PDF
    if filename.endswith(".pdf"):

        reader = PdfReader(BytesIO(content))

        extracted_text = ""

        for page in reader.pages:
            extracted_text += page.extract_text() or ""

    # Extract text from TXT
    elif filename.endswith(".txt"):

        extracted_text = content.decode("utf-8-sig")

    else:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

    if not extracted_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found in the uploaded file"
        )

    try:

        summary = summarize_text(
            extracted_text,
            summary_length
        )

        return {
            "filename": file.filename,
            "original_text": extracted_text,
            "summary": summary,
            "original_words": len(extracted_text.split()),
            "summary_words": len(summary.split())
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
