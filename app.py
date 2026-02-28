import streamlit as st
import numpy as np
import pickle

# Page Config
st.set_page_config(
    page_title="Futuristic GPA Predictor",
    page_icon="🚀",
    layout="wide"
)

# Custom CSS (Futuristic Neon UI)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

.main-title {
    font-size: 40px;
    font-weight: 700;
    text-align: center;
    color: #00F5FF;
}

.card {
    background: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    box-shadow: 0 0 20px rgba(0,255,255,0.3);
}

.prediction-box {
    font-size: 28px;
    font-weight: bold;
    color: #00FFAA;
    text-align: center;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# Load Model
model = pickle.load(open('knn_gpa_model.pkl', 'rb'))

try:
    scaler = pickle.load(open('scaler.pkl', 'rb'))
    use_scaler = True
except:
    use_scaler = False


# Title
st.markdown('<p class="main-title">🎓 AI GPA Predictor</p>', unsafe_allow_html=True)
st.write("Advanced KNN Regression Model for Student Performance Prediction")
st.markdown("---")


# Sidebar Controls
st.sidebar.header("⚙️ Student Inputs")

Age = st.sidebar.slider("Age", 15, 25, 18)
StudyTimeWeekly = st.sidebar.slider("Study Time Weekly (Hours)", 0, 40, 10)
Absences = st.sidebar.slider("Absences", 0, 50, 5)
Tutoring = st.sidebar.selectbox("Tutoring", [0, 1])
ParentalSupport = st.sidebar.slider("Parental Support (0-4)", 0, 4, 2)
Extracurricular = st.sidebar.selectbox("Extracurricular", [0, 1])
Sports = st.sidebar.selectbox("Sports", [0, 1])
Music = st.sidebar.selectbox("Music", [0, 1])
GradeClass = st.sidebar.slider("Grade Class (1-4)", 1, 4, 2)


# Input Data
input_data = np.array([[Age,
                        StudyTimeWeekly,
                        Absences,
                        Tutoring,
                        ParentalSupport,
                        Extracurricular,
                        Sports,
                        Music,
                        GradeClass]])

if use_scaler:
    input_data = scaler.transform(input_data)


# Center Card
st.markdown('<div class="card">', unsafe_allow_html=True)

if st.button("🚀 Predict GPA"):
    prediction = model.predict(input_data)
    st.markdown(f'<div class="prediction-box">Predicted GPA: {round(prediction[0],2)}</div>',
                unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)