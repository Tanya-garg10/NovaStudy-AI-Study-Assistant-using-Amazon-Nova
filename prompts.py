def summary_prompt(text):
    return f"""
Summarize the following study material for students.

Provide:
1. Short summary
2. Key concepts
3. Important takeaways

Content:
{text}
"""

def mcq_prompt(text):
    return f"""
Generate 5 multiple-choice questions from the following content.

Each question must include:
Question
4 options
Correct answer

Content:
{text}
"""

def flashcard_prompt(text):
    return f"""
Create 5 flashcards from the following study content.

Format:
Q: question
A: answer

Content:
{text}
"""