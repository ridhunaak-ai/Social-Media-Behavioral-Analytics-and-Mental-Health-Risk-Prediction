# Gen Z Social Media Behavioral Analytics and Mental Health Risk Prediction System

## Overview
This project is a full-stack machine learning system designed to predict mental health risk levels based on social media behavior, lifestyle patterns, and psychological indicators. It provides real-time predictions through a Streamlit-based web interface and uses a FastAPI backend for model inference.

The system also integrates SHAP for explainable AI and stores prediction history in a MySQL database for analysis.

---

## Features
- Real-time mental health risk prediction
- Machine learning classification model
- Streamlit interactive user interface
- FastAPI REST API for model inference
- SHAP explainability for model transparency
- MySQL database integration for storing predictions
- Behavioral analytics using digital lifestyle data

---

## System Architecture
User Input (Streamlit Frontend)
→ FastAPI Backend (/predict endpoint)
→ Machine Learning Model Inference
→ SHAP Explanation Generation
→ Prediction Response
→ Display in Streamlit + Store in MySQL

---

## Input Features
- Age
- Gender
- Daily Screen Time Hours
- Social Media Usage Hours
- Sleep Hours
- Stress Level
- Productivity Score
- Academic Performance
- Anxiety Level
- Exercise Hours Per Week
- Night Usage
- Cyberbullying Experience
- Relationship Status

---

## API Details

### Endpoint
POST /predict

### Request Body (JSON)
{
  "Age": 20,
  "Gender": 1,
  "Daily_Screen_Time_Hours": 5,
  "Social_Media_Hours": 4,
  "Sleep_Hours": 7,
  "Stress_Level": 6,
  "Productivity_Score": 70,
  "Academic_Performance": 75,
  "Anxiety_Level": 5,
  "Exercise_Hours_Per_Week": 3,
  "Night_Usage": 1,
  "Cyberbullying_Experience": 0,
  "Relationship_Status": 1
}

### Response
{
  "prediction": "High Risk",
  "explanation": [
    {
      "feature": "Stress Level",
      "impact": "High contribution"
    }
  ]
}

---

## Tech Stack
Python, Streamlit, FastAPI, Scikit-learn, Pandas, NumPy, MySQL, SHAP, Requests

---

## Project Structure
GenZ-Mental-Health-Risk-System/
├── frontend (Streamlit application)
├── backend (FastAPI service)
│   ├── main.py
│   ├── model.pkl
│   ├── scaler.pkl
│
├── requirements.txt
├── README.md
└── database (MySQL predictions table)

---

## Database
The system stores prediction history in MySQL including:
- User input features
- Predicted risk label
- Timestamp
- Behavioral insights

---

## Future Enhancements
- Cloud deployment (AWS / Render / Streamlit Cloud)
- Real-time social media data integration
- Mobile application development
- Advanced deep learning models
- Enhanced SHAP visualization dashboard

---

## Author
Ridhunaak  
Machine Learning | Data Science | AI Systems | Predictive Analytics