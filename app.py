import streamlit as st
import pickle
import mysql.connector
import pandas as pd
import base64
import requests
from datetime import datetime

st.set_page_config(
    page_title="Gen Z Risk Prediction",
    layout="wide"
)

def set_background(image_file):
    with open(image_file, "rb") as file:
        encoded = base64.b64encode(file.read()).decode()

    st.markdown(f"""
    <style>
    .stApp {{
        background-image:
        linear-gradient(rgba(2,6,23,0.18), rgba(2,6,23,0.28)),
        url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    header, footer, #MainMenu {{
        visibility: hidden;
    }}

    .block-container {{
        max-width: 1250px;
        padding-top: 18px;
    }}

    .top-bar {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: rgba(0,0,0,0);
        border: 1px solid rgba(255,255,255,0.18);
        border-radius: 22px;
        padding: 14px 22px;
        backdrop-filter: blur(10px);
        margin-bottom: 35px;
    }}

    .brand {{
        color: white;
        font-size: 24px;
        font-weight: 900;
        letter-spacing: -0.5px;
    }}

    .stButton > button {{
        background: rgba(0,0,0,0);
        color: white !important;
        border: 1px solid rgba(255,255,255,0.25);
        border-radius: 14px;
        height: 45px;
        font-size: 15px;
        font-weight: 800;
        box-shadow: none;
    }}

    .stButton > button:hover {{
        background:rgba(0,0,0,0);
        color: white !important;
        border: 1px solid rgba(255,255,255,0.45);
    }}

    .home-box {{
    margin-top: 80px;
    max-width: 680px;
    background: transparent !important;
    border: none !important;
    border-radius: 28px;
    padding: 45px;
    backdrop-filter: none !important;
    -webkit-backdrop-filter: none !important;

    }}

    .home-title {{
          text-align: center;
    color: white;
    font-size: 52px;
    font-weight: 900;
    text-transform: uppercase;
    white-space: nowrap;
    }}

    .home-subtitle {{
        color: #e0f2fe;
        font-size: 20px;
        line-height: 1.7;
        font-weight: 500;
         text-transform: uppercase;
    }}

    .page-title {{
        color: white;
        font-size: 44px;
        font-weight: 950;
        margin-bottom: 5px;
        text-align: center;
    }}

    .page-subtitle {{
        color: #e0f2fe;
        font-size: 17px;
        text-align: center;
        margin-bottom: 28px;
    }}

    .app-card {{
        background: rgba(2,6,23,0.48);
        border: 1px solid rgba(0,0,0,0);
        border-radius: 28px;
        padding: 32px;
        backdrop-filter: blur(10px);
    }}

    .section-heading {{
        color: white;
        font-size: 21px;
        font-weight: 900;
        margin-bottom: 20px;
        padding: 12px 14px;
        border-radius: 14px;
        background: rgba(2,6,23,0.38);
        border-left: 5px solid #38bdf8;
    }}

    label {{
        color: white !important;
        font-weight: 800 !important;
    }}

    .stNumberInput input,
    .stSelectbox div[data-baseweb="select"] > div {{
        background: rgba(255,255,255,0.92) !important;
        color: #020617 !important;
        border-radius: 13px !important;
        border: 1px solid rgba(255,255,255,0.7) !important;
        min-height: 45px !important;
        font-weight: 700 !important;
    }}

    .stSelectbox span {{
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }}

    .result-box {{
      margin-top: 28px;
background: rgba(139,92,246,0.5);
border: 1px solid rgba(167,139,250,0.5);
border-radius: 24px;
padding: 30px;
text-align: center;
backdrop-filter: none !important;
-webkit-backdrop-filter: none !important;
    }}

    .result-title {{
         margin-top: 15px;
        padding: 15px;
        border-radius: 15px;

        color: #dcfce7;
        text-align: center;
        font-weight: 800;
    }}

    .result-value {{
        color: white;
        font-size: 42px;
        font-weight: 950;
    }}

    .save-box {{
        margin-top: 15px;
        padding: 15px;
        border-radius: 15px;
        background: black;
        color: #dcfce7;
        border: 1px solid rgba(34,197,94,0.45);
        text-align: center;
        font-weight: 800;
    }}

    .error-box {{
        margin-top: 15px;
        padding: 15px;
        border-radius: 15px;
        background: rgba(2,6,23,0.38);
        color: #fee2e2;
        border: 1px solid rgba(239,68,68,0.45);
        text-align: center;
        font-weight: 800;
    }}

    div[data-testid="stMetric"] {{
    background: rgba(0,0,0,0.85) !important;
    border: none !important;
    border-radius: 20px;
    padding: 22px;
    color: white !important;
       
    }}

    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricValue"] {{
        color: white !important;
        font-weight: 900 !important;
    }}

    [data-testid="stDataFrame"] {{
    background-color: #000000 !important;
    border-radius: 18px !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    padding: 10px !important;
}}

[data-testid="stDataFrame"] table {{
    background-color: #000000 !important;
    color: white !important;
}}

/* HEADER */

[data-testid="stDataFrame"] th {{
    background-color: #111827 !important;
    color: white !important;
    font-size: 15px !important;
    font-weight: 900 !important;
    text-align: center !important;
}}

/* TABLE CELLS */

[data-testid="stDataFrame"] td {{
    background-color: #000000 !important;
    color: white !important;
    font-size: 14px !important;
    font-weight: 600 !important;
}}

/* HOVER EFFECT */

[data-testid="stDataFrame"] tr:hover td {{
    background-color: #1e293b !important;
    color: #38bdf8 !important;
}}
    
    
    </style>
    """, unsafe_allow_html=True)


set_background("bg3.png")


#model = pickle.load(open("best_model(2).pkl", "rb"))
#scaler = pickle.load(open("scaler(2).pkl", "rb"))

feature_names = [
    "Age",
    "Gender",
    "Daily_Screen_Time_Hours",
    "Social_Media_Hours",
    "Sleep_Hours",
    "Stress_Level",
    "Productivity_Score",
    "Academic_Performance",
    "Anxiety_Level",
    "Exercise_Hours_Per_Week",
    "Night_Usage",
    "Cyberbullying_Experience",
    "Relationship_Status"
]

def create_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="vr2004",
        database="social_media_prediction"
    )

def save_prediction(data, prediction):
    conn = create_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO predictions
    (
        age, gender, daily_screen_time_hours, social_media_hours,
        sleep_hours, stress_level, productivity_score,
        academic_performance, anxiety_level, exercise_hours_per_week,
        night_usage, cyberbullying_experience, relationship_status,
        prediction, predicted_time
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        data["Age"],
        data["Gender"],
        data["Daily_Screen_Time_Hours"],
        data["Social_Media_Hours"],
        data["Sleep_Hours"],
        data["Stress_Level"],
        data["Productivity_Score"],
        data["Academic_Performance"],
        data["Anxiety_Level"],
        data["Exercise_Hours_Per_Week"],
        data["Night_Usage"],
        data["Cyberbullying_Experience"],
        data["Relationship_Status"],
        prediction,
        datetime.now()
    )

    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()

def load_database():
    conn = create_connection()
    df = pd.read_sql("SELECT * FROM predictions ORDER BY predicted_time DESC", conn)
    conn.close()
    return df

gender_map = {"Female": 0, "Male": 1}
night_usage_map = {"No": 0, "Yes": 1}
cyber_map = {"No": 0, "Yes": 1}
relationship_map = {"Committed": 0, "Single": 1}

risk_map = {
    0: "High Risk",
    1: "Low Risk"
}

if "page" not in st.session_state:
    st.session_state.page = "Home"


nav1, nav2, nav3, empty = st.columns([1, 1, 1, 6])

with nav1:
    if st.button("Home", use_container_width=True):
        st.session_state.page = "Home"

with nav2:
    if st.button("Prediction", use_container_width=True):
        st.session_state.page = "Prediction"

with nav3:
    if st.button("Database", use_container_width=True):
        st.session_state.page = "Database"

page = st.session_state.page

if page == "Home":

    st.markdown("""
    <div class="home-box">
        <div class="home-title">
            Gen Z Social Media Risk Prediction
        </div>
        <div class="home-subtitle">
            A clean machine learning application for predicting behavioral risk
            from digital habits, lifestyle patterns, stress indicators,
            productivity, sleep, and social media usage.
        </div>
    </div>
    """, unsafe_allow_html=True)

elif page == "Prediction":

    st.markdown("<div class='page-title'>Risk Prediction</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-subtitle'>Enter user details and predict the behavioral risk level</div>", unsafe_allow_html=True)

   # st.markdown("<div class='app-card'>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("<div class='section-heading'>Personal Details</div>", unsafe_allow_html=True)

        age = st.number_input("Age", 10, 60, 20)
        gender = st.selectbox("Gender", ["Female", "Male"])
        relation = st.selectbox("Relationship Status", ["Single", "Committed"])
        academic_performance = st.number_input("Academic Performance", 0, 100, 70)

    with col2:
        st.markdown("<div class='section-heading'>Digital Usage</div>", unsafe_allow_html=True)

        daily_screen_time = st.number_input("Daily Screen Time Hours", 0, 24, 5)
        social_media_hours = st.number_input("Social Media Hours", 0, 24, 4)
        night_usage = st.selectbox("Night Usage", ["No", "Yes"])
        cyber = st.selectbox("Cyberbullying Experience", ["No", "Yes"])

    with col3:
        st.markdown("<div class='section-heading'>Health & Lifestyle</div>", unsafe_allow_html=True)

        sleep_hours = st.number_input("Sleep Hours", 0, 15, 7)
        stress_level = st.number_input("Stress Level", 0, 10, 5)
        anxiety_level = st.number_input("Anxiety Level", 0, 10, 5)
        productivity_score = st.number_input("Productivity Score", 0, 100, 60)
        exercise_hours = st.number_input("Exercise Hours Per Week", 0, 40, 3)

    predict_btn = st.button("Predict Risk Level", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)

    if predict_btn:

        original_data = {
            "Age": age,
            "Gender": gender,
            "Daily_Screen_Time_Hours": daily_screen_time,
            "Social_Media_Hours": social_media_hours,
            "Sleep_Hours": sleep_hours,
            "Stress_Level": stress_level,
            "Productivity_Score": productivity_score,
            "Academic_Performance": academic_performance,
            "Anxiety_Level": anxiety_level,
            "Exercise_Hours_Per_Week": exercise_hours,
            "Night_Usage": night_usage,
            "Cyberbullying_Experience": cyber,
            "Relationship_Status": relation
        }

        encoded_data = {
            "Age": age,
            "Gender": gender_map[gender],
            "Daily_Screen_Time_Hours": daily_screen_time,
            "Social_Media_Hours": social_media_hours,
            "Sleep_Hours": sleep_hours,
            "Stress_Level": stress_level,
            "Productivity_Score": productivity_score,
            "Academic_Performance": academic_performance,
            "Anxiety_Level": anxiety_level,
            "Exercise_Hours_Per_Week": exercise_hours,
            "Night_Usage": night_usage_map[night_usage],
            "Cyberbullying_Experience": cyber_map[cyber],
            "Relationship_Status": relationship_map[relation]
        }

        response = requests.post("http://127.0.0.1:8000/predict",
        json=encoded_data
        )

        prediction_label = response.json()["prediction"]
        explanation = response.json()["explanation"]

        st.markdown(f"""
        <div class="result-box">
            <div class="result-title">Predicted Risk Level</div>
            <div class="result-value">{prediction_label}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(
        "<h3 style='color:white;text-align:center;margin-top:20px;'>Top Factors Behind Prediction</h3>",
        unsafe_allow_html=True
           )

        for item in explanation:

           st.markdown(
           f"""
           <div style="
            background:rgba(0,0,0,0.65);
            padding:15px;
            border-radius:15px;
            margin-top:10px;
            color:white;
            font-weight:700;
            ">
           <b>{item['feature']}</b> → {item['effect']}
           (Impact: {item['impact']})
           </div>
            """,
            unsafe_allow_html=True
           )

elif page == "Database":

    st.markdown("<div class='page-title'>Prediction Database</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-subtitle'>Saved prediction records from MySQL</div>", unsafe_allow_html=True)

    try:
        db_df = load_database()

        if db_df.empty:
            st.warning("No prediction records found.")

        else:
            total_records = len(db_df)
            latest_prediction = db_df.iloc[0]["prediction"]
            latest_time = db_df.iloc[0]["predicted_time"]

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric("Total Records", total_records)

            with c2:
                st.metric("Latest Prediction", latest_prediction)

            with c3:
                st.metric("Latest Time", str(latest_time))

            st.write("")

            styled_df = db_df.style.set_table_styles([
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "rgba(0,0,0,0.85)"),
                        ("color", "white"),
                        ("font-weight", "bold"),
                        ("border", "1px solid #333333"),
                        ("padding", "10px")
                    ]
                },
                {
                    "selector": "td",
                    "props": [
                        ("background-color", "rgba(0,0,0,0.65)"),
                        ("color", "white"),
                        ("border", "1px solid #333333"),
                        ("padding", "10px")
                    ]
                }
            ])

            st.table(styled_df)

    except Exception as e:
        st.markdown(
            f"<div class='error-box'>Database loading failed: {e}</div>",
            unsafe_allow_html=True
        )