# CraveGuard — Build Context & Progress Log

> Last updated: 2026-04-07 15:43 IST

---

## 🎯 What is CraveGuard?

An AI-powered cheat meal negotiator. Instead of forbidding junk food, it generates a personalized "contract" — two accountability commitments (exercise or food swap) the user must agree to before eating. Replaces guilt with accountability.

**Hackathon:** AMD Slingshot Campus Days Pune  
**Challenge:** Food & Health App  
**Scoring:** Code Quality, Security, Efficiency, Testing, Accessibility, Google Services

---

## 📁 Project Structure

```
CraveGuard/
├── index.html    → Entire app (HTML + CSS + JS, single file)
├── Dockerfile    → Cloud Run deployment (python:3.11-slim, port 8080)
├── README.md     → Project docs, setup, deployment guide
├── plan.md       → Original hackathon build plan
└── context.md    → This file (build context & progress)
```

---

## 🏗️ What Was Built

### UI (4 Screens)

1. **Home / Craving Input**
   - CraveGuard logo + branding
   - "What are you craving?" heading
   - 2-column grid of 9 food buttons: 🍕 Pizza, 🍔 Burger, 🍩 Donut, 🥤 Soda, 🍟 Fries, 🍫 Chocolate, 🍺 Beer, ✏️ Custom, 📸 Snap It
   - Custom text input (toggles on click)
   - Photo upload via "Snap It" (opens camera on mobile, file picker on desktop)
   - Footer: "CraveGuard doesn't say no. It says: at what cost?"

2. **Loading / Thinking State**
   - Centered spinner animation
   - Rotating witty text (different phrases for photo vs text mode)
   - Photo mode: "Scanning your food photo...", "Identifying every calorie..."
   - Text mode: "Consulting the contract...", "Calculating your sins..."

3. **The Contract Screen**
   - "THE CRAVEGUARD CONTRACT" header in JetBrains Mono
   - Witty verdict one-liner
   - 🔥 Calorie badge — shows estimated kcal + macro breakdown (fat, carbs, protein)
   - Two option cards side by side:
     - Option A (🏃 Exercise): activity + when
     - Option B (🥗 Food Swap): healthy meal + when
   - Teal border highlights on selection
   - "I Accept — Let's Eat 🍽️" button (disabled until option selected)
   - "Renegotiate 🔄" ghost button
   - Fine print at bottom (witty ominous text)

4. **Deal Sealed**
   - SVG checkmark animation (circle draws, then check draws)
   - "Deal Sealed." large text
   - Shows accepted commitment in a teal card
   - "Your sins are logged. Don't make us come find you. 👀"
   - "Start Over" button

### Design System

- **Palette:** Light/teal Apple Health aesthetic
  - Background: `#F0F9F8` (soft mint)
  - Primary: `#0B9E8E` (teal)
  - Secondary: `#F4845F` (warm orange for CTAs)
  - Cards: `#FFFFFF` with subtle shadows
- **Typography:** Inter (body) + JetBrains Mono (contract header)
- **Radius:** 20px cards, 14px buttons
- **Animations:** fadeIn, spin, checkDraw, pulse, float
- **Responsive:** Mobile-first, stacks to single column below 480px

---

## 🤖 AI Integration

### API: Google Gemini (`gemini-2.0-flash`)

- **Originally planned:** Anthropic Claude (claude-sonnet-4-20250514)
- **Switched to Gemini** because user had a Gemini API key, not Claude
- API key is **NOT hardcoded** — prompted via modal on first load, stored in `sessionStorage`

### Text-based Contracts
- User selects a food → prompt sent to Gemini → returns JSON contract
- System prompt: "Italian grandmother who is also a lawyer"
- Response format: `{ craving, verdict, calories, calorie_breakdown, option_a, option_b, fine_print }`
- Uses `responseMimeType: 'application/json'` for reliable JSON output

### Photo-based Contracts (Gemini Vision)
- User uploads a food photo via "📸 Snap It"
- Image converted to base64, sent as `inline_data` to Gemini
- Gemini identifies the food, estimates calories, generates contract
- Loading text changes to photo-specific phrases

### Renegotiate Logic
- Appends to prompt: "Make commitments 30% harder. User is pushing their luck."
- Tracks renegotiation count for escalation

### Fallback (Mock Data)
- If no API key or API fails → uses pre-written witty contracts for each food
- Mock data includes calories and macro breakdowns
- Harder mock data for renegotiate fallback

---

## ✅ Scoring Checklist Compliance

| Criterion | Implementation |
|---|---|
| **Code Quality** | Clean section-commented JS, descriptive variable names, modular functions |
| **Security** | API key via `sessionStorage` (never hardcoded, cleared on tab close) |
| **Efficiency** | Single API call per generation, `isGenerating` debounce flag prevents duplicate calls |
| **Testing** | 3 `// TEST:` comments: JSON parse safety, rapid click debounce, fallback on API failure |
| **Accessibility** | `aria-label` on all buttons/inputs, `role` attributes, keyboard navigation (Enter/Space), semantic HTML |
| **Google Services** | Dockerfile ready for Cloud Run deployment |

---

## 🔧 Key Technical Decisions

1. **Single `index.html`** — No build tools, no framework. Entire app in one file for simplicity and fast deployment.

2. **sessionStorage for API key** — Not localStorage (persists), not cookies (sent with requests). sessionStorage is per-tab and auto-clears.

3. **Gemini `responseMimeType: 'application/json'`** — Forces structured JSON output, avoiding markdown/text parsing issues.

4. **Mock fallback contracts** — App is fully functional demo even without an API key. Each of the 8 foods has a pre-written witty contract with realistic calories.

5. **Debounce via `isGenerating` flag** — Prevents multiple simultaneous API calls if user spam-clicks food buttons or renegotiate.

6. **Photo upload with `capture="environment"`** — On mobile, opens rear camera directly. On desktop, opens file picker.

---

## ⏳ Remaining Tasks

- [ ] Push to GitHub (public repo)
- [ ] Deploy to Google Cloud Run
- [ ] Submit via hackathon form
- [ ] Rehearse 2-minute pitch

---

## 📊 API Details

```
Endpoint: https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent
Method: POST
Auth: API key as query parameter (?key=...)
Headers: Content-Type: application/json
Body: { system_instruction, contents (text + optional image), generationConfig }
```

---

## 🔑 User's API Key Setup

The user got their Gemini API key from Google AI Studio (aistudio.google.com/apikey). No Google Cloud project was needed just for the API key — that's only needed for Cloud Run deployment.

---

*This context file exists so anyone (or any AI) continuing this project knows exactly what was built, why, and what's left.*
