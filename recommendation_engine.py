import os
import sys
import random
from datetime import datetime, timedelta

from database.db import get_db_connection

def get_all_db_exercises():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM exercises")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_recent_workout_history(user_id, days=7):
    conn = get_db_connection()
    cursor = conn.cursor()
    cutoff_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    
    cursor.execute("""
        SELECT ws.exercise_name, w.date 
        FROM workout_sets ws
        JOIN workout_sessions w ON ws.session_id = w.id
        WHERE w.user_id = ? AND w.date >= ?
    """, (user_id, cutoff_date))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_user_equipment(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT equipment FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row and row["equipment"]:
        eq_str = row["equipment"].lower()
        # Parse the string into a list of equipment
        # Example user equipment string: "Dumbbells, Resistance Bands"
        available = ["none"] # Always can do none
        if "dumbbell" in eq_str: available.append("dumbbell")
        if "barbell" in eq_str: available.append("barbell")
        if "gym" in eq_str or "machine" in eq_str: 
            available.extend(["machine", "cable", "barbell", "dumbbell", "bench"])
        if "bench" in eq_str: available.append("bench")
        if "band" in eq_str: available.append("resistance_band")
        return available
    return ["none"]

def score_exercise(ex, goal, experience, recent_exercises):
    score = 10.0
    
    goal_lower = goal.lower()
    exp_lower = experience.lower()
    
    # 1. Experience matching
    if exp_lower == "beginner":
        if ex["difficulty"] == "Advanced":
            score -= 8.0 # Highly penalize
        elif ex["difficulty"] == "Intermediate":
            score -= 3.0
    elif exp_lower == "intermediate":
        if ex["difficulty"] == "Beginner":
            score -= 1.0 # Slight penalty for being too easy
    elif exp_lower == "advanced":
        if ex["difficulty"] == "Beginner":
            score -= 3.0
            
    # 2. Goal matching
    if "lose" in goal_lower or "slim" in goal_lower:
        if ex["exercise_type"] == "cardio": score += 5.0
        if ex["exercise_type"] == "bodyweight": score += 3.0
    elif "muscle" in goal_lower or "bulk" in goal_lower:
        if ex["exercise_type"] == "strength": score += 5.0
        if ex["equipment_required"] != "none": score += 2.0
    elif "strength" in goal_lower:
        if ex["equipment_required"] == "barbell": score += 5.0
        if ex["exercise_type"] == "strength": score += 4.0
        if ex["exercise_type"] == "cardio": score -= 2.0
        
    # 3. Penalize recently performed exercises (avoid repeating exactly same workouts)
    ex_id_or_name = ex["id"].lower().replace("_", " ")
    for hist in recent_exercises:
        if ex_id_or_name in hist["exercise_name"].lower():
            # Recently done
            score -= 5.0
            
    # Add a small random factor to break ties and ensure variety
    score += random.uniform(0.0, 2.0)
    
    return score

def get_recommended_exercises(user_id, user_goal, user_experience, limit=3):
    exercises = get_all_db_exercises()
    recent = get_recent_workout_history(user_id, days=3)
    available_equipment = get_user_equipment(user_id)
    
    # Filter by equipment
    # If user selected "Home" or "No equipment", they only have "none"
    filtered = []
    for ex in exercises:
        if ex["equipment_required"] in available_equipment or ex["equipment_required"] == "none":
            filtered.append(ex)
            
    # Score
    scored = []
    for ex in filtered:
        s = score_exercise(ex, user_goal, user_experience, recent)
        scored.append((s, ex))
        
    # Sort by score descending
    scored.sort(key=lambda x: x[0], reverse=True)
    
    # Return top N
    return [item[1] for item in scored[:limit]]

def generate_workout_title(goal, experience):
    goal_lower = goal.lower()
    exp_lower = experience.title()
    
    if "lose" in goal_lower:
        return f"{exp_lower} Fat Burn Circuit"
    elif "muscle" in goal_lower:
        return f"{exp_lower} Hypertrophy Session"
    elif "strength" in goal_lower:
        return f"{exp_lower} Power Routine"
    else:
        return f"{exp_lower} Full Body Fitness"
