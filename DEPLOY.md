# Deploy: GitHub Pages (frontend) + Render (backend)

Repo: [FirstTenserFlowProject](https://github.com/siddhantgosavi7/FirstTenserFlowProject)

| Part | Host | Folder |
|------|------|--------|
| Frontend | GitHub Pages | `frontend/` |
| Backend API | [Render](https://render.com) | `backend/` |

Live URLs after setup:

- Frontend: `https://siddhantgosavi7.github.io/FirstTenserFlowProject/`
- Backend: `https://<your-service-name>.onrender.com`

---

## 1. Push code to GitHub

From `D:\GUI_WDD`:

```powershell
git init
git add frontend backend .github .gitignore DEPLOY.md
git commit -m "Add frontend (GitHub Pages) and backend (Render)"
git branch -M main
git remote add origin https://github.com/siddhantgosavi7/FirstTenserFlowProject.git
git push -u origin main
```

`backend/wheat_model.h5` (~31 MB) must be included in the commit.

---

## 2. Enable GitHub Pages

1. Open the repo on GitHub → **Settings** → **Pages**
2. Under **Build and deployment**, set **Source** to **GitHub Actions**
3. After the `Deploy frontend to GitHub Pages` workflow runs, the site is live under `/FirstTenserFlowProject/`

---

## 3. Deploy backend on Render

1. Sign in at [render.com](https://render.com) → **New** → **Web Service**
2. Connect `siddhantgosavi7/FirstTenserFlowProject`
3. Settings:
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --workers 1 --threads 2 --timeout 180 --bind 0.0.0.0:$PORT`
4. **Environment variables**:
   - `FRONTEND_URL` = `https://siddhantgosavi7.github.io`
   - `PYTHON_VERSION` = `3.12.3`
5. **Instance type**: use at least **Starter** (512 MB free tier is often too small for TensorFlow)

Or use **New → Blueprint** and point to `backend/render.yaml`.

6. Wait for deploy; copy your service URL (e.g. `https://wheat-disease-api.onrender.com`)

Test: open `https://YOUR-SERVICE.onrender.com/health` → should return `{"status":"ok"}`.

---

## 4. Connect frontend to backend

Edit `frontend/js/config.js`:

```javascript
window.API_URL = "https://YOUR-SERVICE.onrender.com";
```

Commit and push:

```powershell
git add frontend/js/config.js
git commit -m "Point frontend to Render API"
git push
```

GitHub Pages will redeploy automatically.

---

## Notes

- **Cold starts**: Free Render services sleep; the first request after idle can take 30–60+ seconds.
- **CORS**: The API allows your GitHub Pages origin via `FRONTEND_URL`.
- **Local desktop app**: `gui.py` and root `app.py` still work locally; deployment uses `frontend/` + `backend/` only.
