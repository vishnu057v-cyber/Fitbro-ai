import os
from flask import Flask, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
client = OpenAI(api_key=API_KEY) if API_KEY else None

WORKOUTS = {
    "chest": [
        {"name": "Push-ups", "equipment": "No equipment", "level": "Beginner",
         "instructions": "Keep your body aligned and lower yourself with control."},
        {"name": "Dumbbell Bench Press", "equipment": "Dumbbells and bench", "level": "Intermediate",
         "instructions": "Press the dumbbells upward with controlled movement."},
        {"name": "Cable Chest Fly", "equipment": "Cable machine", "level": "Intermediate",
         "instructions": "Bring your arms together smoothly without forcing the movement."}
    ],
    "back": [
        {"name": "Lat Pulldown", "equipment": "Cable machine", "level": "Beginner",
         "instructions": "Pull the bar toward your upper chest with control."},
        {"name": "Seated Cable Row", "equipment": "Cable machine", "level": "Beginner",
         "instructions": "Pull toward your torso while maintaining a comfortable posture."}
    ],
    "shoulders": [
        {"name": "Lateral Raise", "equipment": "Dumbbells", "level": "Beginner",
         "instructions": "Raise your arms smoothly to the sides."},
        {"name": "Shoulder Press", "equipment": "Dumbbells", "level": "Intermediate",
         "instructions": "Press upward without arching your back."}
    ],
    "biceps": [
        {"name": "Dumbbell Curl", "equipment": "Dumbbells", "level": "Beginner",
         "instructions": "Bend your elbows while keeping them near your sides."},
        {"name": "Hammer Curl", "equipment": "Dumbbells", "level": "Beginner",
         "instructions": "Keep your palms facing each other during the curl."}
    ],
    "triceps": [
        {"name": "Triceps Pushdown", "equipment": "Cable machine", "level": "Beginner",
         "instructions": "Extend your elbows smoothly."},
        {"name": "Overhead Triceps Extension", "equipment": "Dumbbell", "level": "Intermediate",
         "instructions": "Move your forearms carefully while keeping your upper arms stable."}
    ],
    "legs": [
        {"name": "Bodyweight Squat", "equipment": "No equipment", "level": "Beginner",
         "instructions": "Squat comfortably while keeping your feet stable."},
        {"name": "Leg Press", "equipment": "Leg press machine", "level": "Intermediate",
         "instructions": "Press smoothly without locking your knees."}
    ],
    "abs": [
        {"name": "Plank", "equipment": "No equipment", "level": "Beginner",
         "instructions": "Maintain a comfortable straight-body position."},
        {"name": "Dead Bug", "equipment": "No equipment", "level": "Beginner",
         "instructions": "Move opposite arm and leg slowly while maintaining control."}
    ]
}

SYSTEM_PROMPT = """
You are FITBRO AI, a friendly fitness education assistant.
Explain exercises, general balanced nutrition, workout planning and fitness concepts.
Give age-appropriate, health-conscious guidance. Do not encourage extreme exercise,
restrictive diets, calorie limits or training through pain. Do not diagnose injuries
or medical conditions. Encourage users to stop if they experience pain and seek
qualified professional guidance for medical concerns. Do not claim to save data or
change schedules; the application does not yet have persistent storage.
"""

def ask_ai(message, category="general"):
    if client is None:
        return None, "OpenAI API key is not configured."
    try:
        response = client.responses.create(
            model=MODEL,
            instructions=SYSTEM_PROMPT,
            input=f"Category: {category}\nUser: {message}"
        )
        return response.output_text, None
    except Exception:
        app.logger.exception("OpenAI request failed")
        return None, "AI service is temporarily unavailable."

@app.route("/")
def home():
    return jsonify({
        "app": "FITBRO AI",
        "message": "Welcome to your personal fitness assistant!",
        "features": ["Workout", "Nutrition", "Schedule", "Progress", "Profile", "AI Assistant"]
    })

@app.route("/api/workouts", methods=["GET"])
def workouts():
    body_part = request.args.get("body_part", "").lower().strip()
    if body_part not in WORKOUTS:
        return jsonify({
            "error": "Invalid body part",
            "available_parts": list(WORKOUTS.keys())
        }), 400
    return jsonify({"body_part": body_part, "exercises": WORKOUTS[body_part]})

@app.route("/api/nutrition", methods=["POST"])
def nutrition():
    data = request.get_json(silent=True) or {}
    preference = data.get("preference", "")
    if not isinstance(preference, str) or len(preference) > 500:
        return jsonify({"error": "Invalid preference"}), 400
    answer, error = ask_ai(
        "Give general balanced nutrition education and practical meal ideas. "
        f"Food preference: {preference}", "nutrition"
    )
    if error:
        return jsonify({"error": error}), 503
    return jsonify({"nutrition_guidance": answer})

DEFAULT_SCHEDULE = {
    "Monday": ["Chest", "Triceps"],
    "Tuesday": ["Back", "Biceps"],
    "Wednesday": ["Legs"],
    "Thursday": ["Shoulders"],
    "Friday": ["Chest", "Abs"],
    "Saturday": ["Full Body"],
    "Sunday": ["Rest"]
}

@app.route("/api/schedule", methods=["GET", "POST"])
def schedule():
    if request.method == "GET":
        return jsonify({"schedule": DEFAULT_SCHEDULE, "persistent_storage": False})

    data = request.get_json(silent=True) or {}
    custom_schedule = data.get("schedule")
    if not isinstance(custom_schedule, dict):
        return jsonify({"error": "Schedule must be an object"}), 400

    allowed_days = set(DEFAULT_SCHEDULE)
    if not set(custom_schedule).issubset(allowed_days):
        return jsonify({"error": "Invalid day in schedule"}), 400

    for day, activities in custom_schedule.items():
        if not isinstance(activities, list) or len(activities) > 10:
            return jsonify({"error": "Invalid activities"}), 400
        if not all(isinstance(item, str) and len(item) <= 60 for item in activities):
            return jsonify({"error": "Invalid activity name"}), 400

    return jsonify({
        "message": "Custom schedule received (not permanently saved yet).",
        "schedule": custom_schedule,
        "saved": False
    })

@app.route("/api/progress", methods=["POST"])
def progress():
    data = request.get_json(silent=True) or {}
    exercise = data.get("exercise", "")
    notes = data.get("notes", "")
    if not isinstance(exercise, str) or not exercise.strip() or len(exercise) > 100:
        return jsonify({"error": "A valid exercise name is required"}), 400
    if not isinstance(notes, str) or len(notes) > 500:
        return jsonify({"error": "Invalid progress notes"}), 400
    return jsonify({
        "message": "Progress entry received (not permanently saved yet).",
        "exercise": exercise,
        "notes": notes,
        "saved": False
    })

@app.route("/api/profile", methods=["POST"])
def profile():
    data = request.get_json(silent=True) or {}
    experience = data.get("experience", "beginner")
    equipment = data.get("equipment", [])
    if experience not in ["beginner", "intermediate", "advanced"]:
        return jsonify({"error": "Invalid experience level"}), 400
    if not isinstance(equipment, list) or len(equipment) > 20:
        return jsonify({"error": "Invalid equipment list"}), 400
    if not all(isinstance(item, str) and len(item) <= 60 for item in equipment):
        return jsonify({"error": "Invalid equipment item"}), 400
    return jsonify({
        "message": "Profile received (not permanently saved yet).",
        "experience": experience,
        "equipment": equipment,
        "saved": False
    })

@app.route("/api/assistant", methods=["POST"])
def assistant():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")
    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Please enter a message"}), 400
    if len(message) > 3000:
        return jsonify({"error": "Message is too long"}), 400
    answer, error = ask_ai(message.strip())
    if error:
        return jsonify({"error": error}), 503
    return jsonify({"assistant": "FITBRO AI", "reply": answer})

@app.route("/api/health")
def health():
    return jsonify({"status": "running", "ai_configured": client is not None})

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
