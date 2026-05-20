# 🛡️ Phishing Email Detection Model

A machine learning-based web application that detects phishing emails using Python, Flask, and Scikit-learn. The model analyzes email content and classifies messages as either **Phishing** or **Safe**.

## 🚀 Features

- Phishing email detection using Machine Learning
- TF-IDF text vectorization
- Email classification (Phishing / Safe)
- Accuracy and confusion matrix evaluation
- Modern web-based UI
- Real-time email analysis

## 🛠️ Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- HTML
- CSS

## 📂 Project Structure

```bash
phishing_detector/
│
├── app.py
├── train_model.py
├── emails.csv
├── phishing_model.pkl
├── vectorizer.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
```

## ⚙️ Run the Project

### Install Dependencies

```bash
pip install flask pandas scikit-learn joblib
```

### Train Model

```bash
python train_model.py
```

### Run Flask App

```bash
python app.py
```

Open in browser:

```bash
http://127.0.0.1:5000
```

## 🔐 Machine Learning Concepts Used

- Text Classification
- TF-IDF Vectorization
- Naive Bayes Algorithm
- Model Training & Prediction
- Confusion Matrix Evaluation

## 👨‍💻 Author

**Naveen R**  
Cyber Security Intern @ Thiranex
