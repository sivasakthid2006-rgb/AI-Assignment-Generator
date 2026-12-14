
# AI Assignment Generator

## Project Overview
The AI Assignment Generator is a Python-based project that creates educational assignments for different technical topics.

It generates assignment questions, learning objectives, sample solutions, difficulty levels and assessment rubrics.

## Supported Topics
- Python
- Machine Learning
- Data Science
- Deep Learning

## Features
1. Dynamic assignment question generation
2. Learning objectives
3. Problem statement generation
4. Sample solutions
5. Difficulty tagging
6. Assessment rubric (100 marks)
7. NLP keyword extraction using spaCy with a fallback method
8. PDF export
9. DOCX export
10. TXT export

## Technologies Used
- Python
- spaCy
- Natural Language Processing (NLP)
- ReportLab
- python-docx

## Installation

Install the required packages:

```bash
pip install spacy reportlab python-docx
```

For spaCy English NLP support:

```bash
python -m spacy download en_core_web_sm
```

## How to Run

Run the Python file:

```bash
python ai_assignment_generator.py
```

The default example generates a Python assignment report.

## Exporting Assignments

Import the project module and select a topic:

```python
import ai_assignment_generator as project

print(project.generate_assignment_report("Python"))

project.export_updated_pdf("Python")
project.export_updated_docx("Python")
project.export_updated_txt("Python")
```

Supported topics are Python, Machine Learning, Data Science and Deep Learning.

## Project Purpose
This project demonstrates how Python and NLP techniques can support automated assignment generation for learning and training platforms.
