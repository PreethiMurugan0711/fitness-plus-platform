# FITNESS+ — Build Your Stronger Self

**FITNESS+** is a complete, modern fitness tracking and workout companion web application built with **Flask**, **SQLite**, **Jinja2**, and **Vanilla JavaScript**, reproducing the **Google Stitch UI Design** with 100% visual fidelity and responsive behavior across desktop and mobile.

---

## 🌟 Key Features

1. **Stitch-Faithful Visual Identity**:
   - Built directly from the Google Stitch design system (`DESIGN.md`).
   - Signature **Emerald Green** (`#006948` / `#059669`) and **Secondary Cyan/Teal** (`#006780`) color palette.
   - **Inter** typography, Bento-grid layouts, elevated ambient shadows, and Google Material Symbols.
2. **Dynamic 5-Step Onboarding**:
   - Seamless personal data collection (Name, Age, Height, Weight, Fitness Goals, Experience, Workout Location, and Gear).
3. **Automated BMI & Rule-Based Personalization Engine**:
   - Precise BMI calculation ($BMI = \frac{weight\_kg}{(height\_m)^2}$) with classification (Underweight, Normal, Overweight, Obesity).
   - Tailored focus area distribution (Strength, Cardio, Mobility ratios) and customized nutritional targets without external AI dependencies.
4. **Interactive Dashboard**:
   - Live Bento metric cards for BMI, Weight, Streak Counter with fire emoji (🔥), and Total Workout Days.
   - Featured "Today's Workout" card with exercise count, estimated duration, and quick-start actions.
   - Milestone celebration alerts for 7, 14, 30, 50, and 100-day streaks.
5. **Interactive Live Workout Session**:
   - **Pre-Exercise Warm-Up Timer**: 30-second audio-synthesized countdown with Pause, Resume, and Skip controls.
   - **Live Set & Volume Tracking**: Automatic volume computation ($Volume = Reps \times Weight$).
   - **Live Rest Timer**: Automatic rest phase countdown (45s–90s) with celebration cue and controls.
   - **Visual Progression**: Exercise progression bar, set counters, and duration clock.
6. **Workout Completion Celebration**:
   - Dynamic confetti celebration animation with summary stats (Exercises, Sets, Reps, Volume Lifted, Duration, and Streak updates).
7. **Progress Analytics & GitHub-Style Activity Heatmap**:
   - **Weight Trajectory Chart**: Interactive Chart.js line graph with brand emerald gradient fill.
   - **Workout Volume Chart**: Chart.js bar graph displaying total daily load lifted.
   - **6-Month Interactive Heatmap**: GitHub-style activity grid mapping daily workouts with hover tooltips ("*Date — X workouts*").
8. **Personalized Nutrition & Diet Plans**:
   - Dynamic meal breakdowns (Breakfast, Lunch, Snack, Dinner) tailored to user goals with calorie/protein targets and medical disclaimer.
9. **Membership Packages**:
   - Interactive tiered pricing (**FREE** ₹0, **PRO** ₹499, **PREMIUM** ₹999) with modal activation.
10. **User Profile & Editing**:
    - Full profile dashboard and edit form with server-side validation and weight history synchronization.

---

## 🛠 Technology Stack

- **Backend**: Python 3, Flask 3.x, Jinja2 Templates
- **Database**: SQLite 3 (parameterized queries, persistent storage)
- **Frontend**: HTML5, Vanilla CSS3, Tailwind CSS (configured with Stitch tokens), Vanilla JavaScript (ES6 Modules)
- **Visualizations**: Chart.js for line/bar analytics, interactive DOM-based GitHub heatmap
- **Icons & Typography**: Google Fonts (Inter), Google Material Symbols Outlined

---

## 📁 Project Structure

```
fitness-plus/
├── app.py                      # Core Flask application and routes
├── requirements.txt            # Python dependencies
├── README.md                   # Complete documentation
│
├── database/
│   ├── db.py                   # SQLite schema, queries, calculations, and streaks
│   └── fitness.db              # SQLite persistent database file (auto-created)
│
├── data/
│   └── exercises.py            # 14-exercise dataset and workout routine engine
│
├── static/
│   ├── css/
│   │   └── style.css           # Custom Stitch styles, confetti, and animations
│   ├── js/
│   │   ├── main.js             # Modals, toasts, navigation, package selection
│   │   ├── workout.js          # Active workout session and set tracking controller
│   │   ├── timer.js            # Modular warmup and rest timer engine with audio cues
│   │   ├── charts.js           # Chart.js weight and volume graph rendering
│   │   └── heatmap.js          # 6-month interactive GitHub activity heatmap
│   └── images/                 # Exercise illustrations and SVGs/GIFs (all 14 exercises)
│       ├── bench_press.svg
│       ├── squat.svg
│       ├── deadlift.svg
│       ├── pull_up.svg
│       ├── push_up.svg
│       ├── shoulder_press.svg
│       ├── bicep_curl.svg
│       ├── tricep_extension.svg
│       ├── dumbbell_row.svg
│       ├── leg_press.svg
│       ├── lunges.svg
│       ├── plank.svg
│       ├── mountain_climbers.svg
│       └── running.svg
│
├── templates/
│   ├── base.html               # Shared layout, navbar, mobile bottom navigation
│   ├── onboarding.html         # 5-step onboarding form
│   ├── personalized_result.html# Calculated plan and focus areas
│   ├── dashboard.html          # Main user dashboard
│   ├── workout.html            # Workout routine & exercise catalog
│   ├── workout_session.html    # Interactive workout session with timers
│   ├── workout_complete.html   # Celebration and metrics summary
│   ├── progress.html           # Progress analytics, charts, and heatmap
│   ├── diet.html               # Goal-based personalized nutrition
│   ├── packages.html           # Free, Pro, Premium pricing cards
│   ├── profile.html            # User profile dashboard
│   ├── edit_profile.html       # Profile edit form
│   ├── exercise_details.html   # Detailed exercise guide & volume targets
│   └── workout_history.html    # Completed session log table
│
├── tests/
│   └── test_fitness.py         # Unit test suite covering all modules
└── scripts/
    └── generate_exercise_assets.py # Exercise asset generation script
```

---

## 🗄 Database Schema

The application automatically creates and manages SQLite tables in `database/fitness.db`:

- **`users`**: `id`, `name`, `age`, `height`, `weight`, `goal`, `experience`, `workout_preference`, `equipment`, `package`, `created_at`
- **`workout_sessions`**: `id`, `user_id`, `date`, `workout_name`, `duration`, `total_reps`, `total_volume`, `total_sets`, `completed`, `created_at`
- **`workout_sets`**: `id`, `session_id`, `exercise_name`, `set_number`, `reps`, `weight`, `volume`, `rest_time`, `completed`
- **`weight_history`**: `id`, `user_id`, `date`, `weight`, `created_at`

---

## 🚀 Installation & Running

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```

### 3. Open in Browser
Visit **[http://127.0.0.1:5000](http://127.0.0.1:5000)** in your browser.

---

## 🧪 Running Automated Tests

Run the test suite with:
```bash
python -m unittest discover -s tests
```

---

## 📐 Calculations & Logic

- **BMI Calculation**:
  $$\text{BMI} = \frac{\text{weight in kg}}{(\text{height in cm} / 100)^2}$$
  - $< 18.5$: Underweight
  - $18.5 - 24.9$: Normal
  - $25.0 - 29.9$: Overweight
  - $30.0+$: Obesity
- **Workout Volume Calculation**:
  $$\text{Volume} = \text{Reps} \times \text{Weight (kg)}$$
- **Streak Calculation**:
  Consecutive unique dates with completed workout sessions leading up to the current date. Recalculated dynamically upon completing each workout session.
- **Activity Heatmap**:
  Aggregates workout session frequency across the past 26 weeks (~180 days) and colors each cell based on activity intensity level (0, 1, 2, 3+).

---

## 🎨 Exercise Assets (Replacing Media)

All 14 exercises have clean, local SVG and GIF illustrations located in:
```
static/images/
```
To replace an exercise illustration or add custom GIFs, place a `.gif` or `.svg` file with matching names in `static/images/`:
- `bench_press.gif`
- `squat.gif`
- `deadlift.gif`
- `pull_up.gif`
- `push_up.gif`
- `shoulder_press.gif`
- `bicep_curl.gif`
- `tricep_extension.gif`
- `dumbbell_row.gif`
- `leg_press.gif`
- `lunges.gif`
- `plank.gif`
- `mountain_climbers.gif`
- `running.gif`

---

## 📄 License
Created for FITNESS+ Platform. Built with Google Stitch Design Language.
