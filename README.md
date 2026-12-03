# FITBRO AI 💪

**Your Personal AI Fitness Assistant**

FITBRO AI is an early-stage fitness web-app backend. It provides an exercise library by body part and API endpoints for general nutrition guidance, workout schedules, progress entries, fitness preferences and an OpenAI-powered assistant.

## Features

- **Workout:** Look up exercises for chest, back, shoulders, biceps, triceps, legs and abs.
- **Nutrition:** Request general balanced-nutrition education and meal ideas.
- **Schedule:** View an example weekly workout schedule and submit a customized schedule.
- **Progress:** Submit an exercise and progress note.
- **Profile:** Submit experience level and equipment preferences.
- **AI Assistant:** Ask general fitness and exercise questions.

> **Development status:** This is a starter backend, not a finished website. The schedule, progress and profile endpoints currently return submitted data but do not save it permanently. A frontend, database, authentication and deployment configuration still need to be built.

## Project files

```text
fitbro-ai/
├── app.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- An OpenAI API key for AI-powered endpoints

## Run locally

1. Download or clone this repository.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set environment variables. For example, in a local `.env` file:

   ```env
   OPENAI_API_KEY=your_api_key_here
   OPENAI_MODEL=gpt-4.1-mini
   ```

4. Start the server:

   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:5000` in your browser.

**Never commit `.env` or your API key to GitHub.** Add `.env` to `.gitignore` before committing secrets or local configuration. Configure secrets through your hosting provider's environment-variable settings when deploying.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Basic application information |
| GET | `/api/health` | Server and AI configuration status |
| GET | `/api/workouts?body_part=chest` | Exercises for a body part |
| POST | `/api/nutrition` | General nutrition guidance |
| GET | `/api/schedule` | Example weekly schedule |
| POST | `/api/schedule` | Validate and return a custom schedule |
| POST | `/api/progress` | Receive a progress entry |
| POST | `/api/profile` | Receive fitness preferences |
| POST | `/api/assistant` | Ask FITBRO AI a question |

### Example AI request

Send a `POST` request to `/api/assistant` with JSON:

```json
{
  "message": "Explain beginner-friendly chest exercises."
}
```

### Example workout request

```text
GET /api/workouts?body_part=chest
```

Valid body parts: `chest`, `back`, `shoulders`, `biceps`, `triceps`, `legs`, `abs`.

## Safety and privacy

- Keep API keys private and out of source code.
- This starter version has no user authentication or database.
- Do not submit sensitive personal or medical information.
- Fitness responses are general educational information, not medical advice.
- Stop exercising if you experience pain and seek qualified guidance for medical concerns.

## Roadmap

- Build the mobile-friendly five-tab frontend.
- Add persistent database storage.
- Add secure user authentication and authorization.
- Connect frontend forms to the backend.
- Add exercise demonstrations and richer exercise data.
- Test and deploy the application.

## Project

**FITBRO AI** — built with Python, Flask and the OpenAI API.
