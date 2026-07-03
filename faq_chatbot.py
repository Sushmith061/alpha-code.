import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

questions = [
    "What is Python?",
    "What is AI?",
    "Who developed Python?",
    "What is Machine Learning?",
    "What is Deep Learning?"
]

answers = [
    "Python is a programming language.",
    "AI stands for Artificial Intelligence.",
    "Python was developed by Guido van Rossum.",
    "Machine Learning is a branch of AI.",
    "Deep Learning is a part of Machine Learning that uses neural networks."
]

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

st.title("🤖 FAQ Chatbot")

user_question = st.text_input("Ask your question:")

if st.button("Get Answer"):
    user_vector = vectorizer.transform([user_question])
    similarity = cosine_similarity(user_vector, question_vectors)
    index = similarity.argmax()

    st.success(answers[index])