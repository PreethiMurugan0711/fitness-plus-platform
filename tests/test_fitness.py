import unittest
import os
import sys
import tempfile
from datetime import date, timedelta

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app
from database.db import (
    calculate_bmi, get_motivational_message, get_personalized_recommendation,
    init_db, create_user, get_user, update_user, get_streaks, get_weight_progress
)
from data.exercises import get_all_exercises, get_exercise_by_name_or_id

class FitnessPlusTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_bmi_calculation(self):
        # 75 kg, 180 cm -> 75 / (1.8^2) = 23.15 -> 23.1, Normal
        bmi, cat = calculate_bmi(75, 180)
        self.assertEqual(bmi, 23.1)
        self.assertEqual(cat, "Normal")

        # 50 kg, 175 cm -> 50 / (1.75^2) = 16.33 -> 16.3, Underweight
        bmi, cat = calculate_bmi(50, 175)
        self.assertEqual(bmi, 16.3)
        self.assertEqual(cat, "Underweight")

        # 90 kg, 175 cm -> 90 / (1.75^2) = 29.39 -> 29.4, Overweight
        bmi, cat = calculate_bmi(90, 175)
        self.assertEqual(bmi, 29.4)
        self.assertEqual(cat, "Overweight")

        # 110 kg, 175 cm -> 110 / (1.75^2) = 35.92 -> 35.9, Obesity
        bmi, cat = calculate_bmi(110, 175)
        self.assertEqual(bmi, 35.9)
        self.assertEqual(cat, "Obesity")

    def test_motivational_message(self):
        self.assertIn("single step", get_motivational_message(1))
        self.assertIn("strong habit", get_motivational_message(4))
        self.assertIn("One week", get_motivational_message(7))
        self.assertIn("Two weeks", get_motivational_message(20))
        self.assertIn("lifestyle", get_motivational_message(35))

    def test_personalized_recommendation(self):
        rec_muscle = get_personalized_recommendation("Build Muscle", "Beginner", "Dumbbells, Bench")
        self.assertEqual(rec_muscle["focus_title"], "BUILD MUSCLE & HYPERTROPHY")
        self.assertTrue(len(rec_muscle["focus_areas"]) >= 3)

        rec_fatloss = get_personalized_recommendation("Lose Weight", "Intermediate", "Resistance Bands")
        self.assertEqual(rec_fatloss["focus_title"], "FAT LOSS & METABOLIC CONDITIONING")

    def test_exercise_dataset(self):
        all_ex = get_all_exercises()
        self.assertEqual(len(all_ex), 14)
        
        bench = get_exercise_by_name_or_id("bench_press")
        self.assertIsNotNone(bench)
        self.assertEqual(bench["name"], "Bench Press")
        self.assertEqual(bench["default_sets"], 4)

        squat = get_exercise_by_name_or_id("squat")
        self.assertIsNotNone(squat)
        self.assertEqual(squat["name"], "Squat")

    def test_onboarding_and_profile_flow(self):
        # 1. Onboarding page loads
        response = self.client.get("/onboarding")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Build Your Stronger Self", response.data)

        # 2. Create profile
        response = self.client.post("/create-profile", data={
            "fullName": "Test Athlete",
            "age": "26",
            "height": "178",
            "weight": "74",
            "goal": "Build Muscle",
            "experience": "Intermediate",
            "location": "Gym",
            "equipment": ["Dumbbells", "Barbell", "Bench"]
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Personalized Fitness Plan", response.data)

        # 3. Dashboard loads with actual user data
        response = self.client.get("/dashboard")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Test Athlete", response.data)
        self.assertIn(b"74", response.data)

        # 4. Workout page loads
        response = self.client.get("/workout")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Workouts & Exercise Library", response.data)

        # 5. Active Workout Session loads
        response = self.client.get("/start-workout")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"ACTIVE WORKOUT", response.data)

        # 6. Complete Set API
        response = self.client.post("/api/complete-set", json={
            "exercise_name": "Bench Press",
            "set_number": 1,
            "reps": 10,
            "weight": 40.0,
            "volume": 400.0,
            "rest_time": 60
        })
        self.assertEqual(response.status_code, 200)
        json_data = response.get_json()
        self.assertTrue(json_data.get("success"))

        # 7. Complete Workout API
        response = self.client.post("/api/complete-workout", json={
            "workout_name": "Chest & Triceps",
            "duration": 45,
            "total_sets": 15,
            "total_reps": 150,
            "total_volume": 4250.0
        })
        self.assertEqual(response.status_code, 200)
        json_data = response.get_json()
        self.assertTrue(json_data.get("success"))
        self.assertGreaterEqual(json_data.get("streak", 0), 1)

        # 8. Progress page loads
        response = self.client.get("/progress")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"My Progress", response.data)

        # 9. Diet page loads
        response = self.client.get("/diet")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Personalized Nutrition Plan", response.data)

        # 10. Packages page loads
        response = self.client.get("/packages")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Choose Your Fitness Plan", response.data)

        # 11. Profile page loads
        response = self.client.get("/profile")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Test Athlete", response.data)

if __name__ == '__main__':
    unittest.main()
