import streamlit as st
import pickle

# -------------------------------
# Load Model and Vectorizer
# -------------------------------
with open("sentiment_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# -------------------------------
# Prediction Function
# -------------------------------
def predict_sentiment(review):
    review_vector = vectorizer.transform([review])
    prediction = model.predict(review_vector)[0]
    confidence = model.predict_proba(review_vector).max()

    if prediction == 1:
        sentiment = "Positive 😊"
    else:
        sentiment = "Negative 😞"

    return sentiment, confidence

# -------------------------------
# Streamlit Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Movie Review Sentiment Analysis",
    page_icon="🎬",
    layout="centered"
)

# -------------------------------
# Title
# -------------------------------
st.title("🎬 Movie Review Sentiment Analysis")
st.write(
    "Enter a movie review below and the AI model will predict whether it is **Positive** or **Negative**."
)

# -------------------------------
# Text Input
# -------------------------------
review = st.text_area(
    "Enter Movie Review",
    height=150,
    placeholder="Example: The movie was absolutely fantastic!"
)

# -------------------------------
# Predict Button
# -------------------------------
if st.button("Predict Sentiment"):

    if review.strip() == "":
        st.warning("Please enter a movie review.")
    else:
        sentiment, confidence = predict_sentiment(review)

        if "Positive" in sentiment:
            st.success(f"Prediction: {sentiment}")
        else:
            st.error(f"Prediction: {sentiment}")

        st.metric(
            label="Confidence",
            value=f"{confidence*100:.2f}%"
        )

# -------------------------------
# Example Reviews
# -------------------------------
st.markdown("---")
st.subheader("Try These Examples")

examples = [
    "The movie was absolutely fantastic!",
    "The acting was excellent and I loved the story.",
    "This movie was boring and disappointing.",
    "It was a complete waste of time.",
    "Amazing direction and brilliant acting."
]

for ex in examples:
    st.write("•", ex)

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption("Built with Streamlit | Logistic Regression + TF-IDF")