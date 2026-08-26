import sqlite3
import os

DB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "database")
DB_PATH = os.path.join(DB_DIR, "fitness.db")

def reset_user_data():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        cursor.execute("DELETE FROM users;")
        cursor.execute("DELETE FROM workout_sessions;")
        cursor.execute("DELETE FROM workout_sets;")
        cursor.execute("DELETE FROM weight_history;")
        cursor.execute("DELETE FROM diet_logs;")
        conn.commit()
        print("Successfully reset all user data (schema and exercises preserved).")
    except Exception as e:
        print(f"Error resetting database: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    reset_user_data()
