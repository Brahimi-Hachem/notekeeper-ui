# NoteKeeper UI

> A standalone Streamlit frontend for the NoteKeeper API.

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.61%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Docker](https://img.shields.io/badge/Docker-supported-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![Backend](https://img.shields.io/badge/Backend-FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

NoteKeeper UI is the web interface for the NoteKeeper application. It is built with Streamlit and communicates with the NoteKeeper FastAPI backend over HTTP/HTTPS.

The frontend and backend are intentionally maintained as separate repositories and can be developed and deployed independently.

---

## 🌐 Live Application

### Try NoteKeeper

**https://notekeeper-ui-13kz.onrender.com/**

The live application connects to the deployed NoteKeeper API.

### Backend API

**https://notekeeper-api-mnmv.onrender.com**

### Interactive API documentation

**https://notekeeper-api-mnmv.onrender.com/docs**

---

## 🔗 Repositories

| Component | Repository |
| --- | --- |
| Frontend | https://github.com/Brahimi-Hachem/notekeeper-ui |
| Backend | https://github.com/Brahimi-Hachem/notekeeper-api |

---

# ✨ Features

The current UI provides:

- User registration
- User login
- JWT authentication
- Authenticated dashboard
- User-scoped note listing
- Note creation
- Note editing
- Note deletion
- Note search/filtering
- Tag-oriented navigation UI
- Logout
- Responsive Streamlit layout
- Backend URL configuration through `API_URL`
- Local development
- Docker deployment
- Render deployment

The UI does not connect directly to PostgreSQL. All persistent data access goes through the FastAPI backend.

---

# 🏗️ Architecture

```text
┌──────────────────────────────┐
│       NoteKeeper UI          │
│        Streamlit             │
│                              │
│  Register / Login / Notes    │
└──────────────┬───────────────┘
               │
               │ HTTP / HTTPS
               │ JSON + Bearer JWT
               ▼
┌──────────────────────────────┐
│       NoteKeeper API         │
│          FastAPI             │
│                              │
│  Auth + Notes + PostgreSQL   │
└──────────────┬───────────────┘
               │
               ▼
        ┌──────────────┐
        │ PostgreSQL   │
        └──────────────┘
```

The frontend stores the access token in Streamlit session state and sends it as:

```http
Authorization: Bearer <access_token>
```

for protected API requests.

---

# 🧰 Tech Stack

| Layer | Technology |
| --- | --- |
| Language | Python 3.12 |
| UI framework | Streamlit |
| Backend | FastAPI |
| Authentication | JWT bearer token |
| HTTP client | Python standard library (`urllib`) |
| Packaging | Python `pyproject.toml` |
| Containerization | Docker |
| Deployment | Render |
| Styling | Streamlit + custom CSS |
| Code quality | Ruff |

The project currently requires Python `>=3.12,<3.13` and Streamlit `>=1.61.1`.

---

# 🚀 Quick Start

There are three practical ways to use the UI:

### Option 1 — Use the deployed application

No installation required.

Open:

```text
https://notekeeper-ui-13kz.onrender.com/
```

### Option 2 — Run the UI locally against the deployed API

This is the easiest local frontend setup.

### Option 3 — Run the complete application locally

Run the FastAPI backend and PostgreSQL locally, then point the Streamlit UI to:

```text
http://127.0.0.1:8000
```

---

# 🌍 Option 1 — Use the Live Application

Open:

```text
https://notekeeper-ui-13kz.onrender.com/
```

Then:

1. Select **Register**.
2. Create an account.
3. Return to **Login**.
4. Sign in.
5. Use the authenticated dashboard.
6. Create and manage notes.
7. Log out when finished.

The UI communicates with the deployed backend:

```text
https://notekeeper-api-mnmv.onrender.com
```

No local Python installation or database is required.

> Render free services may take some time to wake up after inactivity. If the application is waking from sleep, give the first request a little time before retrying.

---

# 💻 Option 2 — Run the UI Locally with the Deployed API

This is useful if you want to work on the frontend without running PostgreSQL or FastAPI locally.

## Prerequisites

Install:

- Git
- Python 3.12

Clone:

```bash
git clone https://github.com/Brahimi-Hachem/notekeeper-ui.git
cd notekeeper-ui
```

Create the environment:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Activate on macOS/Linux:

```bash
source .venv/bin/activate
```

Install the project:

```bash
python -m pip install --upgrade pip
python -m pip install .
```

Set the API URL.

### Windows PowerShell

```powershell
$env:API_URL="https://notekeeper-api-mnmv.onrender.com"
streamlit run streamlit_app.py
```

### macOS/Linux

```bash
API_URL=https://notekeeper-api-mnmv.onrender.com streamlit run streamlit_app.py
```

Open the URL shown by Streamlit, normally:

```text
http://localhost:8501
```

---

# 🧪 Option 3 — Run the Complete Stack Locally

For full local development, run:

```text
PostgreSQL
    ↓
FastAPI
    ↓
Streamlit
```

## Step 1 — Start the backend

Clone the API repository separately:

```bash
git clone https://github.com/Brahimi-Hachem/notekeeper-api.git
cd notekeeper-api
```

Follow the backend README to start PostgreSQL and FastAPI.

With Docker Compose:

```bash
docker compose up --build
```

The API should be available at:

```text
http://127.0.0.1:8000
```

Verify:

```text
http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "ok"
}
```

---

## Step 2 — Start the UI

Open another terminal:

```bash
git clone https://github.com/Brahimi-Hachem/notekeeper-ui.git
cd notekeeper-ui
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install:

```bash
python -m pip install --upgrade pip
python -m pip install .
```

Point the UI at the local API.

Windows PowerShell:

```powershell
$env:API_URL="http://127.0.0.1:8000"
streamlit run streamlit_app.py
```

macOS/Linux:

```bash
API_URL=http://127.0.0.1:8000 streamlit run streamlit_app.py
```

Open:

```text
http://localhost:8501
```

---

# ⚙️ Configuration

The frontend uses one main environment variable:

```env
API_URL=http://127.0.0.1:8000
```

The provided `.env.example` uses the local API URL.

For the deployed backend:

```env
API_URL=https://notekeeper-api-mnmv.onrender.com
```

The Streamlit application reads this value at startup.

---

# ☁️ Render Deployment

The UI is deployed as a Docker-based Render web service.

Live URL:

```text
https://notekeeper-ui-13kz.onrender.com/
```

The repository includes:

```text
Dockerfile
render.yaml
```

The Docker image runs Streamlit using the runtime `$PORT` supplied by Render.

The important production configuration is:

```text
API_URL=https://notekeeper-api-mnmv.onrender.com
```

## Deploy your own instance

1. Fork the repository.
2. Create a new Render Web Service.
3. Connect your GitHub repository.
4. Select Docker as the environment.
5. Deploy from the `main` branch.
6. Set:

```text
API_URL=https://notekeeper-api-mnmv.onrender.com
```

7. Deploy.

If you are deploying your own backend as well, set `API_URL` to your backend's public HTTPS URL instead.

---

# 🔐 Authentication Flow

The UI does not authenticate directly against PostgreSQL.

The flow is:

```text
User enters email/password
          │
          ▼
Streamlit
          │
          │ POST /auth/login
          ▼
FastAPI
          │
          │ validates credentials
          ▼
JWT access token
          │
          ▼
Streamlit session state
          │
          │ Authorization: Bearer <token>
          ▼
Protected API endpoints
```

The access token is stored in Streamlit's session state for the current session.

Logging out clears the token from the session state.

---

# 📝 Notes Workflow

After authentication, the UI communicates with the following backend endpoints:

```text
GET    /notes/
POST   /notes/
GET    /notes/{id}
PUT    /notes/{id}
DELETE /notes/{id}
```

### Create

The UI sends:

```json
{
  "title": "My note",
  "content": "Something worth remembering."
}
```

### Search

The Notes page performs client-side filtering against the notes returned by the API.

It searches both:

- title
- content

---

# 🏷️ Tags

The UI includes a Tags view and can derive tag information from note data when available.

The current backend note response schema exposes:

```text
id
title
content
created_at
updated_at
```

It does not currently expose a `tags` field in the documented `NoteResponse` schema.

Therefore, the Tags view should be considered an evolving part of the application rather than a fully independent tag-management API.

If tags become a first-class backend feature, the UI can be updated to use dedicated tag endpoints.

---

# 📁 Project Structure

```text
notekeeper-ui/
├── .agents/
│   └── skills/
├── .streamlit/
├── design/
├── src/
│   └── ui_components/
├── .env.example
├── .gitignore
├── Dockerfile
├── pyproject.toml
├── render.yaml
├── streamlit_app.py
└── README.md
```

---

# 🎨 UI Structure

The application currently exposes these views:

```text
Unauthenticated
├── Login
└── Register

Authenticated
├── Dashboard
├── Notes
└── Tags
```

The sidebar changes automatically based on whether an access token exists in the current Streamlit session.

---

# 🧪 Local Development

Run the application:

```bash
streamlit run streamlit_app.py
```

Streamlit normally starts at:

```text
http://localhost:8501
```

For frontend-only development against the deployed API:

```powershell
$env:API_URL="https://notekeeper-api-mnmv.onrender.com"
streamlit run streamlit_app.py
```

---

# 🧹 Code Quality

The project uses Ruff.

If development dependencies are installed, run:

```bash
ruff check .
```

Format the project:

```bash
ruff format .
```

Check formatting without changing files:

```bash
ruff format --check .
```

---

# 🐳 Docker

Build the image:

```bash
docker build -t notekeeper-ui .
```

Run locally against a local API:

```bash
docker run --rm \
  -e API_URL=http://host.docker.internal:8000 \
  -p 8501:8501 \
  notekeeper-ui
```

On Windows/macOS with Docker Desktop, `host.docker.internal` allows the container to reach services running on the host.

Open:

```text
http://localhost:8501
```

To use the deployed backend instead:

```bash
docker run --rm \
  -e API_URL=https://notekeeper-api-mnmv.onrender.com \
  -p 8501:8501 \
  notekeeper-ui
```

---

# 🔧 Troubleshooting

## The UI cannot connect to the API

Check the API URL:

```text
API_URL
```

Local backend:

```text
http://127.0.0.1:8000
```

Deployed backend:

```text
https://notekeeper-api-mnmv.onrender.com
```

Also test:

```text
https://notekeeper-api-mnmv.onrender.com/health
```

Expected:

```json
{
  "status": "ok"
}
```

---

## Login returns `401`

The API rejected the credentials.

Check:

- Email is correct
- Password is correct
- The account exists on the API database

---

## Login returns `422`

The backend requires both email/username and password.

Check the backend API documentation:

```text
https://notekeeper-api-mnmv.onrender.com/docs
```

The Streamlit client sends JSON:

```json
{
  "email": "user@example.com",
  "password": "your-password"
}
```

---

## The UI loads but notes are empty

Make sure you are authenticated.

Protected note requests require:

```http
Authorization: Bearer <access_token>
```

Also verify that the account actually has notes.

---

## Render shows a 502

Check the Render logs.

The Streamlit process must listen on the runtime port supplied through:

```text
$PORT
```

The included Dockerfile is configured for this behavior.

---

## Streamlit crashes after login

Make sure the application uses:

```python
st.rerun()
```

rather than the removed/deprecated:

```python
st.experimental_rerun()
```

---

# 🔒 Security

The frontend does not contain database credentials.

Do not put any of the following into the UI repository:

```text
DATABASE_URL
JWT_SECRET_KEY
PostgreSQL passwords
production credentials
```

The UI only needs the public API URL.

The JWT access token is session state and should be treated as sensitive.

For production use:

- Use HTTPS
- Never commit secrets
- Use a secure backend JWT secret
- Avoid printing access tokens in logs
- Do not expose database credentials to the frontend

---

# 🔄 Frontend ↔ Backend Compatibility

The UI depends on the NoteKeeper API contract.

If the backend changes:

- endpoint paths
- request schemas
- response schemas
- authentication behavior
- status codes

the frontend may need to be updated.

When changing the backend API, update the UI client and test the complete flow:

```text
Register
  ↓
Login
  ↓
Dashboard
  ↓
List notes
  ↓
Create note
  ↓
Edit note
  ↓
Delete note
  ↓
Logout
```

---

# 📌 Current Project Status

- [x] Streamlit application
- [x] Separate frontend repository
- [x] Login UI
- [x] Registration UI
- [x] JWT session handling
- [x] Dashboard
- [x] Notes listing
- [x] Note creation
- [x] Note editing
- [x] Note deletion UI
- [x] Search/filtering
- [x] Logout
- [x] Custom UI styling
- [x] Docker support
- [x] Render deployment
- [x] Configurable backend URL
- [x] Connected to deployed FastAPI backend

### Future improvements

Potential next steps include:

- Dedicated tag management
- Better token/session persistence
- Improved error handling
- Frontend automated tests
- API health indicator
- Pagination for large note collections
- Rich note editing
- Markdown support
- Note sorting and filtering
- CI checks for the UI
- Production observability

---

# 🤝 Contributing

1. Fork the repository.
2. Create a branch:

```bash
git checkout -b feature/my-change
```

3. Make your changes.
4. Test locally against the backend.
5. Run Ruff.
6. Commit:

```bash
git commit -m "feat: describe change"
```

7. Push your branch.
8. Open a pull request.

When changing UI behavior that depends on the API, test both repositories together.

---

# 📄 License

No license has currently been declared for this repository.

Until a license is added, treat the source code as **all rights reserved**.

---

## Author

**Hachem Brahimi**

GitHub: https://github.com/Brahimi-Hachem
