import os
from datetime import datetime, date
from flask import Flask, render_template, request, redirect, url_for, jsonify, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from database.db import (
    init_db, get_user, create_user, update_user, update_user_package, get_user_by_email, create_user_auth,
    calculate_bmi, get_streaks, get_weight_progress, get_volume_history,
    get_heatmap_data, get_motivational_message, get_personalized_recommendation,
    get_latest_workout_session, get_db_connection, log_meal, get_diet_logs
)
from data.exercises import get_all_exercises, get_exercise_by_name_or_id, get_workout_routine_for_user

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "fitness_plus_secret_key_2026_modern_emerald")

# Initialize database schema on startup
with app.app_context():
    init_db()

@app.context_processor
def inject_globals():
    user_id = session.get("user_id")
    user = get_user(user_id)
    streaks = get_streaks(user["id"]) if user else {"current_streak": 0, "longest_streak": 0, "total_workout_days": 0}
    return {
        "current_user": user,
        "streaks": streaks,
        "current_year": datetime.now().year
    }

# ----------------- Core Page Routes -----------------

@app.route("/")
def index():
    user = get_user(session.get("user_id"))
    if user:
        return redirect(url_for("dashboard"))
    return redirect(url_for("onboarding"))

@app.route("/onboarding", methods=["GET"])
def onboarding():
    return render_template("onboarding.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        
        if not name or not email or not password:
            flash("All fields are required.", "error")
            return redirect(url_for("register"))
            
        hashed = generate_password_hash(password)
        user_id = create_user_auth(email, hashed, name)
        
        if user_id:
            session["user_id"] = user_id
            flash("Registration successful! Let's set up your profile.", "success")
            return redirect(url_for("onboarding"))
        else:
            flash("Email already registered.", "error")
            return redirect(url_for("register"))
            
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        
        user = get_user_by_email(email)
        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            flash("Logged in successfully!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid email or password.", "error")
            return redirect(url_for("login"))
            
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user_id", None)
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


@app.route("/create-profile", methods=["POST"])
def create_profile():
    name = request.form.get("fullName", "").strip() or request.form.get("name", "").strip()
    age_str = request.form.get("age", "").strip()
    height_str = request.form.get("height", "").strip()
    weight_str = request.form.get("weight", "").strip()
    goal = request.form.get("goal", "Build Muscle").strip()
    experience = request.form.get("experience", "Intermediate").strip()
    location = request.form.get("location", "Home").strip()

    # Equipment can be multiple checkboxes or radio
    equipment_list = request.form.getlist("equipment")
    if not equipment_list:
        equipment_single = request.form.get("equipment", "")
        if equipment_single:
            equipment_list = [equipment_single]
        else:
            equipment_list = ["Dumbbells", "Resistance Bands"]
    equipment = ", ".join(equipment_list)

    # Server-side validation
    if not name:
        flash("Please enter your name.", "error")
        return redirect(url_for("onboarding"))

    try:
        age = int(age_str)
        height = float(height_str)
        weight = float(weight_str)
        if age < 12 or age > 120 or height < 50 or height > 300 or weight < 20 or weight > 400:
            flash("Please enter valid age, height (cm), and weight (kg) values.", "error")
            return redirect(url_for("onboarding"))
    except ValueError:
        flash("Invalid numerical values for age, height, or weight.", "error")
        return redirect(url_for("onboarding"))

    # Map friendly goal names if needed
    goal_map = {
        "lose_weight": "Lose Weight",
        "build_muscle": "Build Muscle",
        "improve_endurance": "Improve General Fitness",
        "get_slim": "Get Slim",
        "bulk_up": "Bulk Up",
        "improve_strength": "Improve Strength"
    }
    goal = goal_map.get(goal.lower(), goal.title())
    experience = experience.title()
    location = location.title()

    user_id = session.get("user_id")
    if user_id:
        update_user(user_id, name, age, height, weight, goal, experience, location, equipment)
    else:
        # Fallback if somehow they skipped registration
        user_id = create_user(name, age, height, weight, goal, experience, location, equipment)
        session["user_id"] = user_id
    flash("Profile updated successfully!", "success")
    return redirect(url_for("personalized_result"))

@app.route("/personalized-result")
def personalized_result():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))

    rec = get_personalized_recommendation(user["goal"], user["experience"], user["equipment"])
    return render_template("personalized_result.html", user=user, rec=rec)

from recommendation_engine import get_recommended_exercises, generate_workout_title, get_all_db_exercises

@app.route("/dashboard")
def dashboard():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))

    streaks = get_streaks(user["id"])
    motivational_msg = get_motivational_message(streaks["current_streak"])
    
    # Adaptive Recommendation
    recommended_exercises = get_recommended_exercises(user["id"], user["goal"], user["experience"], limit=3)
    dynamic_title = generate_workout_title(user["goal"], user["experience"])
    routine = {"name": dynamic_title, "exercises": [e["id"] for e in recommended_exercises], "duration": 45}

    # Check for milestone celebration
    milestone = None
    if streaks["current_streak"] in [7, 14, 30, 50, 100]:
        milestone = {
            "days": streaks["current_streak"],
            "title": f"🎉 {streaks['current_streak']} DAY STREAK!",
            "message": f"Congratulations, {user['name']}! You've completed {streaks['current_streak']} days of consistent workouts. Keep going! 💪"
        }

    return render_template(
        "dashboard.html",
        user=user,
        streaks=streaks,
        motivational_msg=motivational_msg,
        routine=routine,
        recommended_exercises=recommended_exercises,
        milestone=milestone
    )

@app.route("/workout")
def workout():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))

    all_ex = get_all_db_exercises()
    dynamic_title = generate_workout_title(user["goal"], user["experience"])
    recommended_exercises = get_recommended_exercises(user["id"], user["goal"], user["experience"], limit=5)
    routine = {"name": dynamic_title, "exercises": [e["id"] for e in recommended_exercises], "duration": 45}
    return render_template("workout.html", user=user, exercises=all_ex, recommended_exercises=recommended_exercises, routine=routine)

@app.route("/start-workout", methods=["GET", "POST"])
def start_workout():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))

    exercise_query = request.args.get("exercise", "")
    routine_query = request.args.get("routine", "")
    return render_template("workout_session.html", user=user, initial_exercise=exercise_query, initial_routine=routine_query)

@app.route("/exercise/<name>")
def exercise_details(name):
    # Lookup in DB
    all_ex = get_all_db_exercises()
    ex = None
    query_lower = (name or "").lower().replace("-", "_").replace(" ", "_")
    for db_ex in all_ex:
        if db_ex["id"] == query_lower or db_ex["name"].lower() == (name or "").lower():
            ex = db_ex
            break
            
    if not ex:
        flash("Exercise not found.", "error")
        return redirect(url_for("workout"))
    return render_template("exercise_details.html", exercise=ex)

@app.route("/workout-complete")
def workout_complete():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))

    latest_session = get_latest_workout_session(user["id"])
    if latest_session:
        exercises_count = request.args.get("exercises", 5)
        sets_count = latest_session.get("total_sets") or request.args.get("sets", 0)
        reps_count = latest_session.get("total_reps") or request.args.get("reps", 0)
        volume_count = int(latest_session.get("total_volume") or 0)
        duration_mins = latest_session.get("duration") or request.args.get("duration", 0)
    else:
        exercises_count = request.args.get("exercises", 1)
        sets_count = request.args.get("sets", 0)
        reps_count = request.args.get("reps", 0)
        volume_count = request.args.get("volume", 0)
        duration_mins = request.args.get("duration", 0)

    streaks = get_streaks(user["id"])
    return render_template(
        "workout_complete.html",
        user=user,
        exercises_count=exercises_count,
        sets_count=sets_count,
        reps_count=reps_count,
        volume_count=volume_count,
        duration_mins=duration_mins,
        current_streak=streaks["current_streak"]
    )

@app.route("/progress")
def progress():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))

    streaks = get_streaks(user["id"])
    weight_data = get_weight_progress(user["id"])
    motivational_msg = get_motivational_message(streaks["current_streak"])

    return render_template(
        "progress.html",
        user=user,
        streaks=streaks,
        weight_data=weight_data,
        motivational_msg=motivational_msg
    )

@app.route("/diet")
def diet():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))

    goal_lower = (user["goal"] or "Build Muscle").lower()
    weight_kg = user["weight"] or 70.0
    
    # Adaptive Macro Calculations
    if "lose" in goal_lower or "slim" in goal_lower:
        plan_title = "WEIGHT LOSS & FAT BURN"
        target_calories = int(weight_kg * 24) # Caloric deficit
        target_protein = int(weight_kg * 2.2) # High protein to preserve muscle
        target_carbs = int((target_calories * 0.4) / 4)
        target_fat = int((target_calories * 0.25) / 9)
        target_fiber = 35
        water_target = 3.0
        
        plan_suggestions = {
            "Breakfast": [{"name": "Egg White Omelette with Spinach", "qty": "3 eggs + 1 cup spinach", "cals": 250, "p": 25, "c": 5, "f": 10}, {"name": "Black Coffee", "qty": "1 cup", "cals": 5, "p": 0, "c": 0, "f": 0}],
            "Snack": [{"name": "Greek Yogurt with Berries", "qty": "150g", "cals": 120, "p": 15, "c": 12, "f": 0}],
            "Lunch": [{"name": "Grilled Chicken Salad", "qty": "200g chicken, mixed greens", "cals": 350, "p": 45, "c": 10, "f": 12}],
            "Dinner": [{"name": "Baked Salmon & Broccoli", "qty": "150g salmon, 1 cup broccoli", "cals": 400, "p": 35, "c": 10, "f": 22}]
        }
        vitamins = ["Vitamin C (Broccoli, Berries)", "Omega-3 (Salmon)"]
    elif "strength" in goal_lower or "muscle" in goal_lower or "bulk" in goal_lower:
        plan_title = "BUILD MUSCLE & POWER"
        target_calories = int(weight_kg * 35) # Caloric surplus
        target_protein = int(weight_kg * 2.0)
        target_carbs = int((target_calories * 0.5) / 4)
        target_fat = int((target_calories * 0.25) / 9)
        target_fiber = 30
        water_target = 3.5
        
        plan_suggestions = {
            "Breakfast": [{"name": "Whole Eggs & Oatmeal", "qty": "3 eggs, 100g oats", "cals": 550, "p": 30, "c": 60, "f": 20}, {"name": "Banana", "qty": "1 medium", "cals": 105, "p": 1, "c": 27, "f": 0}],
            "Snack": [{"name": "Whey Protein Shake & Almonds", "qty": "1 scoop, 30g nuts", "cals": 300, "p": 30, "c": 10, "f": 15}],
            "Lunch": [{"name": "Chicken Breast & Brown Rice", "qty": "200g chicken, 150g rice", "cals": 600, "p": 50, "c": 75, "f": 10}],
            "Dinner": [{"name": "Lean Steak & Sweet Potato", "qty": "200g steak, 200g potato", "cals": 650, "p": 55, "c": 50, "f": 20}]
        }
        vitamins = ["Zinc & Iron (Steak)", "Vitamin B (Oats, Meat)"]
    else: # General Fitness
        plan_title = "BALANCED HEALTH & FITNESS"
        target_calories = int(weight_kg * 30) # Maintenance
        target_protein = int(weight_kg * 1.6)
        target_carbs = int((target_calories * 0.45) / 4)
        target_fat = int((target_calories * 0.3) / 9)
        target_fiber = 30
        water_target = 2.5
        
        plan_suggestions = {
            "Breakfast": [{"name": "Avocado Toast & Eggs", "qty": "2 slices, 2 eggs, 1/2 avocado", "cals": 450, "p": 20, "c": 35, "f": 22}],
            "Snack": [{"name": "Apple & Peanut Butter", "qty": "1 apple, 1 tbsp PB", "cals": 200, "p": 5, "c": 25, "f": 8}],
            "Lunch": [{"name": "Turkey Wrap", "qty": "1 wrap, 150g turkey", "cals": 450, "p": 35, "c": 40, "f": 15}],
            "Dinner": [{"name": "Chicken Stir-fry with Veggies", "qty": "150g chicken, mixed veg, soy", "cals": 400, "p": 35, "c": 30, "f": 12}]
        }
        vitamins = ["Vitamin A (Sweet Potato, Spinach)", "Potassium (Avocado, Banana)"]

    today = date.today().isoformat()
    logs = get_diet_logs(user["id"], today)
    
    meals_dict = {
        "Breakfast": [],
        "Lunch": [],
        "Snack": [],
        "Dinner": []
    }
    
    total_calories = 0
    total_protein = 0
    total_carbs = 0
    total_fat = 0
    total_fiber = 0
    
    for log in logs:
        meal_type = log["meal_type"]
        if meal_type in meals_dict:
            meals_dict[meal_type].append(log)
            total_calories += log.get("calories", 0)
            total_protein += log.get("protein", 0)
            total_carbs += log.get("carbs", 0)
            total_fat += log.get("fat", 0)
            total_fiber += log.get("fiber", 0)

    return render_template("diet.html", user=user, plan_title=plan_title, 
                           target_calories=target_calories, target_protein=target_protein,
                           target_carbs=target_carbs, target_fat=target_fat, target_fiber=target_fiber,
                           total_calories=total_calories, total_protein=total_protein,
                           total_carbs=total_carbs, total_fat=total_fat, total_fiber=total_fiber,
                           meals_dict=meals_dict, plan_suggestions=plan_suggestions,
                           water_target=water_target, vitamins=vitamins)

@app.route("/packages")
def packages():
    user = get_user(session.get("user_id"))
    return render_template("packages.html", user=user)

@app.route("/package-selected", methods=["POST"])
def package_selected():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))
    package = request.form.get("package", "PRO")
    update_user_package(user["id"], package)
    flash(f"Activated {package} package successfully!", "success")
    return redirect(url_for("dashboard"))

@app.route("/profile")
def profile():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))
    streaks = get_streaks(user["id"])
    return render_template("profile.html", user=user, streaks=streaks)

@app.route("/edit-profile", methods=["GET", "POST"])
def edit_profile():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))

    if request.method == "POST":
        name = request.form.get("name", "").strip() or user["name"]
        try:
            age = int(request.form.get("age", user["age"]))
            height = float(request.form.get("height", user["height"]))
            weight = float(request.form.get("weight", user["weight"]))
        except ValueError:
            flash("Invalid input values for age, height or weight.", "error")
            return render_template("edit_profile.html", user=user)

        goal = request.form.get("goal", user["goal"])
        experience = request.form.get("experience", user["experience"])
        workout_preference = request.form.get("workout_preference", user["workout_preference"])
        equipment = request.form.get("equipment", user["equipment"])

        update_user(user["id"], name, age, height, weight, goal, experience, workout_preference, equipment)
        flash("Profile updated successfully!", "success")
        return redirect(url_for("profile"))

    return render_template("edit_profile.html", user=user)

@app.route("/workout-history")
def workout_history():
    user = get_user(session.get("user_id"))
    if not user:
        return redirect(url_for("login"))

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM workout_sessions
        WHERE user_id = ?
        ORDER BY date DESC, id DESC
    """, (user["id"],))
    sessions = [dict(r) for r in cursor.fetchall()]
    conn.close()

    return render_template("workout_history.html", user=user, sessions=sessions)

# ----------------- JSON API Endpoints -----------------

@app.route("/api/exercises", methods=["GET"])
def api_exercises():
    return jsonify(get_all_exercises())

@app.route("/api/progress", methods=["GET"])
def api_progress():
    user = get_user(session.get("user_id"))
    if not user:
        return jsonify({"error": "No user session"}), 404

    weight_data = get_weight_progress(user["id"])
    volume_history = get_volume_history(user["id"], days=7)
    heatmap_days = get_heatmap_data(user["id"], total_days=182)
    streaks = get_streaks(user["id"])

    return jsonify({
        "current_weight": weight_data["current_weight"],
        "starting_weight": weight_data["starting_weight"],
        "weight_change": weight_data["weight_change"],
        "weight_history": weight_data["history"],
        "volume_history": volume_history,
        "heatmap_days": heatmap_days,
        "current_streak": streaks["current_streak"],
        "longest_streak": streaks["longest_streak"],
        "total_workout_days": streaks["total_workout_days"]
    })

@app.route("/api/streak", methods=["GET"])
def api_streak():
    user = get_user(session.get("user_id"))
    if not user:
        return jsonify({"current_streak": 0, "longest_streak": 0, "total_workout_days": 0})
    streaks = get_streaks(user["id"])
    streaks["message"] = get_motivational_message(streaks["current_streak"])
    return jsonify(streaks)

@app.route("/api/complete-exercise", methods=["POST"])
def api_complete_exercise():
    user = get_user(session.get("user_id"))
    if not user:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json() or {}
    exercise_name = data.get("exercise_name", "Unknown Exercise")
    sets_data = data.get("sets", [])

    conn = get_db_connection()
    cursor = conn.cursor()

    # Determine if bodyweight
    is_bodyweight = False
    cursor.execute("SELECT equipment_required, exercise_type FROM exercises WHERE name = ? COLLATE NOCASE", (exercise_name,))
    ex_row = cursor.fetchone()
    if ex_row and (ex_row["equipment_required"] == "none" or ex_row["exercise_type"] == "bodyweight" or ex_row["exercise_type"] == "cardio"):
        is_bodyweight = True

    # Find or create today's in-progress session
    today = date.today().isoformat()
    cursor.execute("""
        SELECT id FROM workout_sessions
        WHERE user_id = ? AND date = ? AND completed = 0
        ORDER BY id DESC LIMIT 1
    """, (user["id"], today))
    session_row = cursor.fetchone()
    
    if session_row:
        session_id = session_row["id"]
    else:
        cursor.execute("""
            INSERT INTO workout_sessions (user_id, date, workout_name, duration, total_reps, total_volume, total_sets, completed)
            VALUES (?, ?, ?, ?, ?, ?, ?, 0)
        """, (user["id"], today, "Today's Workout", 0, 0, 0, 0))
        session_id = cursor.lastrowid

    total_ex_volume = 0
    total_ex_reps = 0

    for s in sets_data:
        set_number = int(s.get("set_number", 1))
        reps = int(s.get("reps", 0))
        rest_time = int(s.get("rest_time", 60))

        if is_bodyweight:
            weight = None
            volume = None
        else:
            weight = float(s.get("weight", 0))
            volume = float(reps * weight)
            total_ex_volume += volume
            
        total_ex_reps += reps

        cursor.execute("""
            INSERT INTO workout_sets (session_id, exercise_name, set_number, reps, weight, volume, rest_time, completed)
            VALUES (?, ?, ?, ?, ?, ?, ?, 1)
        """, (session_id, exercise_name, set_number, reps, weight, volume, rest_time))

    conn.commit()
    conn.close()

    return jsonify({"success": True, "session_id": session_id, "exercise_volume": total_ex_volume if not is_bodyweight else "N/A"})

@app.route("/api/complete-workout", methods=["POST"])
def api_complete_workout():
    user = get_user(session.get("user_id"))
    if not user:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json() or {}
    workout_name = data.get("workout_name", "Workout Session")
    duration = int(data.get("duration", 45))
    total_sets = int(data.get("total_sets", 15))
    total_reps = int(data.get("total_reps", 150))
    total_volume = float(data.get("total_volume", 0.0))
    today = date.today().isoformat()

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id FROM workout_sessions
        WHERE user_id = ? AND date = ? AND completed = 0
        ORDER BY id DESC LIMIT 1
    """, (user["id"], today))
    session_row = cursor.fetchone()

    if session_row:
        # Update existing session
        cursor.execute("""
            UPDATE workout_sessions
            SET workout_name = ?, duration = ?, total_reps = ?, total_volume = ?, total_sets = ?, completed = 1
            WHERE id = ?
        """, (workout_name, duration, total_reps, total_volume, total_sets, session_row["id"]))
    else:
        # Fallback if no sets were logged but they finished anyway
        cursor.execute("""
            INSERT INTO workout_sessions (user_id, date, workout_name, duration, total_reps, total_volume, total_sets, completed)
            VALUES (?, ?, ?, ?, ?, ?, ?, 1)
        """, (user["id"], today, workout_name, duration, total_reps, total_volume, total_sets))
        
    conn.commit()
    conn.close()

    streaks = get_streaks(user["id"])
    return jsonify({
        "success": True,
        "streak": streaks["current_streak"],
        "total_days": streaks["total_workout_days"]
    })

@app.route("/api/select-package", methods=["POST"])
def api_select_package():
    user = get_user(session.get("user_id"))
    if not user:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json() or {}
    package = data.get("package", "PRO")
    update_user_package(user["id"], package)
    return jsonify({"success": True, "package": package})

@app.route("/api/log-meal", methods=["POST"])
def api_log_meal():
    user = get_user(session.get("user_id"))
    if not user:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json() or {}
    meal_type = data.get("meal_type", "Breakfast")
    food_name = data.get("food_name", "").strip()
    try:
        calories = int(data.get("calories", 0))
        protein = int(data.get("protein", 0))
        carbs = int(data.get("carbs", 0))
        fat = int(data.get("fat", 0))
        fiber = int(data.get("fiber", 0))
    except ValueError:
        return jsonify({"error": "Invalid values"}), 400

    if not food_name:
        return jsonify({"error": "Food name is required"}), 400

    today = date.today().isoformat()
    log_meal(user["id"], today, meal_type, food_name, calories, protein, carbs, fat, fiber)
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True, use_reloader=False)
