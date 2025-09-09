import streamlit as st
from transformers import pipeline

summarizer = pipeline("summarization")

st.title("Text Summarizer")
text = st.text_area("Enter text to summarize")
if st.button("Summarize"):
    summary = summarizer(text, max_length=50, min_length=25, do_sample=False)
    st.write(summary[0]['summary_text'])
