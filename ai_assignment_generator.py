
import os
import re
import random

# Optional libraries
try:
    import spacy
    nlp = spacy.load("en_core_web_sm")
except Exception:
    nlp = None

TOPIC_DATABASE = {
    "Python": {
        "objectives": [
            "Understand Python basics",
            "Learn variables and data types",
            "Practice loops and functions"
        ],
        "questions": [
            "What is Python?",
            "Explain variables in Python.",
            "Give an example of loops.",
            "How are functions used in programming?"
        ],
        "solutions": [
            "Python is a high-level programming language.",
            "Variables are used to store data.",
            "Loops repeat a block of code.",
            "Functions are reusable blocks of code."
        ],
        "problem": "Create an assignment to understand Python programming basics."
    },

    "Machine Learning": {
        "objectives": [
            "Understand machine learning basics",
            "Learn supervised learning",
            "Understand prediction models"
        ],
        "questions": [
            "What is Machine Learning?",
            "Explain supervised learning.",
            "Describe an application of classification.",
            "What are the advantages of regression?"
        ],
        "solutions": [
            "Machine Learning enables computers to learn from data.",
            "Supervised learning uses labelled training data.",
            "Classification predicts categories or classes.",
            "Regression is used to predict numerical values."
        ],
        "problem": "Create an assignment to understand machine learning concepts."
    },

    "Data Science": {
        "objectives": [
            "Understand data science concepts",
            "Learn data cleaning",
            "Practice data visualization"
        ],
        "questions": [
            "What is Data Science?",
            "Explain data cleaning.",
            "What is data visualization?",
            "Explain exploratory data analysis."
        ],
        "solutions": [
            "Data Science extracts useful information from data.",
            "Data cleaning removes errors and missing values.",
            "Data visualization presents data using charts.",
            "EDA helps understand patterns in a dataset."
        ],
        "problem": "Create an assignment to learn data analysis techniques."
    },

    "Deep Learning": {
        "objectives": [
            "Understand neural networks",
            "Learn deep learning concepts",
            "Explore CNN and transformers"
        ],
        "questions": [
            "What is Deep Learning?",
            "Explain how neural networks work.",
            "Describe an application of CNN.",
            "What are the benefits of transformers?"
        ],
        "solutions": [
            "Deep Learning uses multi-layer neural networks.",
            "Neural networks learn patterns from data.",
            "CNNs are commonly used in image recognition.",
            "Transformers are useful for processing sequences."
        ],
        "problem": "Create an assignment to understand deep learning concepts."
    }
}


def extract_unique_keywords(text):
    if nlp:
        doc = nlp(text)
        words = [
            token.text.lower()
            for token in doc
            if token.is_alpha and not token.is_stop
        ]
    else:
        stop_words = {
            "the", "is", "are", "what", "how", "and",
            "in", "of", "to", "a", "an", "for", "used"
        }
        words = [
            word.lower()
            for word in re.findall(r"\b[a-zA-Z]+\b", text)
            if word.lower() not in stop_words
        ]

    return list(dict.fromkeys(words))


def generate_final_questions(topic):
    if topic not in TOPIC_DATABASE:
        raise ValueError("Topic not found.")

    return TOPIC_DATABASE[topic]["questions"]


def generate_assignment_report(topic):
    if topic not in TOPIC_DATABASE:
        raise ValueError("Topic not found.")

    data = TOPIC_DATABASE[topic]
    questions = generate_final_questions(topic)

    difficulty = [
        "Beginner",
        "Beginner",
        "Intermediate",
        "Intermediate"
    ]

    report = []
    report.append("=" * 45)
    report.append("AI ASSIGNMENT GENERATOR")
    report.append("=" * 45)
    report.append("Topic: " + topic)

    report.append("\nPROBLEM STATEMENT:")
    report.append(data["problem"])

    report.append("\nLEARNING OBJECTIVES:")
    for objective in data["objectives"]:
        report.append("- " + objective)

    report.append("\nASSIGNMENT QUESTIONS:")
    for i, question in enumerate(questions):
        report.append(str(i + 1) + ". " + question)

    report.append("\nSAMPLE SOLUTIONS:")
    for i, solution in enumerate(data["solutions"]):
        report.append(str(i + 1) + ". " + solution)

    report.append("\nDIFFICULTY TAGS:")
    for i, level in enumerate(difficulty):
        report.append("Question " + str(i + 1) + ": " + level)

    report.append("\nASSESSMENT RUBRIC:")
    report.append("Understanding: 30")
    report.append("Accuracy: 30")
    report.append("Practical Application: 25")
    report.append("Presentation: 15")
    report.append("Total: 100 marks")

    keywords = extract_unique_keywords(
        topic + " " + " ".join(questions)
    )

    report.append("\nNLP KEYWORDS:")
    report.append(str(keywords))

    report.append("\nAssignment report generated successfully!")

    return "\n".join(report)


def generate_updated_report(topic):
    print(generate_assignment_report(topic))


def export_updated_txt(topic):
    content = generate_assignment_report(topic)
    filename = topic.lower().replace(" ", "_") + "_updated_assignment.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)

    print("TXT file created:", filename)


def export_updated_pdf(topic):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
    except ImportError:
        print("Install reportlab to export PDF.")
        return

    content = generate_assignment_report(topic)
    filename = topic.lower().replace(" ", "_") + "_updated_assignment.pdf"

    pdf = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    y = height - 50

    for line in content.split("\n"):
        if y < 50:
            pdf.showPage()
            y = height - 50

        pdf.drawString(45, y, line[:100])
        y -= 18

    pdf.save()
    print("PDF file created:", filename)


def export_updated_docx(topic):
    try:
        from docx import Document
    except ImportError:
        print("Install python-docx to export DOCX.")
        return

    content = generate_assignment_report(topic)
    filename = topic.lower().replace(" ", "_") + "_updated_assignment.docx"

    document = Document()
    document.add_heading("AI Assignment Generator", 0)

    for line in content.split("\n"):
        document.add_paragraph(line)

    document.save(filename)
    print("DOCX file created:", filename)


def export_assignment_menu(topic, format_choice):
    if format_choice.lower() == "pdf":
        export_updated_pdf(topic)
    elif format_choice.lower() == "docx":
        export_updated_docx(topic)
    elif format_choice.lower() == "txt":
        export_updated_txt(topic)
    else:
        print("Choose PDF, DOCX or TXT.")


if __name__ == "__main__":
    print(generate_assignment_report("Python"))
