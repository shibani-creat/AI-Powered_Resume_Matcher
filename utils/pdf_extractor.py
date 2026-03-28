import PyPDF2

def extract_text_from_pdf(filepath):
    """
    Extracts raw text from a PDF file using PyPDF2.
    """
    text = ""
    with open(filepath, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
    return text.strip()
