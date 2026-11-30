# 🌐 Global Supply Chain Risk Predictor (GSCRP)
# Complete Setup Guide From Scratch (100% Free & Local)

> **Zero-Cost Guarantee**: This platform is designed to run completely on your local computer without requiring any paid subscriptions, commercial API keys, or cloud databases. It includes local database persistence, pre-trained production machine learning models, an explainability engine, an AI Copilot, a discrete-event Digital Twin, and an enterprise Next.js dashboard.

---

## 📌 Table of Contents
1. [System Prerequisites & Verification](#1-system-prerequisites--verification)
2. [Cloning the Repository](#2-cloning-the-repository)
3. [Method A: Native Local Execution (Recommended)](#3-method-a-native-local-execution-recommended)
   - [Backend Environment & FastAPI Engine](#step-1-backend-environment--fastapi-engine)
   - [Frontend Environment & Next.js Dashboard](#step-2-frontend-environment--nextjs-dashboard)
4. [Method B: Docker Desktop Execution (One-Command)](#4-method-b-docker-desktop-execution-one-command)
5. [Database Architecture & Auto-Seeding](#5-database-architecture--auto-seeding)
6. [Running the Automated Verification Suite](#6-running-the-automated-verification-suite)
7. [Environment Configuration Reference](#7-environment-configuration-reference)
8. [Troubleshooting & FAQ](#8-troubleshooting--faq)

---

## 1. System Prerequisites & Verification

Before starting, ensure you have the following installed on your machine (Windows, macOS, or Linux):

| Requirement | Supported Versions | Verification Command | Download Link |
|---|---|---|---|
| **Python** | 3.10, 3.11, 3.12, 3.14+ | `python --version` | [python.org/downloads](https://www.python.org/downloads/) |
| **Node.js** | 18.x, 20.x, 22.x+ (LTS) | `node -v` | [nodejs.org](https://nodejs.org/) |
| **npm** | 9.x, 10.x+ | `npm -v` | Included with Node.js |
| **Git** | 2.x+ | `git --version` | [git-scm.com](https://git-scm.com/) |
| *(Optional)* **Docker** | Docker Desktop 4.x+ | `docker --version` | [docker.com](https://www.docker.com/) |

> **⚠️ Windows Note**: When installing Python, make sure to check the box:  
> **☑ Add python.exe to PATH**

---

## 2. Cloning the Repository

Open your terminal (PowerShell, Command Prompt, or Bash) and clone the repository:

```bash
git clone https://github.com/kartikshivhare02/Global-supply-chain-Risk-Predictor-.git
cd Global-supply-chain-Risk-Predictor-
```

Verify your branch is tracking `main`:
```bash
git status
```

---

## 3. Method A: Native Local Execution (Recommended)

Running the project natively gives you full hot-reloading for both the backend (FastAPI) and frontend (Next.js).

### Step 1: Backend Environment & FastAPI Engine

Open your **first terminal window** in the project root:

1. **Create a Python Virtual Environment**:
   ```powershell
   # Windows PowerShell
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```
   *(If Windows blocks script execution, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` then re-run the activate command).*

2. **Install Backend Dependencies**:
   ```bash
   pip install -r backend/requirements.txt
   ```

3. **Launch the FastAPI Server**:
   ```bash
   python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
   ```

4. **Verify Backend Status**:
   - Open your browser to **[http://localhost:8000/docs](http://localhost:8000/docs)** (Interactive Swagger UI).
   - Check the health endpoint: **[http://localhost:8000/health](http://localhost:8000/health)**.
   - Expected Health JSON:
     ```json
     {
       "status": "HEALTHY",
       "service": "Global Supply Chain Risk Predictor",
       "database": "CONNECTED",
       "ml_models": {
         "disruption_classifier": "XGBoost-v1.0 (Exact TreeSHAP)",
         "delay_regressor": "XGBoost-Regressor-v1.0 (MAE < 18h)",
         "supplier_scorer": "AHP + Logistic-Regression (AUC 0.9993)",
         "inventory_forecaster": "Autoregressive-LightGBM (Lag 1/7/14)"
       }
     }
     ```

---

### Step 2: Frontend Environment & Next.js Dashboard

Open a **second terminal window** and navigate to the `frontend/` directory:

1. **Enter the Frontend Folder**:
   ```bash
   cd frontend
   ```

2. **Install Node.js Packages**:
   ```bash
   npm install
   ```

3. **Start the Next.js Development Server**:
   ```bash
   npm run dev
   ```

4. **Open the Dashboard**:
   - Open your browser and navigate to:  
     👉 **`http://localhost:3000`**
   - The platform will load with live telemetry, pre-seeded enterprise shipments, supplier graphs, and AI copilot agents.

---

## 4. Method B: Docker Desktop Execution (One-Command)

If you prefer to run the entire stack inside pre-configured Docker containers:

1. Ensure **Docker Desktop** is running on your machine.
2. From the project root, run:
   ```bash
   docker compose up --build
   ```
3. Once the build finishes:
   - **Frontend Dashboard**: [http://localhost:3000](http://localhost:3000)
   - **Backend API & Swagger**: [http://localhost:8000/docs](http://localhost:8000/docs)
4. To stop the containers:
   ```bash
   docker compose down
   ```

---

## 5. Database Architecture & Auto-Seeding

You **do not** need to install or configure an external database server:

- **Default Engine**: Zero-config embedded SQLite (`gscrp.db` created in project root).
- **Auto-Seeding**: On first boot, `backend/app/main.py` automatically initializes tables via SQLAlchemy and executes `backend/app/db/seed_data.py`.
- **Pre-Seeded Data Includes**:
  - `100` Tier-1 & Tier-2 international manufacturers with real OTIF, PPM defect, and Altman Z-score financial ratings.
  - `150` Multimodal freight consignments with port congestion and weather telemetry.
  - `4` Critical warehouse SKUs (automotive microcontrollers, lithium batteries, server DRAM).
  - Active threat alerts and marine weather advisories.

*(Optional)* If you wish to connect to a cloud PostgreSQL database (like Supabase), simply edit `.env` and set:
```bash
DATABASE_URL=postgresql://user:password@host:5432/dbname
```

---

## 6. Running the Automated Verification Suite

To verify that all machine learning models, database pipelines, and API endpoints are operating with 100% test passing rates, run Pytest from the project root:

```powershell
python -m pytest tests/ -v
```

✅ **Expected Output (15/15 Passed)**:
```text
tests/test_api_endpoints.py::test_health_check PASSED                                          [  6%]
tests/test_api_endpoints.py::test_shipment_disruption_prediction_with_shap PASSED              [ 13%]
tests/test_api_endpoints.py::test_batch_shipment_prediction PASSED                             [ 20%]
tests/test_api_endpoints.py::test_supplier_ahp_scoring PASSED                                  [ 26%]
tests/test_api_endpoints.py::test_supplier_graph PASSED                                        [ 33%]
tests/test_api_endpoints.py::test_inventory_forecast PASSED                                    [ 40%]
tests/test_api_endpoints.py::test_digital_twin_what_if_simulation PASSED                       [ 46%]
tests/test_api_endpoints.py::test_external_signals PASSED                                      [ 53%]
tests/test_api_endpoints.py::test_rag_copilot PASSED                                           [ 60%]
tests/test_phase3_ml_models.py::test_disruption_predictor_valid_inference PASSED               [ 66%]
tests/test_phase3_ml_models.py::test_disruption_predictor_handles_missing_keys PASSED          [ 73%]
tests/test_delay_regressor_valid_inference PASSED                                              [ 80%]
tests/test_phase3_ml_models.py::test_supplier_risk_predictor PASSED                            [ 86%]
tests/test_phase3_ml_models.py::test_demand_forecaster PASSED                                  [ 93%]
tests/test_phase3_ml_models.py::test_anomaly_detector PASSED                                   [100%]
======================= 15 passed in ~8s =======================
```

---

## 7. Environment Configuration Reference

The project includes `.env.example`. To customize variables, copy it to `.env`:

```bash
cp .env.example .env
```

| Variable | Default Value | Description |
|---|---|---|
| `ENVIRONMENT` | `development` | Runtime mode (`development` or `production`). |
| `PORT` | `8000` | Port for the FastAPI server. |
| `DATABASE_URL` | `sqlite:///./gscrp.db` | Database connection URI (SQLite or PostgreSQL). |
| `JWT_SECRET` | `gscrp-enterprise-production-secret-key...` | Cryptographic key for signing JWT auth tokens. |
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000/api/v1` | Backend API URL used by the Next.js frontend. |

---

## 8. Troubleshooting & FAQ

### Q1: `ModuleNotFoundError: No module named 'fastapi'`
**Solution**: Your virtual environment is not active or dependencies were not installed. Ensure you run:
```bash
pip install -r backend/requirements.txt
```

### Q2: Port 8000 or Port 3000 is already in use
**Solution**:
- On Windows, free port 8000:
  ```powershell
  Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess | Stop-Process -Force
  ```
- Or run FastAPI on another port:
  ```bash
  python -m uvicorn backend.app.main:app --port 8080 --reload
  ```
  *(Remember to update `NEXT_PUBLIC_API_URL` in `frontend/src/lib/api.ts` if you change the backend port).*

### Q3: `npm run dev` fails with Node version warning
**Solution**: Next.js 14 requires Node.js 18.17.0 or higher. Download and install the latest LTS version from [nodejs.org](https://nodejs.org/).

### Q4: Does the AI Copilot require an OpenAI API key?
**Solution**: No. The AI Copilot uses our built-in grounded RAG engine and 5-agent supervisor swarm that operates completely locally using enterprise Standard Operating Procedures (SOPs) and real telemetry.
