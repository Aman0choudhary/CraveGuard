# CraveGuard — Final 30-Minute Sprint
> Last updated: 2026-04-07 | Time left: ~30 min

---

## ⏱️ Minute-by-Minute Plan

| Time | Task |
|---|---|
| 0–5 min | Add confetti |
| 5–12 min | Add Share button |
| 12–17 min | Add Streak counter |
| 17–19 min | Add Guilt-o-Meter bar |
| 19–22 min | Push to GitHub |
| 22–28 min | Deploy to Cloud Run |
| 28–30 min | Submit form + breathe |

---

## 1. 🎉 Confetti on Accept (5 min)

Add this CDN in your `<head>`:
```html
<script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.2/dist/confetti.browser.min.js"></script>
```

Find where you show the "Deal Sealed" screen and add:
```js
confetti({
  particleCount: 120,
  spread: 70,
  colors: ['#0B9E8E', '#F4845F', '#ffffff'],
  origin: { y: 0.6 }
});
```

---

## 2. 📤 Share Your Contract Button (7 min)

On the Deal Sealed screen, add a share button after "Start Over":
```html
<button onclick="shareContract()" aria-label="Share your contract">
  Share Deal 📤
</button>
```

Add this JS function:
```js
function shareContract() {
  const text = `I just negotiated a ${currentCraving} with CraveGuard.\n\nMy deal: ${acceptedCommitment}\n\n"${finePrint}"\n\n— CraveGuard: The Cheat Meal Negotiator`;
  
  if (navigator.share) {
    navigator.share({ title: 'My CraveGuard Contract', text });
  } else {
    navigator.clipboard.writeText(text);
    showToast('Contract copied to clipboard! 📋');
  }
}

function showToast(msg) {
  const t = document.createElement('div');
  t.textContent = msg;
  t.style.cssText = 'position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#0B9E8E;color:white;padding:10px 20px;border-radius:20px;font-size:14px;z-index:999;';
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 2500);
}
```

> Uses native share sheet on mobile (huge demo wow factor). Falls back to clipboard on desktop.

---

## 3. 🔥 Streak Counter (5 min)

Add this to your home screen header area:
```html
<div class="streak-badge" aria-label="Deals made today">
  🔥 <span id="streakCount">0</span> deals today
</div>
```

Style it (add to your `<style>`):
```css
.streak-badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  background: #FFF3EE;
  color: #F4845F;
  border: 1px solid #F4845F;
  border-radius: 20px;
  padding: 4px 14px;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 16px;
}
```

Add this JS (call on page load + after every accepted deal):
```js
function updateStreak() {
  const today = new Date().toDateString();
  const data = JSON.parse(sessionStorage.getItem('craveguard_streak') || '{"date":"","count":0}');
  if (data.date !== today) {
    sessionStorage.setItem('craveguard_streak', JSON.stringify({ date: today, count: 0 }));
  }
}

function incrementStreak() {
  const today = new Date().toDateString();
  const data = JSON.parse(sessionStorage.getItem('craveguard_streak') || '{"date":"","count":0}');
  const count = data.date === today ? data.count + 1 : 1;
  sessionStorage.setItem('craveguard_streak', JSON.stringify({ date: today, count }));
  document.getElementById('streakCount').textContent = count;
}

// Call updateStreak() on page load
// Call incrementStreak() when user clicks "I Accept"
```

---

## 4. 📊 Guilt-o-Meter Bar (4 min)

On the contract screen, add this right below the verdict line:
```html
<div class="guilt-meter" aria-label="Health debt level">
  <div style="display:flex;justify-content:space-between;font-size:12px;color:#888;margin-bottom:4px;">
    <span>Health Debt Level</span>
    <span id="guiltLabel">Moderate</span>
  </div>
  <div style="background:#E8F5F4;border-radius:99px;height:10px;overflow:hidden;">
    <div id="guiltBar" style="height:100%;border-radius:99px;background:linear-gradient(90deg,#0B9E8E,#F4845F);transition:width 0.8s ease;width:0%"></div>
  </div>
</div>
```

Drive it with calories from your existing JSON:
```js
function setGuiltMeter(calories) {
  // Scale: 0 kcal = 0%, 800+ kcal = 100%
  const pct = Math.min(Math.round((calories / 800) * 100), 100);
  document.getElementById('guiltBar').style.width = pct + '%';
  const labels = [[25,'Light Sin 😇'],[50,'Moderate Vice 😏'],[75,'Bold Move 😬'],[100,'No Regrets 😈']];
  const label = labels.find(([t]) => pct <= t)?.[1] || 'No Regrets 😈';
  document.getElementById('guiltLabel').textContent = label;
}
// Call setGuiltMeter(contract.calories) when showing contract screen
```

---

## 5. 🚀 GitHub Push (3 min)

```bash
git init
git add .
git commit -m "CraveGuard: AI cheat meal negotiator - AMD Slingshot Pune"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/craveguard.git
git push -u origin main
```

Make sure repo is set to **Public** before submitting.

---

## 6. ☁️ Cloud Run Deploy (6 min)

```bash
# Authenticate
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# Build & deploy in one command
gcloud run deploy craveguard \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 8080
```

Copy the URL it outputs → paste into submission form.

---

## 📋 Submission Description (copy-paste this)

> CraveGuard is an AI-powered cheat meal negotiator built for the Food & Health challenge. Instead of restricting food choices, it generates a personalized accountability contract — two commitments (exercise or food swap) the user must agree to before eating junk food. Features include: food photo recognition via Gemini Vision, calorie estimation with macro breakdown, a Guilt-o-Meter health debt visualizer, deal streak tracking, native share sheet integration, renegotiate with escalating difficulty, and a fully functional mock fallback. Built as a single index.html with Gemini 2.0 Flash API, deployed on Google Cloud Run. Accessibility-compliant with ARIA labels and keyboard navigation.

---

## ✅ Final Checklist Before Submit

- [ ] Confetti fires on Accept
- [ ] Share button copies/shares contract text
- [ ] Streak counter increments on each deal
- [ ] Guilt-o-Meter animates when contract loads
- [ ] Repo is PUBLIC on GitHub
- [ ] Cloud Run URL is live and loads the app
- [ ] Submission form filled: Challenge, GitHub URL, Cloud Run URL, Description

---

*Ship it. You've got this. 🚀*
