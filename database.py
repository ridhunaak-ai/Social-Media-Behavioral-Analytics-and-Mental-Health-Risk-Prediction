import mysql.connector
from datetime import datetime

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

    gender_map = {0: "Female", 1: "Male"}
    night_map = {0: "No", 1: "Yes"}
    cyber_map = {0: "No", 1: "Yes"}
    relation_map = {0: "Committed", 1: "Single"}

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
        gender_map.get(data["Gender"], data["Gender"]),
        data["Daily_Screen_Time_Hours"],
        data["Social_Media_Hours"],
        data["Sleep_Hours"],
        data["Stress_Level"],
        data["Productivity_Score"],
        data["Academic_Performance"],
        data["Anxiety_Level"],
        data["Exercise_Hours_Per_Week"],
        night_map.get(data["Night_Usage"], data["Night_Usage"]),
        cyber_map.get(data["Cyberbullying_Experience"], data["Cyberbullying_Experience"]),
        relation_map.get(data["Relationship_Status"], data["Relationship_Status"]),
        prediction,
        datetime.now()
    )

    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()