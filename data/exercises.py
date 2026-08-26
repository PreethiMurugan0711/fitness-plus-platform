EXERCISES = [
    {
        "id": "bench_press",
        "name": "Bench Press",
        "image": "/static/images/bench_press.png",
        "target_muscle": "Chest & Triceps",
        "category": "Chest",
        "equipment": "Barbell + Bench",
        "description": "A classic compound upper-body pushing exercise. Keep feet flat on floor, maintain a slight arch in lower back, and lower bar smoothly to mid-chest before driving upwards.",
        "instructions": [
            "Lie flat on the bench with your eyes directly under the racked barbell.",
            "Grip the bar slightly wider than shoulder-width with hands wrapped securely.",
            "Unrack the bar and hold it with arms locked over your sternum.",
            "Inhale and lower the bar in a controlled arc until it lightly touches your mid-chest.",
            "Exhale and press the bar explosively back to the starting locked position."
        ],
        "default_sets": 4,
        "default_reps": 10,
        "default_weight": 40.0,
        "default_rest": 90,
        "warmup_duration": 30,
        "is_compound": True
    },
    {
        "id": "squat",
        "name": "Squat",
        "image": "/static/images/hero_workout.png",
        "target_muscle": "Quadriceps & Glutes",
        "category": "Legs",
        "equipment": "Barbell / Dumbbells",
        "description": "The king of lower body movements. Develops quad size, posterior chain power, core stability, and functional leg drive.",
        "instructions": [
            "Stand with feet shoulder-width apart, toes pointing slightly outward.",
            "Rest the barbell securely on your upper traps or hold dumbbells at your sides.",
            "Brace your core, hinge your hips, and bend knees as if sitting into a chair.",
            "Descend until your thighs are at least parallel to the floor.",
            "Drive through mid-foot and heels to return to standing position."
        ],
        "default_sets": 4,
        "default_reps": 10,
        "default_weight": 50.0,
        "default_rest": 90,
        "warmup_duration": 30,
        "is_compound": True
    },
    {
        "id": "deadlift",
        "name": "Deadlift",
        "image": "/static/images/deadlift.png",
        "target_muscle": "Hamstrings & Lower Back",
        "category": "Back",
        "equipment": "Barbell",
        "description": "A total-body strength pillar that builds unmatched spinal erector, hamstring, glute, and grip strength.",
        "instructions": [
            "Stand with feet hip-width apart and the barbell over your mid-foot.",
            "Hinge at your hips and grip the bar just outside your shins.",
            "Engage your lats, pull chest tall, and flatten your lower back.",
            "Drive the floor away with your legs, keeping the bar close to your shins.",
            "Lock out hips and knees at the top without hyperextending your spine."
        ],
        "default_sets": 3,
        "default_reps": 8,
        "default_weight": 60.0,
        "default_rest": 120,
        "warmup_duration": 45,
        "is_compound": True
    },
    {
        "id": "pull_up",
        "name": "Pull-Up",
        "image": "/static/images/pull_up.svg",
        "target_muscle": "Latissimus Dorsi & Biceps",
        "category": "Back",
        "equipment": "Pull-up Bar",
        "description": "The ultimate test of relative upper body pulling strength that widens the back and fortifies the shoulders.",
        "instructions": [
            "Grip the pull-up bar with hands slightly wider than shoulder-width, palms facing away.",
            "Hang with arms fully extended and engage your shoulder blades downward.",
            "Pull your chest up toward the bar by driving your elbows down toward your ribs.",
            "Clear the bar with your chin, pause briefly at peak contraction.",
            "Lower yourself under full control back to a dead hang."
        ],
        "default_sets": 3,
        "default_reps": 8,
        "default_weight": 0.0,
        "default_rest": 60,
        "warmup_duration": 30,
        "is_compound": True
    },
    {
        "id": "push_up",
        "name": "Push-Up",
        "image": "/static/images/push_up.svg",
        "target_muscle": "Chest, Shoulders & Triceps",
        "category": "Chest",
        "equipment": "No Equipment",
        "description": "Essential bodyweight pushing fundamental that builds chest volume and teaches full body tension.",
        "instructions": [
            "Set your hands slightly wider than shoulder-width in a high plank position.",
            "Keep your body in a rigid straight line from head to heels.",
            "Lower your chest until it is an inch above the floor, elbows at roughly 45 degrees.",
            "Push forcefully through your palms back up to full extension."
        ],
        "default_sets": 3,
        "default_reps": 15,
        "default_weight": 0.0,
        "default_rest": 45,
        "warmup_duration": 20,
        "is_compound": True
    },
    {
        "id": "shoulder_press",
        "name": "Shoulder Press",
        "image": "/static/images/shoulder_press.png",
        "target_muscle": "Deltoids & Triceps",
        "category": "Shoulders",
        "equipment": "Dumbbells",
        "description": "Builds broad, powerful shoulders while reinforcing overhead stability and core endurance.",
        "instructions": [
            "Sit on a sturdy bench or stand with feet shoulder-width apart.",
            "Hold dumbbells at shoulder height with palms facing forward.",
            "Press the weights upward in a smooth arc until your arms are fully extended overhead.",
            "Slowly lower the dumbbells back to shoulder level under control."
        ],
        "default_sets": 3,
        "default_reps": 10,
        "default_weight": 16.0,
        "default_rest": 60,
        "warmup_duration": 30,
        "is_compound": True
    },
    {
        "id": "bicep_curl",
        "name": "Bicep Curl",
        "image": "/static/images/bicep_curl.svg",
        "target_muscle": "Biceps Brachii",
        "category": "Arms",
        "equipment": "Dumbbells",
        "description": "Isolates the front of the upper arms for maximum bicep hypertrophy and elbow flexor strength.",
        "instructions": [
            "Stand tall with dumbbells in each hand, arms hanging down, palms facing forward.",
            "Keep your elbows pinned close to your torso without swinging.",
            "Curl the weights upward by contracting your biceps until fully squeezed.",
            "Slowly lower the dumbbells back to full extension."
        ],
        "default_sets": 3,
        "default_reps": 12,
        "default_weight": 12.0,
        "default_rest": 45,
        "warmup_duration": 20,
        "is_compound": False
    },
    {
        "id": "tricep_extension",
        "name": "Tricep Extension",
        "image": "/static/images/tricep_extension.svg",
        "target_muscle": "Triceps Brachii",
        "category": "Arms",
        "equipment": "Dumbbells",
        "description": "Directly targets the long and lateral heads of the triceps for full arm thickness and lock-out strength.",
        "instructions": [
            "Hold a dumbbell overhead with both hands securely gripping the inner plate.",
            "Keep elbows pointed forward and close to your ears.",
            "Lower the weight behind your head by bending at the elbows.",
            "Extend your arms back to the starting overhead position and squeeze your triceps."
        ],
        "default_sets": 3,
        "default_reps": 12,
        "default_weight": 14.0,
        "default_rest": 45,
        "warmup_duration": 20,
        "is_compound": False
    },
    {
        "id": "dumbbell_row",
        "name": "Dumbbell Row",
        "image": "/static/images/dumbbell_row.png",
        "target_muscle": "Upper Back & Lats",
        "category": "Back",
        "equipment": "Dumbbells + Bench",
        "description": "Unilateral pulling movement that corrects muscle imbalances and enhances back density.",
        "instructions": [
            "Place one knee and one hand on a flat bench for support.",
            "Grip a dumbbell with your free hand, letting it hang straight down.",
            "Pull the dumbbell up toward your hip, driving with your elbow.",
            "Pause at the top to squeeze your back muscles, then lower with control."
        ],
        "default_sets": 3,
        "default_reps": 10,
        "default_weight": 18.0,
        "default_rest": 60,
        "warmup_duration": 30,
        "is_compound": True
    },
    {
        "id": "leg_press",
        "name": "Leg Press",
        "image": "/static/images/leg_press.svg",
        "target_muscle": "Quadriceps & Glutes",
        "category": "Legs",
        "equipment": "Machine / Gym",
        "description": "High-load leg builder that isolates the quads and glutes with reduced lower back strain.",
        "instructions": [
            "Sit firmly back in the leg press seat with feet shoulder-width on the sled.",
            "Release safety catches and inhale as you lower the sled towards your chest.",
            "Stop when knees reach a 90-degree angle.",
            "Press through your whole foot to push the sled back up without locking your knees."
        ],
        "default_sets": 3,
        "default_reps": 12,
        "default_weight": 80.0,
        "default_rest": 90,
        "warmup_duration": 30,
        "is_compound": True
    },
    {
        "id": "lunges",
        "name": "Lunges",
        "image": "/static/images/lunges.svg",
        "target_muscle": "Quadriceps, Glutes & Hamstrings",
        "category": "Legs",
        "equipment": "Dumbbells / Bodyweight",
        "description": "Dynamic unilateral leg exercise that enhances single-leg balance, stability, and athletic power.",
        "instructions": [
            "Stand tall holding dumbbells or hands on hips.",
            "Take a large step forward with one leg and lower hips until both knees are at 90 degrees.",
            "Keep torso upright and front knee tracking over the ankle.",
            "Push off the front foot to return to the standing starting position and switch legs."
        ],
        "default_sets": 3,
        "default_reps": 12,
        "default_weight": 10.0,
        "default_rest": 45,
        "warmup_duration": 20,
        "is_compound": True
    },
    {
        "id": "plank",
        "name": "Plank",
        "image": "/static/images/focus_flexibility.png",
        "target_muscle": "Core & Rectus Abdominis",
        "category": "Core",
        "equipment": "No Equipment",
        "description": "Isometric core hold that strengthens the deep abdominal wall and protects spinal integrity.",
        "instructions": [
            "Rest on your forearms with elbows directly beneath your shoulders.",
            "Extend legs straight back, resting on your toes.",
            "Engage your glutes and brace your abs as if expecting a punch.",
            "Hold a perfectly straight horizontal line from shoulders to ankles."
        ],
        "default_sets": 3,
        "default_reps": 45,
        "default_weight": 0.0,
        "default_rest": 45,
        "warmup_duration": 20,
        "is_compound": False
    },
    {
        "id": "mountain_climbers",
        "name": "Mountain Climbers",
        "image": "/static/images/kettlebell_swing.png",
        "target_muscle": "Core & Cardiovascular System",
        "category": "Cardio",
        "equipment": "No Equipment",
        "description": "High-cadence calisthenic movement that elevates heart rate and strengthens the entire core.",
        "instructions": [
            "Start in a solid high plank position with shoulders over your wrists.",
            "Drive your right knee up toward your chest without letting hips rise.",
            "Quickly jump and switch legs, driving the left knee up as the right leg extends.",
            "Maintain a steady, rhythmic, explosive pace."
        ],
        "default_sets": 3,
        "default_reps": 20,
        "default_weight": 0.0,
        "default_rest": 30,
        "warmup_duration": 20,
        "is_compound": False
    },
    {
        "id": "running",
        "name": "Running",
        "image": "/static/images/focus_cardio.png",
        "target_muscle": "Cardiovascular & Legs",
        "category": "Cardio",
        "equipment": "Treadmill / Outdoor",
        "description": "Fundamental aerobic exercise for cardiovascular conditioning, endurance, and fat oxidation.",
        "instructions": [
            "Maintain an upright posture with a slight forward lean from the ankles.",
            "Land softly on mid-foot beneath your center of gravity.",
            "Swing arms naturally in rhythm with your stride.",
            "Maintain a steady, controlled breathing cadence."
        ],
        "default_sets": 1,
        "default_reps": 20,
        "default_weight": 0.0,
        "default_rest": 60,
        "warmup_duration": 60,
        "is_compound": True
    }
]

def get_all_exercises():
    return EXERCISES

def get_exercise_by_name_or_id(query):
    query_lower = (query or "").lower().replace("-", "_").replace(" ", "_")
    for ex in EXERCISES:
        if ex["id"] == query_lower or ex["name"].lower() == (query or "").lower():
            return ex
    return None

def get_workout_routine_for_user(goal="Build Muscle"):
    goal_lower = (goal or "").lower()
    if "lose" in goal_lower or "slim" in goal_lower:
        return {
            "name": "Fat Burn & Metabolic Circuit",
            "exercises": ["mountain_climbers", "squat", "push_up", "lunges", "running"],
            "duration": 40
        }
    elif "strength" in goal_lower:
        return {
            "name": "Maximum Strength Pillar",
            "exercises": ["deadlift", "bench_press", "squat", "shoulder_press", "pull_up"],
            "duration": 50
        }
    else: # Build Muscle / General
        return {
            "name": "Chest & Triceps Power",
            "exercises": ["bench_press", "shoulder_press", "push_up", "tricep_extension", "plank"],
            "duration": 45
        }
