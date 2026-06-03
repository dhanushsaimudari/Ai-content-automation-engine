# 🎙️ Global YouTube Script Architect

A modern, full-stack AI automation platform that converts any video concept into a production-ready, structured YouTube video script. Built with **FastAPI (Python)** on the backend and **SvelteKit (Svelte 5)** on the frontend, the application utilizes **Google's Gemini 2.5 Flash** model to generate tailored content metadata, chronological voiceover scripts, and matching visual prompts across any content niche.

## 🚀 Key Features

* **Dynamic Niche Adaptation:** Supports 8 distinct content channel styles (including Tech, Finance, Education, Comedy, Gaming, and Vlogs). The underlying Gemini system instruction dynamically adjusts its tone, visuals, and vocabulary to match the expected audience.
* **Granular Duration Controls:** Features an interactive video length element, allowing creators to dynamically scale script pacing and timeline generation from 2 minutes up to a maximum of 20 minutes.
* **Strictly Typed JSON Outputs:** Uses `Pydantic` data structures mapped straight to the Gemini `response_schema` to guarantee that the LLM always returns a perfectly parsed JSON array without code degradation.
* **Svelte 5 Reactive Architecture:** Leverages the latest Svelte 5 `$state()` runes for asynchronous state management and real-time frontend responsiveness.
* **One-Click Clipboard Controls:** Features built-in copy components allowing users to easily grab individual titles, optimized tag strings, or the entire script structure instantly.

## 🛠️ Project Tech Stack

* **Frontend Framework:** SvelteKit (with TypeScript & Svelte 5 Runes architecture)
* **Backend Framework:** FastAPI (Python 3.10+)
* **AI Engine Integration:** Google GenAI SDK (`gemini-2.5-flash`)
* **Data Validation Engine:** Pydantic v2
* **Server Protocol Engine:** Uvicorn (Asynchronous Server Gateway)

---

## 📁 Repository Structure

```text
ai-content-automation/
├── backend/
│   ├── app.py               # FastAPI server & Gemini pipeline
│   └── requirements.txt     # Python dependencies
└── frontend/
    ├── src/
    │   └── routes/
    │       └── +page.svelte # Svelte 5 Reactive UI Dashboard
    ├── package.json         # Node dependencies
    └── svelte.config.js     # Frontend config

```

---

## 💻 Installation & Setup

### 1. Backend Server Configuration

Navigate into your backend folder and initialize your environment:

```bash
cd backend

```

Install the required Python modules:

```bash
pip install -r requirements.txt

```

Before running, ensure you have generated a valid API key from [Google AI Studio](https://aistudio.google.com/) and mapped it directly into your environment variable array, or placed it safely into your `genai.Client()` constructor initialization within `app.py`.

Boot up your asynchronous Python local development gateway:

```bash
python -m uvicorn app:app --reload

```

The backend engine will initiate successfully at `http://127.0.0.1:8000`.

### 2. SvelteKit Frontend Configuration

Open a separate, secondary terminal channel, navigate to your frontend application workspace, and install the local packages:

```bash
cd frontend
npm install

```

Boot up the modern local Vite development pipeline:

```bash
npm run dev

```

Open your preferred web browser window and navigate to `http://localhost:5173` to launch the client dashboard interface.

---

## 📡 Structured API Integration Schema

### `POST /generate`

Submits a content generation pipeline request to the Gemini engine.

**Expected Request Payload Structure (JSON):**

```json
{
  "topic": "Why housing prices are soaring",
  "niche": "Business & Personal Finance",
  "duration": 10
}

```

**Validated API Return Payload Structure (JSON):**

```json
{
  "title": "The Housing Lie: Why You're Locked Out of the Market",
  "seo_keywords": "housing market crash, real estate, macroeconomics, inflation",
  "script": [
    {
      "timestamp": "00:00 - 01:30",
      "voiceover": "Look closely at this chart. The gap between your wages and the cost of four walls isn't a mistake...",
      "visual_prompt": "Cinematic high-contrast panning shot over an empty, rain-slicked modern suburban neighborhood, clean financial infographic tracking line charts overlapping the sky."
    }
  ]
}

```

## 📄 License

This architecture layout is fully  maintained under the No License framework guidelines.

```

```