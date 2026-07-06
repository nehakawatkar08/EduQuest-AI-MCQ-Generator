from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_question_pdf(
        mcqs,
        file_path,
        title="Question Paper"
):
    doc = SimpleDocTemplate(file_path)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            title,
            styles["Title"]
        )
    )

    elements.append(
        Paragraph(
            f"Total Questions: {mcqs.count()}",
            styles["Normal"]
        )
    )
    elements.append(
        Paragraph(
            "Choose the most appropriate answer.",
            styles["Normal"]
        )
    )
    elements.append(
        Spacer(1, 20)
    )

    for index, mcq in enumerate(mcqs, start=1):
        elements.append(
            Paragraph(
                f"{index}. {mcq.question}",
                styles["Normal"]
            )
        )

        elements.append(
            Paragraph(
                f"A. {mcq.option_a}",
                styles["Normal"]
            )
        )

        elements.append(
            Paragraph(
                f"B. {mcq.option_b}",
                styles["Normal"]
            )
        )

        elements.append(
            Paragraph(
                f"C. {mcq.option_c}",
                styles["Normal"]
            )
        )

        elements.append(
            Paragraph(
                f"D. {mcq.option_d}",
                styles["Normal"]
            )
        )

        elements.append(
            Spacer(1, 10)
        )

    doc.build(elements)


def generate_answer_key_pdf(
    mcqs,
    file_path,
    title="Answer Key"
):

    doc = SimpleDocTemplate(file_path)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            title,
            styles["Title"]
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    for index, mcq in enumerate(mcqs, start=1):

        elements.append(
            Paragraph(
                f"{index}. {mcq.question}",
                styles["Heading4"]
            )
        )

        elements.append(
            Paragraph(
                f"A. {mcq.option_a}",
                styles["Normal"]
            )
        )

        elements.append(
            Paragraph(
                f"B. {mcq.option_b}",
                styles["Normal"]
            )
        )

        elements.append(
            Paragraph(
                f"C. {mcq.option_c}",
                styles["Normal"]
            )
        )

        elements.append(
            Paragraph(
                f"D. {mcq.option_d}",
                styles["Normal"]
            )
        )

        elements.append(
            Spacer(1, 13)
        )

        elements.append(
            Paragraph(
                f"<b>Correct Answer:</b> {mcq.correct_answer}",
                styles["Normal"]
            )
        )

        elements.append(
            Spacer(1, 15)
        )
        elements.append(
            Paragraph(
                "------------------------------------------------------",
                styles["Normal"]
            )
        )

    doc.build(elements)
