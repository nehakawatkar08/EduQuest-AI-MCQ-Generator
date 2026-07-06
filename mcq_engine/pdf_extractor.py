import pdfplumber


def extract_text(pdf_path):
    full_text = ""

    try:
        with pdfplumber.open(pdf_path) as pdf:

            for page_num, page in enumerate(pdf.pages, start=1):

                text = page.extract_text()

                if text:
                    full_text += text + "\n"

        return full_text

    except Exception as e:
        print("Error:", e)
        return ""
