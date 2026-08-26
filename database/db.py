import sqlite3
import os
from datetime import datetime, date, timedelta

DB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "database")
DB_PATH = os.path.join(DB_DIR, "fitness.db")

def get_db_connection():
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE,
        password_hash TEXT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL DEFAULT 0,
        height REAL NOT NULL DEFAULT 0.0,
        weight REAL NOT NULL DEFAULT 0.0,
        goal TEXT NOT NULL DEFAULT 'General',
        experience TEXT NOT NULL DEFAULT 'Beginner',
        workout_preference TEXT NOT NULL DEFAULT 'Home',
        equipment TEXT NOT NULL DEFAULT 'None',
        package TEXT DEFAULT 'FREE',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS workout_sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        workout_name TEXT NOT NULL,
        duration INTEGER NOT NULL,
        total_reps INTEGER DEFAULT 0,
        total_volume REAL DEFAULT 0,
        total_sets INTEGER DEFAULT 0,
        completed INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS workout_sets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id INTEGER NOT NULL,
        exercise_name TEXT NOT NULL,
        set_number INTEGER NOT NULL,
        reps INTEGER NOT NULL,
        weight REAL,
        volume REAL,
        rest_time INTEGER DEFAULT 60,
        completed INTEGER DEFAULT 1,
        FOREIGN KEY (session_id) REFERENCES workout_sessions(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS weight_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        weight REAL NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS diet_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        meal_type TEXT NOT NULL,
        food_name TEXT NOT NULL,
        calories INTEGER NOT NULL,
        protein INTEGER NOT NULL,
        carbs INTEGER DEFAULT 0,
        fat INTEGER DEFAULT 0,
        fiber INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS exercises (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT,
        muscle_group TEXT,
        exercise_type TEXT,
        difficulty TEXT,
        equipment_required TEXT,
        image_path TEXT,
        sets_recommended INTEGER,
        reps_recommended INTEGER
    )
    """)

    conn.commit()
    conn.close()

def calculate_bmi(weight, height_cm):
    try:
        weight = float(weight)
        height_cm = float(height_cm)
        if height_cm <= 0 or weight <= 0:
            return 0.0, "Unknown"
        height_m = height_cm / 100.0
        bmi = weight / (height_m * height_m)
        bmi = round(bmi, 1)

        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi <= 24.9:
            category = "Normal"
        elif 25.0 <= bmi <= 29.9:
            category = "Overweight"
        else:
            category = "Obesity"
        return bmi, category
    except Exception:
        return 0.0, "Unknown"

def get_user(user_id=None):
    if not user_id:
        return None
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        user = dict(row)
        bmi, category = calculate_bmi(user["weight"], user["height"])
        user["bmi"] = bmi
        user["bmi_category"] = category
        return user
    return None

def get_user_by_email(email):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    row = cursor.fetchone()
    conn.close()
    if row:
        user = dict(row)
        bmi, category = calculate_bmi(user["weight"], user["height"])
        user["bmi"] = bmi
        user["bmi_category"] = category
        return user
    return None

def create_user_auth(email, password_hash, name):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        # Check if email exists
        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        if cursor.fetchone():
            return None # Email already registered
            
        cursor.execute("""
            INSERT INTO users (email, password_hash, name, age, height, weight, goal, experience, workout_preference, equipment)
            VALUES (?, ?, ?, 0, 0.0, 0.0, 'General', 'Beginner', 'Home', 'None')
        """, (email, password_hash, name))
        user_id = cursor.lastrowid
        conn.commit()
        return user_id
    except sqlite3.IntegrityError as e:
        print(f"IntegrityError: {e}")
        return None
    finally:
        conn.close()

def create_user(name, age, height, weight, goal, experience, workout_preference, equipment):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO users (name, age, height, weight, goal, experience, workout_preference, equipment)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, age, height, weight, goal, experience, workout_preference, equipment))
    user_id = cursor.lastrowid

    today = date.today().isoformat()
    cursor.execute("""
        INSERT INTO weight_history (user_id, date, weight)
        VALUES (?, ?, ?)
    """, (user_id, today, weight))

    conn.commit()
    conn.close()
    return user_id

def update_user(user_id, name, age, height, weight, goal, experience, workout_preference, equipment):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE users
        SET name = ?, age = ?, height = ?, weight = ?, goal = ?, experience = ?, workout_preference = ?, equipment = ?
        WHERE id = ?
    """, (name, age, height, weight, goal, experience, workout_preference, equipment, user_id))

    today = date.today().isoformat()
    cursor.execute("SELECT weight FROM weight_history WHERE user_id = ? AND date = ?", (user_id, today))
    existing_today = cursor.fetchone()
    if existing_today:
        cursor.execute("UPDATE weight_history SET weight = ? WHERE user_id = ? AND date = ?", (weight, user_id, today))
    else:
        cursor.execute("INSERT INTO weight_history (user_id, date, weight) VALUES (?, ?, ?)", (user_id, today, weight))

    conn.commit()
    conn.close()

def update_user_package(user_id, package):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET package = ? WHERE id = ?", (package, user_id))
    conn.commit()
    conn.close()

def get_streaks(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT DISTINCT date FROM workout_sessions
        WHERE user_id = ? AND completed = 1
        ORDER BY date ASC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    dates = [row["date"] for row in rows]
    total_workout_days = len(dates)

    if not dates:
        return {
            "current_streak": 0,
            "longest_streak": 0,
            "total_workout_days": 0,
            "dates": []
        }

    date_objs = sorted(list({datetime.strptime(d, "%Y-%m-%d").date() for d in dates}))
    
    # Calculate longest streak
    longest = 0
    current_calc = 0
    prev = None
    for d in date_objs:
        if prev is None:
            current_calc = 1
        elif (d - prev).days == 1:
            current_calc += 1
        elif (d - prev).days > 1:
            current_calc = 1
        if current_calc > longest:
            longest = current_calc
        prev = d

    # Calculate current streak
    today = date.today()
    yesterday = today - timedelta(days=1)
    
    current_streak = 0
    if date_objs:
        last_date = date_objs[-1]
        if last_date == today or last_date == yesterday:
            # Active streak: count backwards
            current_streak = 1
            curr = last_date
            idx = len(date_objs) - 2
            while idx >= 0:
                if (curr - date_objs[idx]).days == 1:
                    current_streak += 1
                    curr = date_objs[idx]
                    idx -= 1
                else:
                    break
        else:
            current_streak = 0

    return {
        "current_streak": current_streak,
        "longest_streak": max(longest, current_streak),
        "total_workout_days": total_workout_days,
        "dates": dates
    }

def get_workout_history(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM workout_sessions
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_latest_workout_session(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM workout_sessions
        WHERE user_id = ? AND completed = 1
        ORDER BY id DESC LIMIT 1
    """, (user_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def get_weight_progress(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT date, weight FROM weight_history
        WHERE user_id = ?
        ORDER BY date ASC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    history = [dict(row) for row in rows]
    if not history:
        user = get_user(user_id)
        if user:
            return {
                "starting_weight": user["weight"],
                "current_weight": user["weight"],
                "weight_change": 0.0,
                "history": [{"date": date.today().isoformat(), "weight": user["weight"]}]
            }
        return {"starting_weight": 0, "current_weight": 0, "weight_change": 0, "history": []}

    start_w = history[0]["weight"]
    curr_w = history[-1]["weight"]
    change = round(curr_w - start_w, 1)

    return {
        "starting_weight": start_w,
        "current_weight": curr_w,
        "weight_change": change,
        "history": history
    }

def get_volume_history(user_id, days=7):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT date, SUM(total_volume) as daily_volume
        FROM workout_sessions
        WHERE user_id = ? AND completed = 1
        GROUP BY date
        ORDER BY date DESC
        LIMIT ?
    """, (user_id, days))
    rows = cursor.fetchall()
    conn.close()

    result = [dict(row) for row in rows]
    result.reverse()
    return result

def get_heatmap_data(user_id, total_days=182):
    # Generates activity for ~26 weeks (182 days)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT date, COUNT(id) as count
        FROM workout_sessions
        WHERE user_id = ? AND completed = 1
        GROUP BY date
    """, (user_id,))
    counts_by_date = {row["date"]: row["count"] for row in cursor.fetchall()}
    conn.close()

    today = date.today()
    start_date = today - timedelta(days=total_days - 1)
    
    # Adjust start_date to start on Sunday (weekday() = 6 -> Sunday is 6 in python weekday, but let's align neatly)
    # Python: Monday is 0 and Sunday is 6
    offset = (start_date.weekday() + 1) % 7 # Days from Sunday
    start_date = start_date - timedelta(days=offset)

    days = []
    curr = start_date
    while curr <= today:
        d_str = curr.isoformat()
        count = counts_by_date.get(d_str, 0)
        days.append({
            "date": d_str,
            "display_date": curr.strftime("%B %d, %Y"),
            "count": count,
            "level": 0 if count == 0 else (1 if count == 1 else (2 if count == 2 else 3))
        })
        curr += timedelta(days=1)

    return days

def log_meal(user_id, date_str, meal_type, food_name, calories, protein, carbs=0, fat=0, fiber=0):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO diet_logs (user_id, date, meal_type, food_name, calories, protein, carbs, fat, fiber)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (user_id, date_str, meal_type, food_name, calories, protein, carbs, fat, fiber))
    conn.commit()
    conn.close()

def get_diet_logs(user_id, date_str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM diet_logs
        WHERE user_id = ? AND date = ?
        ORDER BY id ASC
    """, (user_id, date_str))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_motivational_message(streak):
    if streak <= 2:
        return "Every journey starts with a single step. Keep going!"
    elif streak <= 6:
        return "Great start! You're building a strong habit."
    elif streak <= 13:
        return "One week strong! Your consistency is impressive. 🔥"
    elif streak <= 29:
        return "Two weeks completed! You're creating a powerful habit."
    else:
        return "You're building a lifestyle, not just completing workouts. 🏆"

def get_personalized_recommendation(goal, experience, equipment):
    goal_lower = (goal or "").lower()
    exp_lower = (experience or "Beginner").lower()

    if "muscle" in goal_lower or "bulk" in goal_lower:
        focus_title = "BUILD MUSCLE & HYPERTROPHY"
        approach = f"Based on your goal to {goal.lower()} as a {exp_lower}, we've structured a progressive overload program utilizing {equipment.lower() if equipment else 'bodyweight'}. Foundational compound movements will stimulate muscle protein synthesis, paired with targeted volume sets and high-protein nutrition for optimal recovery."
        focus_areas = [
            {"name": "Strength", "desc": "Primary Focus (70%)", "icon": "fitness_center", "color": "primary-fixed", "ratio": 70, "image": "/static/images/focus_strength.png"},
            {"name": "Cardio", "desc": "Active Recovery (20%)", "icon": "monitor_heart", "color": "secondary-fixed", "ratio": 20, "image": "/static/images/focus_cardio.png"},
            {"name": "Flexibility", "desc": "Maintenance (10%)", "icon": "self_improvement", "color": "tertiary-fixed", "ratio": 10, "image": "/static/images/focus_flexibility.png"}
        ]
        target_calories = "2,850"
        target_protein = "180g"
    elif "lose" in goal_lower or "slim" in goal_lower:
        focus_title = "FAT LOSS & METABOLIC CONDITIONING"
        approach = f"Based on your goal to {goal.lower()} as a {exp_lower}, we have designed a high-efficiency metabolic resistance program. Combining compound resistance movements with cardio circuits will maximize calorie expenditure while preserving lean muscle mass."
        focus_areas = [
            {"name": "Fat Burn / Cardio", "desc": "Primary Focus (50%)", "icon": "directions_run", "color": "primary-fixed", "ratio": 50, "image": "/static/images/focus_cardio.png"},
            {"name": "Strength", "desc": "Muscle Preservation (35%)", "icon": "fitness_center", "color": "secondary-fixed", "ratio": 35, "image": "/static/images/focus_strength.png"},
            {"name": "Mobility", "desc": "Active Recovery (15%)", "icon": "self_improvement", "color": "tertiary-fixed", "ratio": 15, "image": "/static/images/focus_flexibility.png"}
        ]
        target_calories = "2,100"
        target_protein = "160g"
    elif "strength" in goal_lower:
        focus_title = "MAXIMUM POWER & STRENGTH"
        approach = f"Based on your goal to develop raw strength as a {exp_lower}, your routine focuses on heavy compound lifts, low-rep sets with adequate rest periods, and neurological adaptation to lift heavier loads safely."
        focus_areas = [
            {"name": "Heavy Compound", "desc": "Primary Focus (75%)", "icon": "fitness_center", "color": "primary-fixed", "ratio": 75, "image": "/static/images/focus_strength.png"},
            {"name": "Core & Stability", "desc": "Support (15%)", "icon": "shield", "color": "secondary-fixed", "ratio": 15, "image": "/static/images/kettlebell_swing.png"},
            {"name": "Mobility", "desc": "Joint Prep (10%)", "icon": "self_improvement", "color": "tertiary-fixed", "ratio": 10, "image": "/static/images/focus_flexibility.png"}
        ]
        target_calories = "2,700"
        target_protein = "175g"
    else: # General Fitness / Maintain
        focus_title = "FUNCTIONAL ENDURANCE & HEALTH"
        approach = f"Based on your goal for general fitness and longevity as a {exp_lower}, your balanced program blends strength training, aerobic endurance, and functional mobility for peak overall vitality and daily energy."
        focus_areas = [
            {"name": "Functional Strength", "desc": "Primary Focus (45%)", "icon": "fitness_center", "color": "primary-fixed", "ratio": 45, "image": "/static/images/focus_strength.png"},
            {"name": "Aerobic Capacity", "desc": "Cardio & Stamina (35%)", "icon": "monitor_heart", "color": "secondary-fixed", "ratio": 35, "image": "/static/images/focus_cardio.png"},
            {"name": "Flexibility", "desc": "Recovery & Joints (20%)", "icon": "self_improvement", "color": "tertiary-fixed", "ratio": 20, "image": "/static/images/focus_flexibility.png"}
        ]
        target_calories = "2,400"
        target_protein = "150g"

    return {
        "focus_title": focus_title,
        "approach": approach,
        "focus_areas": focus_areas,
        "target_calories": target_calories,
        "target_protein": target_protein
    }
