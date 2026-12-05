
import streamlit as st
from question_model import generate_questions

st.set_page_config(page_title="Automatic Question Generator")

st.title("Automatic Question Generator using NLP")
st.write("Generate questions from your study materials.")

text = st.text_area("Enter your paragraph")
answer = st.text_input("Enter the answer")

if st.button("Generate Question"):
    if text and answer:
        with st.spinner("Generating question..."):
            question = generate_questions(text, answer)
        st.success("Generated Question")
        st.write(question)
    else:
        st.warning("Please enter both text and answer.")
