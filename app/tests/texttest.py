from app.services.text_extractor import extract_text_from_pdf

text = extract_text_from_pdf(
    "uploads/resumes/07de7213-8ca7-40d8-bec1-81681dbc23d1.pdf"
)

print(text)