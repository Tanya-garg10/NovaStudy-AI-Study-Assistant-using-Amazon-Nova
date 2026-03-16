# NovaStudy – AI Study Assistant

NovaStudy is an AI-powered study assistant that helps students transform long study materials into structured learning resources such as summaries, key points, quizzes, and flashcards.

The project uses **Amazon Nova Foundation Models** to analyze uploaded documents and generate useful study content automatically.

## Problem

Students often spend a lot of time reading long PDFs, lecture notes, and documents to create summaries and revision materials.  
This process is repetitive and time-consuming.

## Solution

NovaStudy simplifies the learning process by automatically converting study materials into:

- concise summaries
- key concepts
- multiple-choice quizzes
- flashcards for quick revision

Students can upload a document and instantly receive structured study resources.

## Features

- Upload study documents (PDF)
- AI-powered summary generation
- Key concepts extraction
- Automatic MCQ generation
- Flashcard creation
- Simple interactive interface

## Tech Stack

- Python
- Streamlit
- Amazon Nova Foundation Models
- Amazon Bedrock
- boto3
- PyPDF2
- Natural Language Processing

## How It Works

1. The user uploads a study document (PDF).
2. The system extracts text from the document.
3. The extracted content is processed using Amazon Nova models.
4. The AI generates summaries, key concepts, quizzes, and flashcards.
5. Results are displayed in the Streamlit dashboard.

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/novastudy-ai.git
cd novastudy-ai
````

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Future Improvements

* Voice-based tutoring
* Multilingual learning support
* AI study planner
* Document Q&A system
* Mobile app integration

## Hackathon

This project was built for the **Amazon Nova AI Hackathon**.

## Author

Tanya Garg

