# 🎓 AI GPA Predictor

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python">
  <img src="https://img.shields.io/badge/Streamlit-Web_App-red?logo=streamlit">
  <img src="https://img.shields.io/badge/Scikit--Learn-Machine_Learning-orange?logo=scikitlearn">
  <img src="https://img.shields.io/badge/KNN-Regressor-success">
  <img src="https://img.shields.io/badge/NumPy-Numerical_Computing-blue?logo=numpy">
  <img src="https://img.shields.io/badge/License-MIT-green">
</p>

---

# 📖 Overview

The **AI GPA Predictor** is a Machine Learning web application that predicts a student's **Grade Point Average (GPA)** based on academic, behavioral, and extracurricular factors.

The application is built using a **K-Nearest Neighbors (KNN) Regressor** and deployed with **Streamlit**, providing an intuitive interface for users to enter student information and receive instant GPA predictions.

This project demonstrates the complete machine learning workflow, from preprocessing and model training to deployment as an interactive web application.

---

# ✨ Features

- 🎓 Predict student GPA instantly
- 🧠 Machine Learning-powered predictions
- 🚀 Interactive Streamlit web interface
- 🎨 Futuristic neon-themed UI
- 📊 Automatic feature scaling using StandardScaler
- ⚡ Fast and responsive prediction system

---

# 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| ML Algorithm | K-Nearest Neighbors (KNN) Regressor |
| Data Processing | NumPy |
| Web Framework | Streamlit |
| Model Storage | Pickle |

---

# 📂 Project Structure

```
gpa-predictor-app/
│
├── app.py
├── requirements.txt
├── README.md
│
├── knn_gpa_model.pkl
├── scaler.pkl
│
└── .streamlit/
    └── config.toml
```

---

# 📊 Input Features

The model predicts GPA using the following student attributes:

- Age
- Weekly Study Time
- Number of Absences
- Tutoring Support
- Parental Support
- Participation in Extracurricular Activities
- Sports Participation
- Music Participation
- Grade Class

---

# ⚙️ How It Works

1. User enters student information.
2. Input features are collected through the Streamlit sidebar.
3. The data is scaled using a trained **StandardScaler**.
4. The processed input is passed to the trained **KNN Regressor**.
5. The model predicts the student's GPA.
6. The predicted GPA is displayed instantly.

---

# 🧠 Machine Learning Pipeline

### Data Preprocessing

- Feature Selection
- Feature Scaling using StandardScaler

### Model

The prediction model is based on:

- **K-Nearest Neighbors (KNN) Regressor**

The trained model and scaler are stored using Pickle for deployment.

---

# 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/Shashwatsoni06/gpa-predictor-app.git
```

### Navigate to the Project

```bash
cd gpa-predictor-app
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

# 📦 Dependencies

- Streamlit
- NumPy
- Scikit-learn
- Pandas

Install all required packages using:

```bash
pip install -r requirements.txt
```

---

# 📸 Application Preview

### 🏠 Home Screen

> <img width="2878" height="1428" alt="image" src="https://github.com/user-attachments/assets/f2e10872-3754-4fa0-8874-2f01f7217cd9" />


---

### 📈 GPA Prediction Result

> <img width="2872" height="1460" alt="image" src="https://github.com/user-attachments/assets/ea4bf47b-d400-4f4b-93cb-1a3db04faf2f" />


---

# 💡 Learning Outcomes

This project helped me gain practical experience in:

- Regression-based Machine Learning
- K-Nearest Neighbors (KNN)
- Feature Scaling
- Model Serialization using Pickle
- Streamlit Deployment
- Building Interactive ML Applications

---

# 🔮 Future Improvements

- Compare multiple regression models (Random Forest, XGBoost, CatBoost)
- Feature importance analysis
- Data visualization dashboard
- REST API integration
- Cloud deployment (AWS, Hugging Face, Render)
- User authentication
- Batch GPA prediction from CSV files

---

# 🤝 Contributing

Contributions are welcome!

If you'd like to improve this project:

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

# 👨‍💻 Author

**Shashwat Soni**

- 💼 LinkedIn: https://www.linkedin.com/in/shashwat-soni/
- 💻 GitHub: https://github.com/Shashwatsoni06

  Live Demo: https://gpa-predictor-app-yib36mepd7bnvd92hn4cas.streamlit.app/

---

# ⭐ Support

If you found this project useful:

- ⭐ Star this repository
- 🍴 Fork it
- 📢 Share it with others

---

<p align="center">

**Built with ❤️ using Python, Scikit-learn, KNN Regressor & Streamlit**

</p>
