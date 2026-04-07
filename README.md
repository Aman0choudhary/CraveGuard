# 🛡️ CraveGuard — The Cheat Meal Negotiator

> CraveGuard doesn't forbid junk food — it negotiates with you.

## What is CraveGuard?

An AI-powered health accountability app that replaces guilt with contracts. When you're about to eat something unhealthy, CraveGuard generates a personalized "cheat meal contract" with two accountability commitments you must agree to before eating.

**No diets. No guilt. Just deals.**

## Features

- 🍕 **Food Craving Selection** — Choose from 8 common cravings or type a custom one
- 📸 **Photo Recognition** — Snap or upload a photo of any food — Gemini Vision identifies it, estimates calories, and generates a contract
- 🔥 **Calorie Estimation** — Shows estimated calories and macro breakdown (fat, carbs, protein) for every craving
- ⚖️ **AI-Generated Contracts** — Each contract includes an exercise option and a food swap option
- 🔄 **Renegotiate** — Don't like the deal? Renegotiate — but the terms get 30% harder
- 🤝 **Deal Sealed** — Accept your commitment and eat guilt-free
- 🔐 **Privacy-First** — API key stored only in browser session (`sessionStorage`), never persisted or hardcoded
- ♿ **Accessible** — Full keyboard navigation, ARIA labels on all interactive elements, semantic HTML
- 🚀 **Debounced** — Buttons prevent duplicate API calls on rapid clicks

## Tech Stack

- **Frontend:** Vanilla HTML/CSS/JS (single `index.html`)
- **AI:** Google Gemini API (`gemini-2.0-flash`) with vision support
- **Deployment:** Google Cloud Run (Docker container)
- **Typography:** Inter + JetBrains Mono (Google Fonts)

## Run Locally

```bash
# Option 1: Python
python -m http.server 8080

# Option 2: Docker
docker build -t craveguard .
docker run -p 8080:8080 craveguard
```

Then open http://localhost:8080

## Deploy to Cloud Run

```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/craveguard
gcloud run deploy craveguard \
  --image gcr.io/YOUR_PROJECT_ID/craveguard \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 8080
```

## API Key Setup

1. Get an API key from [Google AI Studio](https://aistudio.google.com/apikey)
2. On first load, the app prompts you to enter your key
3. Key is stored in `sessionStorage` only — cleared when the tab closes
4. Without a key, the app uses witty pre-written contracts (demo mode)
5. You can update your key anytime by clicking the badge in the top-right corner

## Security

- API key is **never hardcoded** in source code
- Key is stored in `sessionStorage` (per-tab, cleared on close)
- Key is only sent to Google's Gemini API endpoint
- No server-side storage or logging of keys

## The Philosophy

> Every health app lies to you. They pretend that knowing pizza has 800 calories will stop you from eating it. It won't. CraveGuard doesn't fight your cravings — it negotiates with them.

---

Built with 🧠 and questionable impulse control.
