import os

IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "static", "images")
os.makedirs(IMAGES_DIR, exist_ok=True)

exercises = {
    "bench_press": {
        "title": "Bench Press",
        "muscle": "Chest & Triceps",
        "icon": "fitness_center",
        "color1": "#006948",
        "color2": "#00855d",
        "accent": "#85f8c4",
        "svg_shapes": """
            <!-- Bench -->
            <rect x="140" y="240" width="200" height="20" rx="6" fill="#525d6c" />
            <rect x="180" y="260" width="16" height="60" fill="#3d4756" />
            <rect x="284" y="260" width="16" height="60" fill="#3d4756" />
            <!-- Person -->
            <ellipse cx="240" cy="225" rx="55" ry="18" fill="#191c1d" />
            <circle cx="170" cy="225" r="16" fill="#e1e3e4" />
            <!-- Barbell & Weights -->
            <line x1="160" y1="160" x2="320" y2="160" stroke="#85f8c4" stroke-width="8" stroke-linecap="round" />
            <rect x="150" y="135" width="14" height="50" rx="3" fill="#00855d" />
            <rect x="316" y="135" width="14" height="50" rx="3" fill="#00855d" />
            <!-- Arms holding bar -->
            <path d="M 210 225 L 215 165" stroke="#191c1d" stroke-width="12" stroke-linecap="round" />
            <path d="M 270 225 L 265 165" stroke="#191c1d" stroke-width="12" stroke-linecap="round" />
        """
    },
    "squat": {
        "title": "Squat",
        "muscle": "Quadriceps & Glutes",
        "icon": "directions_walk",
        "color1": "#006948",
        "color2": "#004e61",
        "accent": "#68dba9",
        "svg_shapes": """
            <!-- Head -->
            <circle cx="240" cy="115" r="18" fill="#e1e3e4" />
            <!-- Barbell on shoulders -->
            <line x1="130" y1="135" x2="350" y2="135" stroke="#68dba9" stroke-width="8" stroke-linecap="round" />
            <rect x="120" y="110" width="16" height="50" rx="4" fill="#00855d" />
            <rect x="344" y="110" width="16" height="50" rx="4" fill="#00855d" />
            <!-- Torso (Squat depth) -->
            <path d="M 240 133 L 230 200" stroke="#191c1d" stroke-width="26" stroke-linecap="round" />
            <!-- Thighs & Calves -->
            <path d="M 230 200 L 180 230 L 195 300" fill="none" stroke="#00855d" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" />
            <path d="M 230 200 L 290 230 L 285 300" fill="none" stroke="#00855d" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Floor line -->
            <line x1="130" y1="310" x2="350" y2="310" stroke="#bccac0" stroke-width="4" stroke-linecap="round" />
        """
    },
    "deadlift": {
        "title": "Deadlift",
        "muscle": "Hamstrings & Lower Back",
        "icon": "fitness_center",
        "color1": "#005137",
        "color2": "#121c2a",
        "accent": "#85f8c4",
        "svg_shapes": """
            <!-- Barbell on floor/shin -->
            <line x1="130" y1="260" x2="350" y2="260" stroke="#85f8c4" stroke-width="8" stroke-linecap="round" />
            <circle cx="140" cy="260" r="32" fill="#00855d" />
            <circle cx="340" cy="260" r="32" fill="#00855d" />
            <!-- Head & Torso -->
            <circle cx="215" cy="135" r="18" fill="#e1e3e4" />
            <path d="M 215 150 L 260 215" stroke="#191c1d" stroke-width="24" stroke-linecap="round" />
            <!-- Arms down gripping bar -->
            <path d="M 225 165 L 235 255" stroke="#3d4a42" stroke-width="14" stroke-linecap="round" />
            <!-- Legs hinged -->
            <path d="M 260 215 L 270 250 L 255 300" fill="none" stroke="#006948" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" />
        """
    },
    "pull_up": {
        "title": "Pull-Up",
        "muscle": "Lats & Biceps",
        "icon": "straighten",
        "color1": "#006780",
        "color2": "#006948",
        "accent": "#76dcff",
        "svg_shapes": """
            <!-- Overhead Bar -->
            <line x1="110" y1="80" x2="370" y2="80" stroke="#bccac0" stroke-width="10" stroke-linecap="round" />
            <!-- Head cleared above or near bar -->
            <circle cx="240" cy="95" r="18" fill="#e1e3e4" />
            <!-- V-Taper Torso -->
            <path d="M 240 115 L 240 210" stroke="#191c1d" stroke-width="26" stroke-linecap="round" />
            <!-- Arms bent at elbows -->
            <path d="M 170 80 L 195 125 L 230 125" fill="none" stroke="#76dcff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" />
            <path d="M 310 80 L 285 125 L 250 125" fill="none" stroke="#76dcff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Legs hanging -->
            <path d="M 240 210 L 235 290" stroke="#006780" stroke-width="16" stroke-linecap="round" />
            <path d="M 240 210 L 255 285" stroke="#006780" stroke-width="16" stroke-linecap="round" />
        """
    },
    "push_up": {
        "title": "Push-Up",
        "muscle": "Chest, Core & Triceps",
        "icon": "fitness_center",
        "color1": "#00855d",
        "color2": "#3d4756",
        "accent": "#85f8c4",
        "svg_shapes": """
            <!-- Floor -->
            <line x1="100" y1="280" x2="380" y2="280" stroke="#bccac0" stroke-width="4" />
            <!-- Body in plank straight line -->
            <circle cx="150" cy="205" r="16" fill="#e1e3e4" />
            <path d="M 160 215 L 320 250" stroke="#191c1d" stroke-width="22" stroke-linecap="round" />
            <!-- Arms pushing from floor -->
            <path d="M 180 220 L 195 245 L 190 280" fill="none" stroke="#85f8c4" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Feet on floor -->
            <circle cx="325" cy="275" r="8" fill="#525d6c" />
        """
    },
    "shoulder_press": {
        "title": "Shoulder Press",
        "muscle": "Deltoids & Triceps",
        "icon": "fitness_center",
        "color1": "#006948",
        "color2": "#6b7586",
        "accent": "#85f8c4",
        "svg_shapes": """
            <!-- Head & Torso -->
            <circle cx="240" cy="140" r="18" fill="#e1e3e4" />
            <path d="M 240 160 L 240 260" stroke="#191c1d" stroke-width="26" stroke-linecap="round" />
            <!-- Dumbbells overhead -->
            <path d="M 170 180 L 170 95" stroke="#3d4a42" stroke-width="12" stroke-linecap="round" />
            <path d="M 310 180 L 310 95" stroke="#3d4a42" stroke-width="12" stroke-linecap="round" />
            <rect x="150" y="80" width="40" height="15" rx="4" fill="#00855d" />
            <rect x="290" y="80" width="40" height="15" rx="4" fill="#00855d" />
        """
    },
    "bicep_curl": {
        "title": "Bicep Curl",
        "muscle": "Biceps Brachii",
        "icon": "fitness_center",
        "color1": "#006780",
        "color2": "#00855d",
        "accent": "#76dcff",
        "svg_shapes": """
            <!-- Head & Torso -->
            <circle cx="240" cy="115" r="18" fill="#e1e3e4" />
            <path d="M 240 135 L 240 240" stroke="#191c1d" stroke-width="26" stroke-linecap="round" />
            <!-- Left Arm Hanging, Right Arm Curled -->
            <path d="M 220 150 L 195 210 L 195 240" fill="none" stroke="#525d6c" stroke-width="12" stroke-linecap="round" />
            <path d="M 260 150 L 290 200 L 270 165" fill="none" stroke="#76dcff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Dumbbell at contraction -->
            <circle cx="270" cy="160" r="14" fill="#006780" />
            <circle cx="195" cy="245" r="12" fill="#525d6c" />
        """
    },
    "tricep_extension": {
        "title": "Tricep Extension",
        "muscle": "Triceps Brachii",
        "icon": "fitness_center",
        "color1": "#525d6c",
        "color2": "#006948",
        "accent": "#85f8c4",
        "svg_shapes": """
            <circle cx="230" cy="140" r="18" fill="#e1e3e4" />
            <path d="M 230 160 L 230 270" stroke="#191c1d" stroke-width="26" stroke-linecap="round" />
            <!-- Arms raised overhead with elbow bent back -->
            <path d="M 230 160 L 245 100 L 270 130" fill="none" stroke="#85f8c4" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Dumbbell behind head -->
            <rect x="260" y="125" width="24" height="30" rx="6" fill="#00855d" />
        """
    },
    "dumbbell_row": {
        "title": "Dumbbell Row",
        "muscle": "Upper Back & Lats",
        "icon": "fitness_center",
        "color1": "#006948",
        "color2": "#004e61",
        "accent": "#68dba9",
        "svg_shapes": """
            <!-- Bench -->
            <rect x="130" y="240" width="180" height="15" rx="4" fill="#525d6c" />
            <rect x="150" y="255" width="12" height="50" fill="#3d4756" />
            <!-- Torso bent flat -->
            <circle cx="160" cy="165" r="16" fill="#e1e3e4" />
            <path d="M 170 175 L 270 195" stroke="#191c1d" stroke-width="22" stroke-linecap="round" />
            <!-- Row arm pulling up -->
            <path d="M 210 185 L 215 140 L 225 160" fill="none" stroke="#68dba9" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" />
            <circle cx="225" cy="165" r="14" fill="#00855d" />
            <!-- Support hand and knee -->
            <line x1="180" y1="180" x2="180" y2="240" stroke="#3d4a42" stroke-width="10" />
            <circle cx="260" cy="240" r="10" fill="#191c1d" />
        """
    },
    "leg_press": {
        "title": "Leg Press",
        "muscle": "Quadriceps & Glutes",
        "icon": "fitness_center",
        "color1": "#005137",
        "color2": "#006780",
        "accent": "#b7eaff",
        "svg_shapes": """
            <!-- Seat and Incline Frame -->
            <line x1="140" y1="260" x2="190" y2="180" stroke="#525d6c" stroke-width="14" stroke-linecap="round" />
            <circle cx="180" cy="160" r="16" fill="#e1e3e4" />
            <!-- Legs pressing sled up-right -->
            <path d="M 210 240 L 260 170 L 310 130" fill="none" stroke="#b7eaff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Sled Plate -->
            <rect x="300" y="100" width="20" height="70" rx="4" transform="rotate(-30 300 100)" fill="#00855d" />
        """
    },
    "lunges": {
        "title": "Lunges",
        "muscle": "Quads & Glutes",
        "icon": "directions_walk",
        "color1": "#006948",
        "color2": "#76dcff",
        "accent": "#85f8c4",
        "svg_shapes": """
            <!-- Head & Torso tall -->
            <circle cx="220" cy="100" r="18" fill="#e1e3e4" />
            <path d="M 220 120 L 220 200" stroke="#191c1d" stroke-width="24" stroke-linecap="round" />
            <!-- Front Leg 90 deg -->
            <path d="M 220 200 L 280 220 L 280 280" fill="none" stroke="#00855d" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Back Leg 90 deg hovering -->
            <path d="M 220 200 L 160 220 L 150 280" fill="none" stroke="#525d6c" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Dumbbells at side -->
            <circle cx="210" cy="180" r="10" fill="#85f8c4" />
        """
    },
    "plank": {
        "title": "Plank",
        "muscle": "Core & Abs",
        "icon": "shield",
        "color1": "#00855d",
        "color2": "#006780",
        "accent": "#85f8c4",
        "svg_shapes": """
            <line x1="90" y1="280" x2="390" y2="280" stroke="#bccac0" stroke-width="4" />
            <!-- Head -->
            <circle cx="150" cy="210" r="16" fill="#e1e3e4" />
            <!-- Rigid straight line body -->
            <path d="M 160 220 L 330 240" stroke="#191c1d" stroke-width="22" stroke-linecap="round" />
            <!-- Forearm on floor -->
            <path d="M 180 225 L 180 280 L 210 280" fill="none" stroke="#85f8c4" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Toes on floor -->
            <circle cx="335" cy="275" r="8" fill="#525d6c" />
        """
    },
    "mountain_climbers": {
        "title": "Mountain Climbers",
        "muscle": "Core & Cardio",
        "icon": "directions_run",
        "color1": "#006948",
        "color2": "#ba1a1a",
        "accent": "#85f8c4",
        "svg_shapes": """
            <line x1="90" y1="280" x2="390" y2="280" stroke="#bccac0" stroke-width="4" />
            <circle cx="150" cy="190" r="16" fill="#e1e3e4" />
            <!-- High plank torso -->
            <path d="M 160 200 L 280 180" stroke="#191c1d" stroke-width="22" stroke-linecap="round" />
            <!-- Hands straight -->
            <line x1="170" y1="205" x2="165" y2="280" stroke="#3d4a42" stroke-width="12" stroke-linecap="round" />
            <!-- Driving knee forward, back leg extended -->
            <path d="M 270 185 L 215 225 L 220 260" fill="none" stroke="#85f8c4" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" />
            <path d="M 280 180 L 340 235 L 345 280" fill="none" stroke="#525d6c" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" />
        """
    },
    "running": {
        "title": "Running",
        "muscle": "Cardiovascular & Legs",
        "icon": "directions_run",
        "color1": "#006780",
        "color2": "#00855d",
        "accent": "#76dcff",
        "svg_shapes": """
            <!-- Head & leaning torso -->
            <circle cx="250" cy="100" r="18" fill="#e1e3e4" />
            <path d="M 245 120 L 230 200" stroke="#191c1d" stroke-width="24" stroke-linecap="round" />
            <!-- Pumping arms -->
            <path d="M 240 140 L 205 160 L 220 185" fill="none" stroke="#76dcff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" />
            <path d="M 240 140 L 275 160 L 265 195" fill="none" stroke="#3d4a42" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" />
            <!-- Sprinting legs -->
            <path d="M 230 200 L 285 225 L 260 290" fill="none" stroke="#00855d" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" />
            <path d="M 230 200 L 175 240 L 160 290" fill="none" stroke="#006780" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" />
        """
    }
}

for slug, data in exercises.items():
    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 360" width="100%" height="100%">
  <defs>
    <linearGradient id="grad_{slug}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{data['color1']}" stop-opacity="0.12" />
      <stop offset="100%" stop-color="{data['color2']}" stop-opacity="0.22" />
    </linearGradient>
    <radialGradient id="glow_{slug}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{data['accent']}" stop-opacity="0.3" />
      <stop offset="100%" stop-color="{data['accent']}" stop-opacity="0" />
    </radialGradient>
  </defs>
  <!-- Background Card Canvas -->
  <rect width="480" height="360" rx="20" fill="#f3f4f5" />
  <rect width="480" height="360" rx="20" fill="url(#grad_{slug})" />
  <circle cx="240" cy="180" r="130" fill="url(#glow_{slug})" />
  
  <!-- Grid Accent Lines -->
  <line x1="40" y1="180" x2="440" y2="180" stroke="#bccac0" stroke-width="1" stroke-dasharray="6,6" opacity="0.4" />
  <line x1="240" y1="40" x2="240" y2="320" stroke="#bccac0" stroke-width="1" stroke-dasharray="6,6" opacity="0.4" />

  <!-- Exercise Artwork -->
  {data['svg_shapes']}

  <!-- Badge / Tag -->
  <g transform="translate(24, 24)">
    <rect width="130" height="32" rx="16" fill="#ffffff" filter="drop-shadow(0px 2px 8px rgba(0,0,0,0.08))" />
    <text x="65" y="21" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="{data['color1']}" text-anchor="middle">{data['muscle'].split('&')[0].strip()}</text>
  </g>
</svg>"""

    file_path = os.path.join(IMAGES_DIR, f"{slug}.svg")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    
    # Also create .gif alias or file if referenced
    gif_path = os.path.join(IMAGES_DIR, f"{slug}.gif")
    if not os.path.exists(gif_path):
        with open(gif_path, "w", encoding="utf-8") as f:
            f.write(svg_content)

print("Generated all 14 exercise SVG and GIF assets successfully.")
