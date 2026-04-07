# CraveGuard — The Cheat Meal Negotiator
### AMD Slingshot Campus Days Pune | Build Plan

---

## ⏱️ Time Budget (1h 44m left)

| Phase | Task | Time |
|---|---|---|
| 1 | Build `index.html` (UI + API logic) | 45 min |
| 2 | Push to GitHub (public repo) | 5 min |
| 3 | Deploy to Google Cloud Run | 20 min |
| 4 | Submit + write description | 5 min |
| 5 | Rehearse pitch | 15 min |
| **Buffer** | Debugging / unexpected issues | 14 min |

---

## 🧠 The Idea (One-liner for submission form)

> CraveGuard is an AI-powered cheat meal negotiator that doesn't forbid junk food — it makes you sign a contract to earn it. Built for humans, not robots.

---

## 🏗️ Architecture

**Single `index.html`** — no backend, no framework, no infra drama.

```
index.html
  └── Vanilla JS
  └── Anthropic API (claude-sonnet-4-20250514) called client-side
  └── Containerized with a tiny Dockerfile → Google Cloud Run
```

### Why Cloud Run?
- Submission form asks for a **Cloud Run URL** specifically (Google Services scoring criterion)
- Scores points on the "Google Services" rubric
- Dead simple: one Docker container serving a static HTML file via `python -m http.server`

---

## 🎨 UI Design Direction

**Aesthetic:** Dark, slightly sinful, confessional booth energy. Deep charcoal background, warm amber/orange accents, a monospace font for the "contract" output. Think: a speakeasy crossed with a legal document.

### Screens / Flow

```
[Landing]
  Big headline: "What are you about to eat?"
  
  Food buttons (grid):
  🍕 Pizza  🍔 Burger  🍩 Donut  🥤 Soda
  🍟 Fries  🍫 Chocolate  🍺 Beer  ✏️ Custom
  
  → Click any → Loading state ("Consulting the Oracle...")

[Contract Screen]
  Header: "THE CRAVEGUARD CONTRACT"
  Subtext: "You want [FOOD]. Here's what it costs."
  
  Option A (Exercise):  e.g. "20-min run tomorrow morning"
  Option B (Food swap): e.g. "Salad for dinner tonight"
  
  Buttons:
  ✅ "I Accept" (one option)
  🔄 "Renegotiate" (regenerates — harder deal this time)
  
  → Accept → Confetti + "Deal sealed. Don't make us come find you."

[Accepted Screen]
  Shows the sealed deal
  Small text: "Your sins are logged."
```

---

## 🤖 LLM Prompt

```javascript
const prompt = `
You are CraveGuard — a non-judgmental but firm health accountability AI.
The user is about to eat: ${food}.

Generate a "cheat meal contract" in JSON with this exact structure:
{
  "craving": "the food item",
  "verdict": "one dry, witty one-liner acknowledging their choice (max 12 words)",
  "option_a": {
    "type": "exercise",
    "commitment": "specific physical activity with duration",
    "when": "exact time (e.g. tomorrow morning, tonight)"
  },
  "option_b": {
    "type": "food_swap",
    "commitment": "specific healthy meal they must eat",
    "when": "exact time"
  },
  "fine_print": "one funny, slightly ominous line about accountability (max 15 words)"
}

Tone: Like a disappointed but loving Italian grandmother who is also a lawyer.
Be specific. Be firm. Never say "no". Never moralize. Return ONLY valid JSON.
`;
```

### Renegotiate Logic
On renegotiate, add to prompt: `"Make the commitments 30% harder than a typical deal. The user is pushing their luck."` — simple, effective escalation.

---

## 📁 File Structure

```
craveguard/
├── index.html        # entire app lives here
├── Dockerfile        # serves index.html via python http.server
└── README.md         # for GitHub + submission description
```

### Dockerfile (copy this exactly)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY index.html .
EXPOSE 8080
CMD ["python", "-m", "http.server", "8080"]
```

---

## 🚀 Deployment Steps (Cloud Run)

```bash
# 1. Make sure gcloud CLI is logged in
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# 2. Build and push container
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/craveguard

# 3. Deploy to Cloud Run
gcloud run deploy craveguard \
  --image gcr.io/YOUR_PROJECT_ID/craveguard \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 8080

# 4. Copy the URL it gives you → paste into submission form
```

---

## 📋 Submission Form Fill-in

**Challenge:** Food & Health App

**GitHub URL:** `https://github.com/YOUR_USERNAME/craveguard`

**Deployed Link (Cloud Run URL):** `https://craveguard-xxxx-uc.a.run.app`

**Description of updates made in deployed version:**
> CraveGuard is an AI-powered cheat meal negotiator built with vanilla JS and the Claude API. Instead of restricting food choices, it generates a personalized "contract" — two accountability commitments the user must agree to before eating junk food. Features include food category selection, AI-generated contracts with exercise or healthy meal alternatives, a renegotiate button for harder deals, and a deal-sealed confirmation. Deployed on Google Cloud Run. Scored on accessibility (ARIA labels, keyboard nav), code quality, and Google Cloud integration.

---

## 🎤 Pitch Script (2 minutes)

**Hook (15 sec):**
> "Every health app in this room is lying to you. They pretend that if you just *know* that pizza has 800 calories, you won't eat it. You will. We all will."

**Problem (20 sec):**
> "Diets fail not because of ignorance — they fail because of willpower. The moment you slip, you feel guilty, you spiral, and the diet is over. It's binary: success or failure."

**Solution (30 sec):**
> "CraveGuard doesn't fight your cravings. It negotiates with them. You tell it what you're about to eat. It looks you in the eye and says: *okay — but here's what it's going to cost you.* A 20-minute run. A salad for dinner. You agree, you eat, no guilt. The diet survives."

**Demo (30 sec):**
> [Click Pizza → show contract → click Renegotiate → show harder deal → click Accept → confetti]
> "That's it. Thirty seconds to save a diet."

**Closer (15 sec):**
> "Other apps treat you like a robot. CraveGuard treats you like a human with questionable impulse control. It's not your health buddy. It's the accountant for your cravings."

**Mic drop:**
> "And if the judges want to know if this actually works — we negotiated our way through three samosas this morning to be here."

---

## ✅ Scoring Checklist (AI Code Analysis)

| Criterion | What to do |
|---|---|
| **Code Quality** | Clean, commented JS. No spaghetti. |
| **Security** | Don't hardcode API key — use a prompt input or env note in README |
| **Efficiency** | Single API call per generation. Debounce buttons. |
| **Testing** | Add 2-3 comments like `// TEST: verify JSON parse doesn't break on malformed response` |
| **Accessibility** | Add `aria-label` to all buttons. Ensure color contrast. Keyboard navigable. |
| **Google Services** | Cloud Run deployment = ✅ Google Services box ticked |

---

*Good luck. You've got this.*
