from mcq_engine.engine import generate_mcqs


def generate_mcqs_from_pdf(pdf_path):

    mcqs = generate_mcqs(
        pdf_path
    )

    return mcqs