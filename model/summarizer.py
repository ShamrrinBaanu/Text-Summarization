
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
import torch

MODEL_NAME = "facebook/bart-large-cnn"

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

# Select device
device = "cuda" if torch.cuda.is_available() else "cpu"

model.to(device)


def summarize_text(text, summary_length="medium"):

    if not text.strip():
        raise ValueError("Text cannot be empty")

    # Summary length configuration
    length_settings = {
        "short": (10, 35),
        "medium": (40, 90),
        "long": (70, 150)
    }

    min_len, max_len = length_settings.get(
        summary_length,
        length_settings["medium"]
    )

    # Tokenize input
    inputs = tokenizer(
        text,
        max_length=1024,
        truncation=True,
        return_tensors="pt"
    )

    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }

    # Generate summary
    with torch.inference_mode():

        summary_ids = model.generate(
    inputs["input_ids"],
    attention_mask=inputs["attention_mask"],
    min_length=min_len,
    max_length=max_len,
    num_beams=4,
    length_penalty=1.0,
    early_stopping=True,
    no_repeat_ngram_size=3
)
        

    # Decode summary
    summary = tokenizer.decode(
        summary_ids[0],
        skip_special_tokens=True
    )

    return summary
