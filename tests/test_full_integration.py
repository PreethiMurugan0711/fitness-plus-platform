"""
Comprehensive Verification Script for FITNESS+
Tests all web routes, form submissions, workout flows, API endpoints,
and database persistence.
"""
import unittest
from app import app
from database.db import get_db_connection, init_db, get_user, get_streaks, get_weight_progress, get_volume_history

class FitnessAppFullIntegrationTest(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
        with self.app.app_context():
            init_db()

    def test_complete_user_lifecycle(self):
        # 1. Onboarding Page
        res = self.client.get('/onboarding')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Build Your Stronger Self', res.data)

        # 2. Create Profile Form Submission
        profile_data = {
            'fullName': 'Devin Vance',
            'age': '29',
            'height': '182',
            'weight': '78',
            'goal': 'build_muscle',
            'experience': 'intermediate',
            'location': 'gym',
            'equipment': ['Barbell', 'Dumbbells']
        }
        res = self.client.post('/create-profile', data=profile_data, follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Your Personalized Fitness Plan', res.data)
        self.assertIn(b'Normal', res.data)

        # 3. Dashboard
        res = self.client.get('/dashboard')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Devin Vance', res.data)
        self.assertIn(b"Today's Workout", res.data)
        self.assertIn(b'Recommended Exercises', res.data)

        # 4. Exercise Detail
        res = self.client.get('/exercise/bench_press')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Bench Press', res.data)

        # 5. Start Workout Routine
        res = self.client.get('/start-workout')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Complete Set', res.data)

        # 6. Complete Sets via API
        set_data = {
            'exercise_name': 'Bench Press',
            'set_number': 1,
            'reps': 10,
            'weight': 60.0
        }
        res = self.client.post('/api/complete-set', json=set_data)
        self.assertEqual(res.status_code, 200)
        json_resp = res.get_json()
        self.assertTrue(json_resp.get('success'))
        self.assertEqual(json_resp.get('volume'), 600.0)

        # Log Set 2
        set_data2 = {
            'exercise_name': 'Bench Press',
            'set_number': 2,
            'reps': 8,
            'weight': 65.0
        }
        res = self.client.post('/api/complete-set', json=set_data2)
        self.assertEqual(res.status_code, 200)

        # 7. Complete Workout via API
        workout_data = {
            'duration_minutes': 42,
            'exercises_completed': 4,
            'total_sets': 12,
            'total_reps': 120,
            'total_volume': 4800.0,
            'workout_title': 'Chest & Triceps Power'
        }
        res = self.client.post('/api/complete-workout', json=workout_data)
        self.assertEqual(res.status_code, 200)
        json_resp = res.get_json()
        self.assertTrue(json_resp.get('success'))
        self.assertGreaterEqual(json_resp.get('streak', 0), 1)

        # 8. Workout Complete Celebration Page
        res = self.client.get('/workout-complete')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Workout Complete', res.data)

        # 9. Progress Analytics Page
        res = self.client.get('/progress')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'My Progress', res.data)
        self.assertIn(b'Activity Heatmap', res.data)

        # 10. Progress JSON API (Zero mock data)
        res = self.client.get('/api/progress')
        self.assertEqual(res.status_code, 200)
        p_data = res.get_json()
        self.assertIn('weight_history', p_data)
        self.assertIn('volume_history', p_data)
        self.assertIn('heatmap_days', p_data)
        self.assertGreaterEqual(len(p_data['volume_history']), 1)

        # 11. Diet Plan Page
        res = self.client.get('/diet')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Your Personalized Nutrition Plan', res.data)
        self.assertIn(b'Nutritional Disclaimer', res.data)

        # 12. Fitness Packages Page & Selection
        res = self.client.get('/packages')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Choose Your Fitness Plan', res.data)

        res = self.client.post('/package-selected', data={'package_tier': 'PRO'}, follow_redirects=True)
        self.assertEqual(res.status_code, 200)

        # 13. Profile & Edit Profile Page
        res = self.client.get('/profile')
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Devin Vance', res.data)

        edit_data = {
            'name': 'Devin Vance Updated',
            'age': '30',
            'height': '182',
            'weight': '77.5',
            'goal': 'Build Muscle',
            'experience': 'Advanced',
            'location': 'Gym',
            'equipment': ['Barbell', 'Dumbbells', 'Cable Machine']
        }
        res = self.client.post('/edit-profile', data=edit_data, follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn(b'Devin Vance Updated', res.data)

if __name__ == '__main__':
    unittest.main()
