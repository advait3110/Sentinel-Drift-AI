# 🛡️ Sentinel Drift AI
### AI-Powered Security Control Drift & Misconfiguration Detection

![Status](https://img.shields.io/badge/Status-Deployed-success)
![Frontend](https://img.shields.io/badge/Frontend-React%20%2B%20Vite-blue)
![Backend](https://img.shields.io/badge/Backend-FastAPI-green)
![Database](https://img.shields.io/badge/Database-Supabase-3ECF8E)
![AI](https://img.shields.io/badge/AI-Google%20Gemini-purple)
![Deployment](https://img.shields.io/badge/Deployment-Vercel%20%7C%20Render-black)

**Sentinel Drift AI** is an AI-powered security analysis platform designed to identify security control drift, detect repository misconfigurations, and help development teams understand potential security risks before they become serious vulnerabilities.

It combines automated security analysis, rule-based detection, centralized scan storage, and AI-generated security insights into a unified dashboard.

---

## 🚀 Live Deployment(On Backend first & then Frontend)

| Component | Platform | URL |
|---|---|---|
| Frontend | Vercel | https://sentinel-drift-ai.vercel.app |
| Backend | Render | https://sentinel-drift-ai-1.onrender.com |
| Backend Health | Render | https://sentinel-drift-ai-1.onrender.com/health |

---

## 🎯 Problem Statement

Modern software development environments continuously evolve through code changes, infrastructure updates, configuration modifications, and deployment activities.

These changes can introduce security misconfigurations and cause previously established security controls to drift from their intended state.

Traditional security tools often generate findings without providing sufficient context to help development teams understand the underlying risks and prioritize remediation.

Organizations need a centralized solution that can:

- Identify security misconfigurations.
- Detect deviations from established security rules.
- Analyze repository-level security issues.
- Provide understandable explanations of detected risks.
- Maintain historical security scan records.
- Help developers prioritize security remediation.

## 💡 Our Solution

Sentinel Drift AI provides a centralized security analysis dashboard that combines rule-based security checks with AI-assisted explanations.

### Key Features

- **Automated Security Scanning:** Analyze repositories and identify potential security misconfigurations.
- **Rule-Based Detection:** Evaluate security configurations against established security rules.
- **AI-Powered Analysis:** Generate AI-assisted security summaries using Google Gemini.
- **Risk Assessment:** Present security findings with severity classifications and risk scores.
- **Scan History:** Maintain historical scan information for reviewing previous assessments.
- **Scan Details:** View detailed information about individual security scans.
- **Centralized Storage:** Store scan information using Supabase.
- **Health Monitoring:** Monitor backend availability and storage connectivity.
- **Dashboard Interface:** Access security scan information through a centralized web interface.

---

## 🏗️ System Architecture

```text
             Developer / Security Team
                        |
                        v
              React + Vite Frontend
                     (Vercel)
                        |
                        | HTTPS / API
                        v
                FastAPI Backend
                    (Render)
                        |
              +---------+---------+
              |                   |
              v                   v
       Security Rule Engine   Scan Repository
              |                   |
              v                   v
       Repository Analysis      Supabase
              |
              v
       Security Findings
              |
              v
       Google Gemini API
        (Optional AI Analysis)
              |
              v
       Security Insights
              |
              v
       Dashboard / Scan History
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, Vite, JavaScript |
| UI Styling | SCSS, CSS |
| Backend | Python, FastAPI |
| API Server | Uvicorn |
| Database / Storage | Supabase |
| AI Integration | Google Gemini API |
| Security Analysis | Python-based rule engine |
| Containerization | Docker |
| Frontend Deployment | Vercel |
| Backend Deployment | Render |
| Version Control | Git, GitHub |

---

## 📂 Project Structure

```text
Sentinel-Drift-AI/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── migrations/
│   ├── tests/
│   ├── uploads/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── api/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── scss/
│   │   ├── utils/
│   │   └── views/
│   │
│   ├── package.json
│   ├── package-lock.json
│   ├── vite.config.mjs
│   └── README.md
│
├── Sample files/
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Local Installation and Setup

### Prerequisites

Install the following:

- Python 3.13+
- Node.js and npm
- Git
- Supabase account
- Google Gemini API key (optional)

### 1. Clone the Repository

```bash
git clone https://github.com/advait3110/Sentinel-Drift-AI.git

cd Sentinel-Drift-AI
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` as a reference.

Configure the required environment variables:

```env
ENVIRONMENT=development

CORS_ORIGINS=http://localhost:3000

SUPABASE_URL=your_supabase_project_url

SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_key

GEMINI_API_KEY=your_gemini_api_key

GEMINI_MODEL=gemini-2.5-flash

AI_ENABLED=true
```

Start the backend:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend URL:

```text
http://localhost:8000
```

Health endpoint:

```text
http://localhost:8000/health
```

### 3. Frontend Setup

Open a new terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Configure the frontend API base URL to point to your local backend:

```text
http://localhost:8000
```

Use the API configuration mechanism already defined in the frontend project.

Start the development server:

```bash
npm run dev
```

Open the local frontend URL displayed by Vite.

---

## 🔐 Environment Variables

### Backend Configuration

| Variable | Description |
|---|---|
| ENVIRONMENT | Application environment |
| CORS_ORIGINS | Allowed frontend origins |
| SUPABASE_URL | Supabase project URL |
| SUPABASE_SERVICE_ROLE_KEY | Server-side Supabase service role key |
| GEMINI_API_KEY | Google Gemini API key |
| GEMINI_MODEL | Gemini model identifier |
| AI_ENABLED | Enable or disable AI analysis |

**Security Note:**

- Never commit `.env` files.
- Never expose the Supabase service role key in frontend code.
- Never expose Gemini API keys in client-side code.
- Store production secrets in Render environment variables.
- Configure frontend API URLs using the appropriate Vercel environment configuration.

---

## ☁️ Deployment Architecture

### Frontend — Vercel

The React + Vite application is deployed using Vercel.

Configuration:

| Setting | Value |
|---|---|
| Repository | Sentinel-Drift-AI |
| Root Directory | frontend |
| Framework | Vite |
| Build Command | npm run build |
| Output Directory | build |
| Install Command | npm install |

### Backend — Render

The FastAPI application is deployed using Render Web Services and Docker.

Configuration:

| Setting | Value |
|---|---|
| Repository | Sentinel-Drift-AI |
| Branch | main |
| Root Directory | backend |
| Runtime | Docker |
| Dockerfile | ./Dockerfile |
| Port | 8000 |

The application uses the port provided by Render through its runtime environment.

### CORS Configuration

Configure the backend's `CORS_ORIGINS` environment variable with the production frontend URL:

```env
CORS_ORIGINS=https://sentinel-drift-ai.vercel.app
```

---

## 🔍 Health Monitoring

Sentinel Drift AI provides a backend health endpoint:

```http
GET /health
```

The endpoint reports:

- Application status.
- Number of loaded security rules.
- Active storage provider.
- Storage connectivity status.
- Storage-related errors, if any.

Example healthy response:

```json
{
  "status": "ok",
  "rules_loaded": 0,
  "storage": "SupabaseScanRepository",
  "storage_ok": true,
  "storage_error": null
}
```

The number of loaded rules depends on the application's actual rule configuration.

---

## 🔮 Future Roadmap

Sentinel Drift AI is designed with the potential to evolve into a continuous security control monitoring platform.

Planned areas of expansion include:

- **Continuous Security Monitoring:** Monitor security configurations across development environments.
- **CI/CD Integration:** Integrate automated security checks into software delivery pipelines.
- **Security Drift Tracking:** Compare security configurations across different scans and identify changes over time.
- **Cloud Security Analysis:** Extend analysis to cloud infrastructure configurations.
- **Policy Compliance Monitoring:** Support security policy evaluation and compliance-oriented reporting.
- **Advanced AI Recommendations:** Generate contextual remediation suggestions.
- **Enterprise Security Dashboard:** Provide centralized visibility across multiple repositories and projects.
- **Automated Alerting:** Notify teams when critical security changes are detected.

---

## 🎯 Project Vision

The long-term vision of Sentinel Drift AI is to become a continuous security control intelligence platform that helps organizations maintain visibility over security configurations as their software, infrastructure, and cloud environments evolve.

Rather than treating security as a one-time assessment, the platform aims to make security control monitoring an ongoing part of the software development lifecycle.

---

## 👨‍💻 Author

**Advaith Hegde**

GitHub: https://github.com/advait3110

Project: [Sentinel Drift AI](https://github.com/advait3110/Sentinel-Drift-AI)

---

## 📄 License

This project is distributed under the license specified in the repository's LICENSE file.
