import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.title("🛒 Fake Review Detection System")

review = st.text_area("Enter a product review")

if st.button("Check Review"):
    if review.strip() == "":
        st.warning("Please enter a review")
    else:
        review_vector = vectorizer.transform([review])
        prediction = model.predict(review_vector)

        if prediction[0] == 1:
            st.error("❌ Fake Review Detected")
        else:
            st.success("✅ Genuine Review")