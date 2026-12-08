# 🧠 Mental Health Score Predictor

A full-stack machine learning application that predicts a student's mental health score (0–10) from their daily digital habits, lifestyle, and stress level. Built with **FastAPI** (backend + ML inference) and a **vanilla JS** frontend, deployed on **Render** and **Netlify**.

**Live demo:** [mental-health-score.netlify.app](https://mental-health-score.netlify.app/)

> ⚠️ This tool is for informational purposes only. It is not a clinical assessment or diagnosis.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Model](#-model)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Run Locally (Python)](#run-locally-python)
  - [Run Locally (Docker — optional)](#run-locally-docker--optional)
- [API Reference](#-api-reference)
- [Deployment](#-deployment)
- [Environment Notes](#-environment-notes)
- [License](#-license)

---

## 🔍 Overview

The app takes a short survey of a student's habits — screen time, sleep, study hours, physical activity, social media usage, and self-reported stress level — and returns a predicted mental health score using a trained regression model.

**Pipeline:**
1. User fills out the form on the frontend.
2. Frontend sends a `POST` request to the FastAPI `/predict` endpoint.
3. Backend preprocesses the input (scaling, encoding) through a scikit-learn `Pipeline` and returns a prediction.
4. Frontend displays the score.

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Backend API | FastAPI, Uvicorn |
| ML / Data | scikit-learn, pandas, numpy, joblib |
| Frontend | HTML, CSS, vanilla JavaScript |
| Backend Hosting | Render (native Python runtime) |
| Frontend Hosting | Netlify |
| Model | Random Forest Regressor (tuned via `RandomizedSearchCV`) |

---

## 📁 Project Structure

```
Mental Health Score Predictor/
├── Backend/
│   ├── app/
│   │   ├── main.py                  # FastAPI app entrypoint
│   │   ├── config/
│   │   │   └── settings.py          # Model path, country grouping config
│   │   ├── core/
│   │   │   └── predictor.py         # Loads model, runs predictions
│   │   ├── ml_models/
│   │   │   └── Mental_Health_Model.pkl
│   │   ├── routes/
│   │   │   └── prediction_routes.py # /predict, / endpoints
│   │   ├── schemas/
│   │   │   └── request_models.py    # Pydantic request/response models
│   │   └── services/
│   │       └── mental_health_service.py  # Business logic, feature building
│   ├── notebooks/
│   │   ├── training.ipynb           # EDA + model training notebook
│   │   └── data.csv                 # Training dataset
│   ├── .python-version
│   ├── requirements.txt
│   └── server.py                    # Local dev entrypoint
├── Frontend/
│   ├── index.html
│   ├── css/style.css
│   └── js/
│       ├── api.js                   # API base URL + fetch logic
│       └── script.js                # Form handling, UI logic
└── README.md
```

---

## 🤖 Model

- **Algorithm:** Random Forest Regressor, hyperparameter-tuned with `RandomizedSearchCV` (5-fold CV).
- **Preprocessing:** `ColumnTransformer` combining:
  - Log-transform + scaling for skewed numeric features (`Study_Hours`)
  - Standard scaling for other numeric features
  - Ordinal encoding for `Stress_Level` (`Low` → `Very High`)
  - One-hot encoding for categorical features (platform, purpose, gender, academic level, grouped country)
- **Performance (test set):** R² ≈ 0.87
- **Training data:** `Backend/notebooks/data.csv` — see `Backend/notebooks/training.ipynb` for full EDA and training steps.

To retrain the model, run the notebook end-to-end and it will regenerate `Backend/app/ml_models/Mental_Health_Model.pkl`.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.13 (see `Backend/.python-version`)
- A modern browser

### Run Locally (Python)

```bash
cd Backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Backend will be live at `http://127.0.0.1:8000`.

Then open `Frontend/index.html` in a browser (or serve it with a Live Server extension).

### Run Locally (Docker — optional)

A `Dockerfile` is included if you'd rather run the backend in a container instead of a local Python environment:

```bash
docker build -t mental-health-backend ./Backend
docker run -p 8000:8000 mental-health-backend
```

> Note: the live deployment on Render uses Render's native Python runtime, not this Docker image — Docker here is purely optional for local development.

---

## 📡 API Reference

**Base URL (local):** `http://127.0.0.1:8000`

### `GET /`
Health check.

**Response**
```json
{ "message": "Mental Health Score Predictor API is running" }
```

### `POST /predict`
Returns a predicted mental health score for a given student profile.

**Request body**
```json
{
  "age": 21,
  "gender": "Male",
  "country": "India",
  "academic_level": "Undergraduate",
  "most_used_platform": "Instagram",
  "purpose_of_use": "Entertainment",
  "avg_daily_usage_hours": 5,
  "daily_unlocks": 60,
  "study_hours": 3,
  "physical_activity_hours": 1,
  "sleep_hours_per_night": 6,
  "stress_level": "High"
}
```

| Field | Type | Constraints |
|---|---|---|
| `age` | int | 10–100 |
| `gender` | string | `Male`, `Female` |
| `country` | string | any (auto-grouped into top-10 or `Other`) |
| `academic_level` | string | `High School`, `Undergraduate`, `Graduate` |
| `most_used_platform` | string | one of the supported platforms (see schema) |
| `purpose_of_use` | string | `Networking`, `Education`, `Entertainment`, `News` |
| `avg_daily_usage_hours` | float | 0–24 |
| `daily_unlocks` | int | ≥ 0 |
| `study_hours` | float | 0–24 |
| `physical_activity_hours` | float | 0–24 |
| `sleep_hours_per_night` | float | 0–24 |
| `stress_level` | string | `Low`, `Medium`, `High`, `Very High` |

**Response**
```json
{ "predicted_mental_health_score": 5.84 }
```

Interactive Swagger docs are available at `/docs` once the server is running.

---

## ☁️ Deployment

### Backend — Render (Python runtime)

1. Push the repo to GitHub.
2. Render → **New Web Service** → connect the repo.
3. Set **Root Directory** to `Backend`, **Runtime** to `Python 3`.
4. **Build Command:** `pip install -r requirements.txt`
5. **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Deploy.

### Frontend — Netlify

1. Netlify → **Add new site** → import the same repo.
2. **Base directory:** `Frontend`
3. **Build command:** *(leave empty — static site)*
4. **Publish directory:** `Frontend/` (auto-filled)
5. Update `Frontend/js/api.js` with the live Render backend URL before deploying:
   ```js
   const API_BASE = "https://<your-backend>.onrender.com";
   ```

> Free-tier Render services sleep after ~15 minutes of inactivity — the first request after idling may take 30–50s to wake up.

---

## 📝 Environment Notes

- `Backend/requirements.txt` pins exact dependency versions (FastAPI, scikit-learn, pandas, numpy, etc.) to keep the deployed environment reproducible and prevent breakage from upstream releases.
- `Backend/.python-version` pins the Python version used by Render's native Python runtime.
- CORS is currently open (`allow_origins=["*"]`) in `Backend/app/main.py` for ease of development — tighten this to your frontend's exact origin before production hardening.

---

## 📄 License

This project is for educational purposes. Add a license of your choice (MIT recommended) if you plan to open-source it.
