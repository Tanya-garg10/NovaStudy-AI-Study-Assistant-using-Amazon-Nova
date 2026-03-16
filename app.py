import streamlit as st
from pdf_reader import extract_text
from prompts import summary_prompt, mcq_prompt, flashcard_prompt
from nova_client import ask_nova

st.title("NovaStudy – AI Study Assistant")

uploaded_file = st.file_uploader("Upload Study PDF", type=["pdf"])

if uploaded_file:

    text = extract_text(uploaded_file)

    if st.button("Generate Study Materials"):

        st.write("Generating summary...")

        summary = ask_nova(summary_prompt(text[:4000]))
        mcqs = ask_nova(mcq_prompt(text[:4000]))
        flashcards = ask_nova(flashcard_prompt(text[:4000]))

        tab1, tab2, tab3 = st.tabs(["Summary", "MCQs", "Flashcards"])

        with tab1:
            st.write(summary)

        with tab2:
            st.write(mcqs)

        with tab3:
            st.write(flashcards)