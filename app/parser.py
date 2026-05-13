import pdfplumber


def extract_text_from_pdf(pdf_path):
    if not pdf_path:
        raise ValueError("PDF path is required.")

    text = ""

    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()

                if extracted:
                    text += extracted + "\n"
    except Exception as exc:
        raise RuntimeError(
            f"Could not read PDF: {pdf_path}"
        ) from exc

    if not text.strip():
        raise ValueError(
            f"No readable text found in PDF: {pdf_path}"
        )

    return text
