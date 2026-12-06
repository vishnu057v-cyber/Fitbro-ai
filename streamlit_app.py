import time
import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="FITBRO AI",
    page_icon="💪",
    layout="wide",
)

SYSTEM_INSTRUCTION = """
You are FITBRO AI, a friendly, age-appropriate fitness learning assistant.
Give general educational information, not medical diagnosis or treatment.
Encourage safe technique, gradual progress, rest, sleep, hydration, and balanced
meals. Do not promote extreme exercise, restrictive diets, calorie targets,
supplements, or judging bodies by appearance. If a user mentions pain, injury,
dizziness, or feeling unwell during exercise, advise them to stop and speak
with a trusted adult and a qualified health professional.
Keep answers practical, respectful, and easy to understand.

PROJECT INFORMATION:

FITBRO AI is a fitness learning assistant project.

Project owner and creator: MahaVishnu.

Developed with AI assistance using Python,
Streamlit and Google Gemini API.

The project code was created with guidance
and AI-generated code assistance from ChatGPT.

If someone asks who created FITBRO AI, explain
that Vishnu initiated, configured and manages
the project with AI assistance.


"""

st.title("💪 FITBRO AI")
st.caption("Your friendly fitness learning companion")

def read_api_key():
    """Read the Gemini key from Streamlit Secrets or a local environment variable."""
    try:
        key = st.secrets.get("GOOGLE_API_KEY", "")
        if key:
            return key
    except Exception:
        pass
    return os.getenv("GOOGLE_API_KEY", "")

def ask_gemini(prompt, history=None):
    api_key = read_api_key()
    if not api_key:
        st.error(
            "Gemini is not connected yet. Add GOOGLE_API_KEY in "
            "Streamlit → App settings → Secrets, then reboot the app."
        )
        return None
    if not prompt or not prompt.strip():
        return None
    now = time.time()

    last_request = st.session_state.get("last_gemini_request", 0)

    if now - last_request < 10:
        return "⏳ Please wait 10 seconds between requests."

    st.session_state["last_gemini_request"] = now

    try:
        client = genai.Client(api_key=api_key)
        chat_history = history or []
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=chat_history + [prompt],
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.6,
                max_output_tokens=900,
            ),
        )
        return response.text or "I couldn't create a text answer. Please try again."
  
    except Exception as e:
        error_message = str(e)

        if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
            st.warning(
            "⏳ FITBRO AI is taking a short break! "
            "We've reached today's free AI request limit. "
            "Please try again after the quota resets."
        )

        elif "503" in error_message or "UNAVAILABLE" in error_message:
            st.warning(
            "🔄 Gemini is temporarily busy. "
            "Please try again in a few minutes."
        )

        else:
            st.error(
            "Something went wrong while contacting Gemini. "
            "Please try again later."
        )

workout_tab, nutrition_tab, schedule_tab, assistant_tab = st.tabs(
    ["🏋️ Workout ideas", "🥗 Nutrition learning", "📅 Weekly plan", "🤖 AI assistant"]
)

with workout_tab:
    st.subheader("Explore workout ideas")
    focus = st.selectbox(
        "Choose a focus",
        ["Full body", "Chest", "Back", "Shoulders", "Arms", "Legs", "Core"],
    )
    experience = st.selectbox("Experience", ["Beginner", "Some experience"])
    if st.button("Generate workout ideas"):
        prompt = (
            f"Suggest a safe, general {experience.lower()} learning session focused on {focus}. "
            "Include a gentle warm-up, a few accessible exercise ideas, technique reminders, "
            "rest guidance, and a cool-down. Include easier alternatives. Avoid maximum lifts, "
            "training to failure, or rigid intense prescriptions."
        )
        with st.spinner("FITBRO AI is preparing ideas..."):
            answer = ask_gemini(prompt)
        if answer:
            st.markdown(answer)
    st.info("Use comfortable movements, learn correct technique, and take rest when needed.")
    
    st.subheader("🖼️ FITBRO AI Visual Exercise Guide")

    visual_choice = st.selectbox(
            "Choose an exercise to view",
            ["Squat", "Push-up", "Bird Dog"]
        )

    if visual_choice == "Squat":
        st.image(
                "https://commons.wikimedia.org/wiki/Special:FilePath/Squats.svg",
                use_container_width=True
            )
        st.caption("Squat illustration — Wikimedia Commons, Everkinetic.")

    elif visual_choice == "Push-up":
        st.image(
                "https://commons.wikimedia.org/wiki/Special:FilePath/Push-up.jpg",
                use_container_width=True
            )
        st.caption("Push-up photo — Uzltt123, CC BY-SA 4.0.")

    elif visual_choice == "Bird Dog":
        st.image(
                "https://commons.wikimedia.org/wiki/Special:FilePath/Bird_dog_exercise.jpg",
                use_container_width=True
            )
        st.caption("Bird Dog photo — PTPioneer, CC BY 2.0.")
    
        st.image(
        "fitbro_exercise_guide.png",
        caption="FITBRO AI - Exercise Guide",
        use_container_width=True
    )

        exercises = {
        "Push-up": [
            "Step 1: Start in a plank position with hands under your shoulders.",
            "Step 2: Bend your elbows and lower your chest comfortably.",
            "Step 3: Push back up while keeping your body aligned."
        ],
        "Squat": [
            "Step 1: Stand with feet about shoulder-width apart.",
            "Step 2: Push your hips back and bend your knees.",
            "Step 3: Return to standing smoothly."
        ],
        "Pull-up": [
            "Step 1: Hold a secure pull-up bar with a comfortable grip.",
            "Step 2: Pull yourself upward with control.",
            "Step 3: Lower yourself slowly. Use assistance if needed."
        ],
        "Bench Press": [
            "Step 1: Lie comfortably on the bench with feet supported.",
            "Step 2: Hold the bar with a secure grip.",
            "Step 3: Lower it with control and press upward.",
            "Safety: Use a qualified spotter and appropriate supervision."
        ],
        "Leg Press": [
            "Step 1: Sit with your back supported and feet on the platform.",
            "Step 2: Push the platform away without locking your knees.",
            "Step 3: Return slowly without lifting your hips."
        ],
        "Shoulder Press": [
            "Step 1: Sit upright with dumbbells around shoulder height.",
            "Step 2: Press upward smoothly.",
            "Step 3: Lower the dumbbells with control."
        ],
        "Bird Dog": [
            "Step 1: Start on your hands and knees.",
            "Step 2: Extend one arm and the opposite leg.",
            "Step 3: Return slowly and switch sides."
        ],
        "Bicep Curl": [
            "Step 1: Hold dumbbells beside your body.",
            "Step 2: Bend your elbows and curl upward.",
            "Step 3: Lower slowly without swinging."
        ],
        "Hammer Curl": [
            "Step 1: Hold dumbbells with palms facing inward.",
            "Step 2: Curl the dumbbells toward your shoulders.",
            "Step 3: Lower them slowly."
        ],
        "Triceps Extension": [
            "Step 1: Hold one dumbbell securely with both hands.",
            "Step 2: Position it behind your head with elbows pointing upward.",
            "Step 3: Extend your arms comfortably and lower slowly."
        ]
    }

    selected_exercise = st.selectbox(
        "Choose an exercise",
        list(exercises.keys())
    )

    st.markdown(f"### 🏋️ {selected_exercise}")

    for step in exercises[selected_exercise]:
        st.write("•", step)

    st.caption(
        "Learn proper technique, use comfortable movements, "
        "and ask a qualified coach for help with gym equipment."
    )


with nutrition_tab:
    st.subheader("Learn about balanced nutrition")
    topic = st.selectbox(
        "Choose a topic",
        [
            "What makes a balanced meal?",
            "Everyday snack ideas",
            "Hydration and activity",
            "Why sleep and regular meals matter",
            "Protein, carbohydrates and fats",
        ],
    )
    if st.button("Explain nutrition topic"):
        prompt = (
            f"Explain '{topic}' in simple, practical language for a teenager. "
            "Give balanced, non-restrictive examples. Do not give weight-loss diets, "
            "calorie targets, or supplement recommendations."
        )
        with st.spinner("Preparing an explanation..."):
            answer = ask_gemini(prompt)
        if answer:
            st.markdown(answer)

with schedule_tab:
    st.subheader("Create a balanced weekly activity plan")
    st.write("Choose a mix of activity, enjoyable movement, and recovery.")
    options = [
        "Rest / gentle movement",
        "Full-body basics",
        "Walking or enjoyable cardio",
        "Mobility and stretching",
        "Sports or fun activity",
        "Technique practice",
    ]
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    plan = {}
    for day in days:
        plan[day] = st.selectbox(day, options, key=f"plan_{day}")
    if st.button("Review my weekly plan"):
        summary = "\n".join(f"{day}: {activity}" for day, activity in plan.items())
        prompt = (
            "Review this general weekly activity plan for balance and recovery. "
            "Suggest gentle adjustments if useful; do not make it more intense.\n\n"
            + summary
        )
        with st.spinner("Reviewing your plan..."):
            answer = ask_gemini(prompt)
        if answer:
            st.markdown(answer)

with assistant_tab:
    st.subheader("Chat with FITBRO AI")
    st.write("Ask about exercise basics, technique, recovery, or balanced everyday nutrition.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_text = st.chat_input("Ask FITBRO AI a question...")
    if user_text:
        st.session_state.messages.append({"role": "user", "content": user_text})
        with st.chat_message("user"):
            st.markdown(user_text)

        recent_messages = st.session_state.messages[-10:]
        conversation = []
        for message in recent_messages:
            role = "User" if message["role"] == "user" else "FITBRO AI"
            conversation.append(f"{role}: {message['content']}")
        prompt = "\n\n".join(conversation) + "\n\nFITBRO AI:"

        with st.chat_message("assistant"):
            with st.spinner("FITBRO AI is thinking..."):
                answer = ask_gemini(prompt)
            if answer:
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

st.divider()
st.caption(
    "FITBRO AI provides general educational information and is not a substitute "
    "for a qualified coach or healthcare professional."
)
