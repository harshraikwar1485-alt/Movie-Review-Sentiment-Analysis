# 🎬 Movie Review Sentiment Analysis

A Machine Learning project that predicts whether a movie review is **Positive** or **Negative** using **TF-IDF Vectorization** and **Logistic Regression**. The project includes an interactive **Streamlit** web application for real-time sentiment prediction.

---

## 🚀 Features

* Predicts Positive or Negative sentiment from movie reviews
* Uses TF-IDF Vectorization for text feature extraction
* Logistic Regression classifier
* Interactive Streamlit web application
* Displays prediction confidence
* Simple and beginner-friendly implementation

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Scikit-learn
* Pandas
* NumPy
* Matplotlib
* Seaborn

---

## 📂 Project Structure

```text
Movie-Review-Sentiment-Analysis/
│
├── app.py
├── train_model.py
├── sentiment_model.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
└── screenshots/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Movie-Review-Sentiment-Analysis.git
```

### 2. Open the project folder

```bash
cd Movie-Review-Sentiment-Analysis
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

## 🧠 Machine Learning Workflow

1. Create the movie review dataset
2. Split the dataset into training and testing sets
3. Convert text using TF-IDF Vectorization
4. Train a Logistic Regression model
5. Evaluate model performance
6. Save the trained model and vectorizer
7. Predict sentiment for new movie reviews

---

## 📊 Model Information

| Item               | Details                    |
| ------------------ | -------------------------- |
| Algorithm          | Logistic Regression        |
| Feature Extraction | TF-IDF Vectorizer          |
| Problem Type       | Binary Text Classification |
| Classes            | Positive / Negative        |

---

## 💬 Example

**Input**

> The movie was absolutely fantastic with brilliant acting.

**Output**

> **Prediction:** Positive 😊

> **Confidence:** 98.7%

---

## 📸 Screenshots

Add screenshots of your Streamlit application inside the `screenshots` folder and display them here.

Example:

```markdown
![Home Page](screenshots/home.png)
```

---

## 🔮 Future Improvements

* Support Neutral sentiment
* Train on a larger real-world dataset
* Deploy the application online
* Improve the user interface
* Add review history
* Display confidence charts

---

## 👨‍💻 Author

**Harsh **

GitHub: https://github.com/YOUR_USERNAME

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
