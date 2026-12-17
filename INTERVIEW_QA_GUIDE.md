# Global Supply Chain Risk Predictor (GSCRP) — Complete Technical Interview & Repository Mastery Guide

> **Prepared For**: MCA Integrated Fresher — IT Placement Interview Preparation  
> **Repository**: `https://github.com/kartikshivhare02/Global-supply-chain-Risk-Predictor-.git` (Branch: `main`, Head Commit: `06a550c`)  
> **Rule of Thumb**: Every technical detail, file path, symbol name, metric, and limitation in this guide is cross-checked directly against the actual source code in this repository—never blindly copied from high-level README claims.

---

## Table of Contents

- [Task 1: Complete Repository Analysis (Code vs. Documentation Audit)](#task-1-complete-repository-analysis-code-vs-documentation-audit)
- [Task 2 & 3: Top 15 Most Important Project Interview Questions](#task-2--3-top-15-most-important-project-interview-questions)
- [Task 4: Additional Technical Interview Preparation](#task-4-additional-technical-interview-preparation)
  - [4.1 30-Second Project Introduction](#41-30-second-project-introduction)
  - [4.2 60-Second Project Introduction](#42-60-second-project-introduction)
  - [4.3 Detailed 2-Minute Project Explanation](#43-detailed-2-minute-project-explanation)
  - [4.4 Project Architecture Diagram](#44-project-architecture-diagram)
  - [4.5 Step-by-Step Project Execution Flowchart](#45-step-by-step-project-execution-flowchart)
  - [4.6 Complete Technology Stack & Justification](#46-complete-technology-stack--justification)
  - [4.7 File-by-File Explanation of the Repository](#47-file-by-file-explanation-of-the-repository)
  - [4.8 Important Functions, Classes, and Algorithms](#48-important-functions-classes-and-algorithms)
  - [4.9 25 Additional Project-Specific Technical Questions](#49-25-additional-project-specific-technical-questions)
  - [4.10 10 Tricky Cross-Questions from Experienced Interviewers](#410-10-tricky-cross-questions-from-experienced-interviewers)
  - [4.11 10 Code-Based & Output-Based Questions from Actual Source Code](#411-10-code-based--output-based-questions-from-actual-source-code)
  - [4.12 5 Scenario-Based Questions with Answers](#412-5-scenario-based-questions-with-answers)
  - [4.13 Important Git & GitHub Questions Related to Your Repository](#413-important-git--github-questions-related-to-your-repository)
  - [4.14 Live Project Demonstration Script](#414-live-project-demonstration-script)
  - [4.15 One-Page Last-Minute Revision Cheat Sheet](#415-one-page-last-minute-revision-cheat-sheet)

---

## Task 1: Complete Repository Analysis (Code vs. Documentation Audit)

### 1.1 High-Level Summary
**Global Supply Chain Risk Predictor (GSCRP)** is an end-to-end full-stack AI/ML web platform built with **FastAPI (Python)** on the backend, **Next.js 14 / React / TypeScript / Tailwind CSS** on the frontend, **SQLAlchemy** for ORM database persistence (SQLite by default, PostgreSQL-compatible), and **scikit-learn / XGBoost / LightGBM / SHAP / NetworkX** for machine learning, explainability, and supply network graph analysis.

### 1.2 Honest Cross-Check: README Claims vs. Actual Source Code
A senior interviewer will often read your `README.md` and then open your source files to verify whether claimed tools are genuinely wired in code. Here is the exact truth from your repository:

| Claimed in `README.md` / Docs | Actual Implementation in Source Code | How to Explain Honestly in Interview |
|---|---|---|
| **XGBoost + TreeSHAP Shipment Disruption** | **Fully implemented.** Phase 1 (`ml_pipeline/src/train_disruption_model.py`) generated `backend/app/ml_engine/artifacts/disruption_model.joblib` used by `DisruptionPredictionService` (`/api/v1/shipments/predict`). Phase 3 (`ml/training/train_disruption.py`) also benchmarked 5 models on 50,000 rows (`XGBoost` Acc `72.57%`, ROC-AUC `0.7488`). | *"I built both a fast production artifact for the API (`disruption_model.joblib`) and an expanded Phase 3 benchmarking pipeline comparing 5 algorithms."* |
| **PostgreSQL / Supabase + pgvector + RedisCache** | **Partially implemented.** `backend/app/db/database.py` uses **SQLAlchemy 2.0** defaulting to local **SQLite** (`sqlite:///./gscrp.db`), compatible with PostgreSQL via `DATABASE_URL`. **Neither `pgvector` nor `Redis` is connected in Python code** (`REDIS_URL` in `.env` is placeholder). | *"Locally I used SQLite through SQLAlchemy for zero-cost portability, with PostgreSQL support via `DATABASE_URL`. pgvector and Redis are designed in the architecture for future cloud scaling."* |
| **LangChain / LangGraph / OpenAI / Gemini LLM** | **Not called via external API.** `backend/app/rag/copilot_service.py` implements a **local deterministic RAG knowledge base** (keyword/BM25-proxy scoring over 4 SOP chunks) and a **custom Python `MultiAgentSupervisor` class** (5 sequential agent methods), with `Prediction Agent` calling real `disruption_service.predict()`. No `openai`, `langchain`, or `langgraph` packages are imported. | *"To keep the project 100% free and deterministic without API key dependencies, I implemented local keyword-based SOP retrieval and a 5-step Python agent orchestrator, with environment hooks ready for LLM API integration."* |
| **Prophet / ARIMA Time-Series Forecasting** | **Autoregressive LightGBM is implemented; Prophet/ARIMA are not used.** `ml/training/train_demand_forecast.py` trains `LGBMRegressor` with `lag_1`, `lag_7`, `lag_14`, rolling mean/std, achieving `MAE = 3.72` vs Seasonal Naive `4.67`. Note: `backend/app/ml_engine/inventory_forecaster.py` attempts to load the `.joblib` model, catches schema mismatch (`demand_lag_1` vs `lag_1`), and falls back cleanly to day-of-week seasonality (`1.22` / `0.94`). | *"I selected Autoregressive LightGBM over Prophet for lower latency on tabular lag features, and added a seasonality fallback in the API service while aligning inference schemas."* |
| **SimPy Digital Twin** | **NumPy analytical/Monte Carlo formula, not `simpy`.** `DigitalTwinSimulator` in `backend/app/ml_engine/digital_twin.py` computes delayed shipments, revenue at risk, extra freight cost, and lead-time increase using parameterized capacity and fuel multipliers. | *"I implemented a deterministic scenario stress-testing simulator using NumPy equations; discrete-event `SimPy` queueing is a planned upgrade."* |
| **Leaflet Interactive Map** | **Present in static HTML, unused in Next.js.** `backend/app/static/dashboard.html` includes Leaflet + Plotly CDNs, whereas `frontend/package.json` lists `leaflet` and `react-leaflet` but `frontend/src/app/page.tsx` renders 8 Tailwind dashboard views without a map component yet. | *"The Leaflet map is demonstrated in the baseline static HTML dashboard, while the Next.js 14 dashboard focuses on the 8 core operational tabs."* |
| **Real-World Datasets & Live APIs** | **Offline connectors + synthetic/modeled generators.** `ml/data_collection/api_connectors.py` implements real HTTP clients (`OpenMeteoMarineConnector`, `GDELTNewsConnector`, `WorldBankCommodityConnector`) with exponential backoff. However, the 50,000-row dataset (`ml_pipeline/src/dataset_builder.py`) and 7 raw CSVs (`ml/data_collection/download_datasets.py`) are reproducibly generated/modeled after DataCo schemas, and `backend/app/ml_engine/signals_service.py` serves curated static weather/news payloads. | *"Because live commercial ERP logs and paid maritime feeds aren't freely open, I modeled 50,000 shipments on the DataCo schema with calibrated distributions and built fault-tolerant REST connectors ready for live polling."* |
| **Authentication & Role-Based Access** | **Implemented with a demo bypass.** `auth.py` hashes passwords with `bcrypt` and signs HS256 JWTs (`pyjwt`). However, `get_current_user` returns a default demo user if no `Bearer` token is sent, and `/login` contains a hardcoded demo fallback (`admin@gscrp.ai` / `admin1234`). | *"I implemented JWT + bcrypt authentication and `/auth/register`, `/auth/login`, `/auth/me` endpoints, plus a demo-mode fallback so evaluators can inspect the dashboard immediately."* |

### 1.3 Complete Architecture & Execution Summary
- **Languages**: Python 3.11–3.14 (Backend & ML), TypeScript / TSX / JavaScript (Next.js Frontend), SQL/ORM (SQLAlchemy), YAML (GitHub Actions, Docker Compose), HTML/CSS.
- **Database Schema**: 8 SQLAlchemy tables in `backend/app/db/models.py`: `users`, `suppliers`, `shipments`, `inventory_items`, `disruption_alerts`, `simulation_scenarios`, `external_signals`, `copilot_chat_logs`. Currently standalone tables without `ForeignKey` constraints enforced at DB level.
- **Testing**: `tests/test_api_endpoints.py` (10 API tests using FastAPI `TestClient`) + `tests/test_phase3_ml_models.py` (6 ML inference tests) = **16 passing Pytest tests**. Frontend build verified via `next build` and `tsc --noEmit` in GitHub Actions (`frontend-build` + `backend-tests`).
- **Git History**: 9 commits on `main` (`224e99a` through `06a550c`), showing clean iterative commits across Phases 1–8 and CI/bug fixes (`sqlite+aiosqlite` normalization, copilot `snippet` schema fix, `.gitignore` `/lib/` fix).
- **Inaccessible / Unverifiable Metadata Notice**:
  - No files in the local repository were inaccessible (`git ls-files` listed all 135 tracked files).
  - External links/credentials not bundled: `.env` is gitignored locally (`.env.example` is tracked), and `ml/datasets/raw/` + `ml/saved_models/` are tracked in git.
  - **Individual contribution, team size, and Agile/SDLC methodology cannot be proven solely from git commit logs** (all 9 commits appear under one local git config). Conditional phrasing is provided in Questions 4 and 12 below.

---

## Task 2 & 3: Top 15 Most Important Project Interview Questions

---

### Q1. Explain your project briefly. What is its main objective?
**Priority**: `Very High Priority`

- **Interview-Ready Answer**:
  > *"My project is called the **Global Supply Chain Risk Predictor (GSCRP)**. It is a full-stack AI platform built with FastAPI, Next.js, SQLAlchemy, and machine learning models like XGBoost and LightGBM. Its main objective is to shift supply chain management from reactive firefighting to proactive risk prediction. Instead of finding out a shipment is late after a vessel is already stuck, the platform predicts shipment disruption probability before dispatch, explains the root causes using TreeSHAP, scores supplier default risk, forecasts 30-day warehouse inventory demand, and lets managers test 'what-if' port closure scenarios through an interactive dashboard."*
- **Detailed Explanation**:
  Traditional supply chain tools only report problems *after* a delay or stockout happens. GSCRP combines historical shipment metrics, supplier reliability metrics, marine weather hazard levels, and port congestion tiers to predict risks *before* fulfillment breaks down.
- **Repository Evidence**:
  - FastAPI entry & health metadata: `backend/app/main.py` (`lifespan`, `app`)
  - ML prediction engine: `backend/app/ml_engine/disruption_service.py` (`DisruptionPredictionService.predict`)
  - Frontend 8-tab command center: `frontend/src/app/page.tsx` (`Home`)
- **Follow-Up Questions**:
  1. *What are the main inputs to your shipment disruption prediction?* -> `shipping_mode`, `order_region`, `customer_country`, `order_item_quantity`, `product_category`, `product_price`, `order_profit_ratio`, `distance_km`, `weather_hazard_index`, and `port_congestion_level` (`ShipmentPredictionRequest` in `backend/app/schemas/shipments.py`).
  2. *How do you show why a shipment is risky?* -> Using `shap.TreeExplainer`, which calculates exact feature contributions (`attribution` and `direction`: `increases_risk` or `decreases_risk`).
  3. *Who is the target user?* -> Logistics dispatchers, procurement managers, warehouse inventory controllers, and supply chain directors.
- **Important Keywords**: `Proactive Mitigation`, `Disruption Classification`, `TreeSHAP`, `Digital Twin`, `OTIF`, `Stockout Forecasting`, `Full-Stack ML`.
- **Common Mistakes**:
  - Calling it "just a dashboard" instead of explaining the live FastAPI inference + database + ML pipeline.
  - Saying "it uses real-time satellite GPS from ships" (not implemented—uses distance, region, weather hazard index, and congestion level inputs).

---

### Q2. Why did you choose this project? What real-world problem does it solve?
**Priority**: `Very High Priority`

- **Interview-Ready Answer**:
  > *"I chose this project because recent global events—like the Suez Canal blockage, Red Sea shipping diversions, and semiconductor shortages—showed how fragile global supply chains are. Most small and mid-sized companies rely on spreadsheets or legacy ERPs that only act as rear-view mirrors: they report a delay after inventory runs out. I wanted to build a practical major project that solves three real-world problems: predicting delays early enough to reroute cargo, exposing hidden single-source supplier bottlenecks, and explaining AI predictions transparently so logistics managers actually trust the alerts."*
- **Detailed Explanation**:
  A single late component (like a microcontroller `SKU-SEMI-5501`) can stop an entire factory assembly line. By combining delay probabilities (`XGBoost`), supplier solvency scoring (`AHP` + `LogisticRegression`), and safety stock/ROP calculations, businesses can reserve air freight or switch to backup suppliers days earlier.
- **Repository Evidence**:
  - `ml/reports/phase2_final_report.md`, `backend/app/ml_engine/supplier_scorer.py` (`single_source_criticality` penalty `1.25x`), `backend/app/api/v1/endpoints/suppliers.py` (`get_supplier_dependency_graph`).
- **Follow-Up Questions**:
  1. *Why do managers distrust black-box AI?* -> Because rejecting a carrier or paying extra for air freight costs thousands of dollars; managers need proof (like SHAP feature drivers), not just a raw `0.82` number.
  2. *What is a single point of failure in supply chains?* -> Relying on a Tier-1 or Tier-2 supplier with no backup, or a hub with high betweenness centrality (like `HUB-ROTTERDAM` or `SUP-TSMC` in `suppliers.py`).
  3. *What happens if a factory hits a stockout?* -> Production halts; our `InventoryForecaster` flags the exact `stockout_date` and `days_until_stockout` when projected inventory drops below `safety_stock_threshold`.
- **Important Keywords**: `Rear-View Visibility`, `Single Point of Failure`, `Bullwhip Effect`, `Explainable AI (XAI)`, `Safety Stock`, `Lead Time Variance`.
- **Common Mistakes**:
  - Giving generic answers like "Supply chain is trending." Always tie it to **delay visibility**, **explainability**, and **stockout prevention**.

---

### Q3. What technologies did you use, and why did you choose them over alternatives?
**Priority**: `Very High Priority`

- **Interview-Ready Answer**:
  > *"On the backend, I chose **FastAPI** with **Pydantic v2** instead of Flask or Django because FastAPI gives automatic OpenAPI/Swagger documentation, strict request/response type validation, and high performance for serving ML endpoints. For the frontend, I chose **Next.js 14 with TypeScript and Tailwind CSS** instead of plain HTML or React CRA for clean modular state, type-safe API contracts, and responsive UI styling. For machine learning on tabular logistics data, I chose **XGBoost and LightGBM** over Deep Neural Networks because gradient boosted trees train faster, generalize better on structured business tables, and support polynomial-time **TreeSHAP** explanations. For database persistence, I used **SQLAlchemy ORM** with SQLite locally so the app runs zero-cost out of the box while staying portable to PostgreSQL."*
- **Detailed Explanation**:
  Every technology solves a specific engineering trade-off:
  - `FastAPI` vs `Flask`: Built-in Pydantic validation catches bad inputs (like negative `distance_km` or `weather_hazard_index > 10.0`) before hitting ML models.
  - `XGBoost/LightGBM` vs `Deep Learning`: Neural nets require massive datasets and heavy tuning for tabular columns; tree ensembles naturally handle non-linear thresholds (e.g., `Severe` port congestion + `High` weather hazard).
  - `SQLAlchemy` vs raw SQL: Lets the exact same Python models in `backend/app/db/models.py` run on local SQLite (`gscrp.db`) or cloud PostgreSQL just by changing `DATABASE_URL`.
- **Repository Evidence**:
  - `backend/requirements.txt` (`fastapi`, `uvicorn`, `pydantic`, `sqlalchemy`, `xgboost`, `lightgbm`, `shap`, `networkx`, `pyjwt`, `bcrypt`)
  - `frontend/package.json` (`next ^14.2.5`, `react ^18.3.1`, `tailwindcss ^3.4.7`, `typescript ^5.5.4`, `lucide-react`)
- **Follow-Up Questions**:
  1. *Why Logistic Regression won over XGBoost on supplier default risk (`ROC-AUC 0.9993`)?* -> Supplier risk (`suppliers_cleaned.csv`, 1,250 rows) has a strong linear relationship with financial health score and OTIF compliance, so L2-regularized Logistic Regression generalized without overfitting.
  2. *Why did you include TypeScript on the frontend?* -> To enforce compile-time interfaces (`ShipmentPredictionResult`, `SupplierRecord`, `InventoryForecastResult` in `frontend/src/types/index.ts`) matching FastAPI schemas.
  3. *Why use NetworkX instead of Neo4j?* -> For a lightweight graph of Tier-1/Tier-2 suppliers and hubs, NetworkX computes betweenness centrality in memory without needing a separate graph database server.
- **Important Keywords**: `Pydantic Validation`, `Swagger/OpenAPI`, `Tabular Data`, `Gradient Boosting`, `SQLAlchemy ORM`, `Type Safety`.
- **Common Mistakes**:
  - Claiming you used `LangGraph`, `Redis`, `Prophet`, or `pgvector` in production code when they are only architectural/future proposals in `README.md`.

---

### Q4. What was your role and individual contribution to this project?
**Priority**: `Very High Priority`

*(Note: Because all 9 commits in the GitHub repository were pushed from one account/workspace, the repository alone cannot prove whether this was a solo project or a team project. Use Option A if you built it solo, or Option B if you had teammates—never exaggerate your contribution.)*

- **Interview-Ready Answer (Option A — Solo Major Project)**:
  > *"This was my individual final-year major project, so I handled the end-to-end engineering lifecycle across all layers. Specifically, I designed the modular folder structure separating `ml/`, `backend/`, `frontend/`, and `tests/`; built the data preprocessing and feature engineering scripts with chronological train/validation/test splits; benchmarked 16 ML model variants and wired TreeSHAP explainability; developed the FastAPI backend with SQLAlchemy persistence and JWT authentication; built the 8-tab Next.js TypeScript dashboard; and set up Pytest automated testing plus GitHub Actions CI."*
- **Interview-Ready Answer (Option B — Team Project, Customize Your Exact Part)**:
  > *"In our team, I led the [Backend & ML Integration / Full-Stack Architecture]. My direct contributions were building the FastAPI REST endpoints in `backend/app/api/v1/`, integrating the trained XGBoost + TreeSHAP inference service (`DisruptionPredictionService`), designing the 8 SQLAlchemy database models in `models.py`, resolving integration bugs like Pydantic response schema mismatches and CI `.gitignore` tracking issues, and writing the 16 Pytest tests."*
- **Repository Evidence**:
  - Commit history (`git log --oneline`): `224e99a` (Phase 1 baseline) -> `f02e035` (Phase 2 data engineering) -> `991b257` (Phase 3 ML & SHAP) -> `2c2158e` (Phases 4–8 backend DB, Next.js UI, RAG, Digital Twin, CI) -> `deacb44`, `724866f`, `47f1224`, `06a550c` (CI, DB URI, Copilot, and `.gitignore` bug fixes).
- **Follow-Up Questions**:
  1. *Which single module are you most proud of building?* -> Pick one you know deeply—e.g., `DisruptionPredictionService` with TreeSHAP waterfall attribution, or fixing the temporal leakage via `shift(1).expanding().mean()` and chronological splitting.
  2. *How did you structure the codebase so ML and backend stay decoupled?* -> Offline training & model cards live in `ml/`, while FastAPI loads serialized `.joblib` artifacts through service wrappers in `backend/app/ml_engine/`.
  3. *What part took the longest to debug?* -> Resolving schema alignment between trained pipelines and API payloads, fixing `sqlite+aiosqlite` sync engine errors, and debugging why GitHub Actions `frontend-build` failed due to `.gitignore` hiding `frontend/src/lib/api.ts`.
- **Important Keywords**: `End-to-End Ownership`, `Separation of Concerns`, `Model Serialization`, `CI/CD Debugging`.
- **Common Mistakes**:
  - Saying "I built every algorithm from scratch mathematically" when you used `scikit-learn`, `xgboost`, `lightgbm`, and `shap`. Say *"I engineered the pipelines, feature transformations, chronological splits, and evaluation benchmarks using scikit-learn, XGBoost, LightGBM, and SHAP."*

---

### Q5. Explain the architecture of your project. How do its components communicate?
**Priority**: `Very High Priority`

- **Interview-Ready Answer**:
  > *"The project follows a **3-tier decoupled client-server architecture** plus an offline ML pipeline layer. At the Presentation Tier, the **Next.js 14** frontend (`frontend/src/app/page.tsx`) calls typed `fetch` helpers in `frontend/src/lib/api.ts` over HTTP JSON to `/api/v1/*`. At the Application Tier, **FastAPI** (`backend/app/main.py`) validates requests with **Pydantic** schemas, handles CORS and JWT auth, and delegates requests to domain services in `backend/app/ml_engine/` and `backend/app/rag/`. At the Data & Persistence Tier, **SQLAlchemy** persists operational records to SQLite (`gscrp.db`) or PostgreSQL, while serialized `.joblib` ML bundles are loaded in-process into RAM for sub-5ms predictions."*
- **Detailed Explanation**:
  Instead of hosting ML models on a separate slow server, we use an **in-process model-serving pattern**: when FastAPI boots, `lifespan()` initializes DB tables and seeds data (`seed_database`), and singletons like `disruption_service`, `supplier_scorer`, `inventory_forecaster`, `digital_twin_simulator`, and `copilot_service` handle requests directly in memory.
- **Repository Evidence**:
  - Router hub: `backend/app/api/v1/router.py` mounting 8 sub-routers (`/auth`, `/analytics`, `/shipments`, `/suppliers`, `/inventory`, `/simulation`, `/signals`, `/copilot`)
  - Frontend API client: `frontend/src/lib/api.ts` (`API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1'`)
- **Follow-Up Questions**:
  1. *Why load `.joblib` models inside FastAPI instead of a separate ML microservice?* -> It eliminates an extra HTTP network hop, keeping prediction latency low for real-time UI use; at larger scale, we could split it into a separate inference worker.
  2. *How do the frontend and backend stay decoupled?* -> Through `CORS` middleware (`CORSMiddleware` in `main.py`), versioned JSON REST routes (`/api/v1/...`), and `NEXT_PUBLIC_API_URL` environment configuration.
  3. *What runs during FastAPI startup?* -> The `lifespan` async context manager calls `Base.metadata.create_all(bind=engine)` and `seed_database(db)`.
- **Important Keywords**: `3-Tier Architecture`, `REST API`, `Dependency Injection (Depends(get_db))`, `In-Process Inference`, `Lifespan Event`, `CORS`.
- **Common Mistakes**:
  - Saying "Next.js talks directly to SQLite" (it never touches the DB; all DB access goes through FastAPI endpoints).

---

### Q6. How does your project work? Explain its complete execution flow.
**Priority**: `Very High Priority`

- **Interview-Ready Answer**:
  > *"The system works in two phases: an offline ML training flow and a live runtime request flow. Offline, raw datasets are cleaned and merged in `ml/preprocessing/feature_engineering.py`, sorted chronologically, split 70/15/15, and used to train and serialize `.joblib` bundles. At runtime, when the FastAPI backend boots, `lifespan` creates the 8 database tables and seeds 100 suppliers, 150 shipments, 4 inventory SKUs, 3 alerts, and 3 signals if empty. When a user opens `http://localhost:3000`, `page.tsx` fetches KPI summaries, suppliers, graph bottlenecks, inventory forecasts, and signals in parallel via `Promise.all`. When the user submits a shipment prediction, FastAPI validates the JSON via `ShipmentPredictionRequest`, transforms features using the saved `ColumnTransformer`, runs XGBoost `predict_proba`, computes TreeSHAP attributions, saves the shipment to the database, and returns JSON for the UI to render."*
- **Detailed Explanation**:
  Think of it as:
  1. **Startup**: DB tables created $\rightarrow$ auto-seeded from CSVs $\rightarrow$ `.joblib` models loaded into memory.
  2. **Dashboard Load**: Frontend fires 7 concurrent GET/POST calls to populate Overview, Suppliers, Graph, Inventory, Weather, News, and Alerts.
  3. **Interactive Action**: User runs Shipment Predictor, What-If Simulation, or AI Copilot $\rightarrow$ FastAPI validates $\rightarrow$ Service runs ML/math/RAG $\rightarrow$ DB logs the result $\rightarrow$ Next.js updates React state.
- **Repository Evidence**:
  - Offline flow: `ml/data_collection/download_datasets.py` $\rightarrow$ `ml/preprocessing/feature_engineering.py` $\rightarrow$ `ml/training/train_*.py` $\rightarrow$ `ml/explainability/shap_analysis.py`
  - Online flow: `backend/app/main.py` (`lifespan`) $\rightarrow$ `backend/app/api/v1/endpoints/shipments.py` (`predict_shipment_disruption`) $\rightarrow$ `backend/app/ml_engine/disruption_service.py` (`predict`)
- **Follow-Up Questions**:
  1. *What happens if the database is already seeded and the server restarts?* -> `seed_database()` checks `if db.query(Model).count() == 0:` before inserting, so it doesn't duplicate records.
  2. *What happens if saving a new prediction to SQLite fails during `/predict`?* -> The endpoint wraps `db.add` / `db.commit` in `try...except` with `db.rollback()`, so the user still gets their ML prediction safely.
  3. *How does the AI Copilot decide between standard RAG and the Multi-Agent Swarm?* -> In `SupplyChainCopilot.answer_query()`, if the query contains action/analysis keywords (`"agent"`, `"swarm"`, `"workflow"`, `"analyze"`, `"evaluate"`, `"investigate"`, `"recommend"`), it invokes `self.swarm.run_multi_agent_workflow(query)`.
- **Important Keywords**: `Offline Training vs Online Inference`, `Lifespan Initialization`, `Idempotent Seeding`, `Promise.all`, `ColumnTransformer`.
- **Common Mistakes**:
  - Confusing `ml/training/train_disruption.py` (which uses 25 features) with `ml_pipeline/src/train_disruption_model.py` (which built the 9-input/28-transformed-feature artifact used by `backend/app/ml_engine/disruption_service.py`). Know both!

---

### Q7. What challenges did you face during development, and how did you overcome them?
**Priority**: `Very High Priority`

*(Because challenges come directly from your project's documented bug fixes and git commits, every example below is 100% backed by your repo history!)*

- **Interview-Ready Answer**:
  > *"I faced four real engineering challenges while building and deploying this project:*
  > *1. **Preventing Temporal Data Leakage**: Random train-test splits caused future order patterns to leak into past predictions. I fixed this by sorting strictly by `order_date`, using `iloc` chronological 70/15/15 splits, fitting scalers/encoders only on training rows, and computing historical delay rates using `shift(1).expanding().mean()`.*
  > *2. **TreeSHAP Compatibility**: When Logistic Regression scored highest on ROC-AUC (`0.7492`), `shap.TreeExplainer` crashed with `InvalidModelError`. I resolved this by selecting **XGBoost** as the champion tree model via a composite score (`0.40*ROC + 0.35*F1 + 0.25*Acc`) and adding a fallback to `xgboost_bundle.joblib` in `shap_analysis.py`.*
  > *3. **Pydantic & Database Runtime Bugs**: I fixed a `ModuleNotFoundError: aiosqlite` crash caused by an async SQLite URI in `.env` by normalizing `sqlite+aiosqlite://` to `sqlite://` in `database.py`, and fixed a `500` validation error in the Multi-Agent Copilot when `DocumentCitation` required a `snippet` field.*
  > *4. **GitHub Actions CI Failure**: `frontend-build` passed locally but failed on GitHub because `.gitignore` had an unanchored `lib/` rule (meant for Python) that silently ignored `frontend/src/lib/api.ts`. Anchoring `/lib/` to the root fixed the CI build."*
- **Detailed Explanation**:
  Each bug demonstrates practical debugging skills: ML theory (`TreeExplainer` only works on trees), data engineering (`merge_asof(..., direction='backward')` & `shift(1)`), backend serialization (Pydantic schema matching & SQLAlchemy drivers), and DevOps/Git hygiene (`.gitignore` glob behavior).
- **Repository Evidence**:
  - `ml/explainability/shap_analysis.py` (lines 47–60, fallback from non-tree model to `xgboost_bundle.joblib`)
  - `backend/app/db/database.py` (lines 8–10, `sqlite+aiosqlite://` normalization)
  - Commit `47f1224` (`copilot_service.py` missing `snippet` fix)
  - Commit `06a550c` (`.gitignore` `/lib/` anchor fix)
- **Follow-Up Questions**:
  1. *Why did `suppliers_raw.csv` fail stratified splitting initially?* -> Only 1 positive sample existed before threshold calibration (`download_datasets.py`), causing `ValueError: The least populated classes in y have only 1 member`. Adjusting the risk threshold produced a realistic class balance for `stratify=y`.
  2. *Why did Next.js throw `TypeError: __webpack_modules__[moduleId] is not a function` locally?* -> Running `next build` while `next dev` was active overwrote `frontend/.next` with production chunks; stopping the stale Node process on port `3000` and clearing `.next` fixed it.
  3. *What does `merge_asof(..., direction='backward')` do?* -> It joins market bunker fuel prices onto each shipment using the latest price *on or before* `order_date`, never future prices.
- **Important Keywords**: `Lookahead Bias`, `TreeExplainer`, `Composite Model Selection`, `ResponseValidationError`, `Gitignore Anchoring`.
- **Common Mistakes**:
  - Saying "I didn't face any challenges, everything worked smoothly" — interviewers see that as a red flag that you didn't actually build or debug the project.

---

### Q8. Which database did you use and why? Explain the database schema and relationships.
**Priority**: `Very High Priority`

- **Interview-Ready Answer**:
  > *"I used **SQLAlchemy 2.0 ORM** backed by **SQLite (`gscrp.db`)** for zero-configuration local execution, with full portability to **PostgreSQL / Supabase** simply by setting the `DATABASE_URL` environment variable. My schema in `backend/app/db/models.py` defines **8 tables** using UUID primary keys (`String(36)`): `users`, `suppliers`, `shipments`, `inventory_items`, `disruption_alerts`, `simulation_scenarios`, `external_signals`, and `copilot_chat_logs`. Currently, these 8 tables are designed as independent domain entities without strict database-level foreign keys so each module—analytics, predictions, alerts, and simulations—can operate and scale independently, while logically linking via identifiers like `supplier_id`, `sku`, and `affected_nodes` JSON arrays."*
- **Detailed Explanation**:
  Be honest about foreign keys! Even though `models.py` imports `ForeignKey` and `relationship`, **no `ForeignKey(...)` columns are currently declared on the 8 tables**. Explaining *why* (for modular seeding/MVP decoupling) and *how you would add them* (e.g., `Shipment.supplier_id -> suppliers.id`, `CopilotChatLog.user_id -> users.id`) shows strong database design maturity.
- **Repository Evidence**:
  - `backend/app/db/database.py`: `create_engine`, `SessionLocal`, `Base`, `get_db()`
  - `backend/app/db/models.py`: `User`, `Supplier`, `Shipment`, `InventoryItem`, `DisruptionAlert`, `SimulationScenario`, `ExternalSignal`, `CopilotChatLog`
  - `backend/app/db/seed_data.py`: `seed_database(db)`
- **Schema Overview Table**:
  | Table | Primary Key | Key Columns |
  |---|---|---|
  | `users` | `id` (UUID) | `email` (unique indexed), `hashed_password`, `full_name`, `role`, `is_active` |
  | `suppliers` | `id` (UUID) | `supplier_id` (unique), `name`, `country`, `tier`, `otif_compliance_pct`, `defect_rate_ppm`, `financial_health_score`, `composite_risk_score`, `risk_level` |
  | `shipments` | `id` (UUID) | `tracking_no` (unique), `shipping_mode`, `order_region`, `distance_km`, `weather_hazard_index`, `predicted_delay_probability`, `is_disrupted` |
  | `inventory_items` | `id` (UUID) | `sku` (unique), `warehouse_id` (indexed), `current_stock`, `safety_stock_threshold`, `reorder_point`, `stockout_risk_score` |
  | `disruption_alerts` | `id` (UUID) | `alert_type`, `severity`, `title`, `affected_nodes` (`JSON`), `is_resolved` |
  | `simulation_scenarios` | `id` (UUID) | `name`, `disrupted_nodes` (`JSON`), `duration_days`, `capacity_reduction_pct`, `results_json` (`JSON`) |
  | `external_signals` | `id` (UUID) | `signal_type`, `source`, `impact_score`, `region`, `metadata_json` (`JSON`) |
  | `copilot_chat_logs` | `id` (UUID) | `session_id` (indexed), `user_query`, `bot_response`, `citations_json` (`JSON`) |
- **Follow-Up Questions**:
  1. *Why use UUIDs (`str(uuid.uuid4())`) instead of auto-increment integer IDs?* -> UUIDs prevent ID guessing attacks in APIs (IDOR) and avoid collisions when merging data across distributed services.
  2. *Why `connect_args={"check_same_thread": False}` for SQLite?* -> FastAPI handles requests across multiple worker threads, and SQLite by default restricts a connection to the thread that created it.
  3. *What migrations tool would you add next?* -> **Alembic** (`alembic init`) instead of relying solely on `Base.metadata.create_all()`.
- **Important Keywords**: `SQLAlchemy ORM`, `UUID Primary Keys`, `JSON Columns`, `check_same_thread`, `SessionLocal`, `Connection Pooling (pool_pre_ping)`.
- **Common Mistakes**:
  - Claiming you have foreign key constraints or Alembic migrations already running in the database when `models.py` uses `Base.metadata.create_all()` without `ForeignKey` columns.

---

### Q9. What are the main features of your project? What makes it different from existing systems?
**Priority**: `High Priority`

- **Interview-Ready Answer**:
  > *"The platform includes 8 integrated modules: an **Executive KPI Dashboard**, **Shipment Disruption Predictor with TreeSHAP explanations**, **AHP + ML Supplier Intelligence with a NetworkX Dependency Graph**, **30-day SKU Demand & Stockout Forecaster (ROP/EOQ)**, **Weather & Geopolitical News Signals**, a **What-If Digital Twin Simulator**, an **AI Copilot with a 5-Agent Swarm**, and **Active Threat Alerts**. What makes it different from standard student projects or legacy ERP tools is **Explainable AI + Prescriptive Action**: instead of printing a static risk badge, it tells dispatchers *why* a shipment is risky using Shapley values, *which* hub is a graph bottleneck using NetworkX centrality, and *what* SOP action to execute."*
- **Detailed Explanation**:
  Most academic SCM projects stop at a single Jupyter notebook predicting `0` or `1`. GSCRP pairs **5 distinct ML/analytics tasks** (classification, regression, supplier risk, time-series forecasting, anomaly detection) with a full-stack web dashboard, database logging, and automated tests.
- **Repository Evidence**:
  - 8-tab UI in `frontend/src/app/page.tsx`
  - 5 Phase 3 tasks in `ml/training/` + `ml/inference/`
  - Graph bottlenecks via `nx.betweenness_centrality(G)` in `backend/app/api/v1/endpoints/suppliers.py`
- **Follow-Up Questions**:
  1. *How does the supplier dependency graph find bottlenecks?* -> It builds a directed graph `nx.DiGraph()` from `SUP-NIPPON -> SUP-TSMC -> HUB-ROTTERDAM -> PLANT-MUNICH` and ranks nodes using `nx.betweenness_centrality(G)`.
  2. *How do you compute Reorder Point (ROP) and Economic Order Quantity (EOQ)?* -> `ROP = ceil(lead_time * avg_demand + safety_stock)` where `safety_stock = ceil(1.65 * sqrt(lead_time) * daily_sigma)` (95% service level), and Wilson `EOQ = ceil(sqrt(2 * annual_demand * 75 / 12))` (`inventory_forecaster.py`).
  3. *How is anomaly detection different from disruption prediction?* -> Disruption prediction is **supervised** (trained on `shipment_disrupted` labels), while `IsolationForest` (`contamination=0.03`) is **unsupervised** and flags rare outlier feature combinations (`mean_delay_of_anomalies = 0.94` vs `0.55` days).
- **Important Keywords**: `TreeSHAP`, `Betweenness Centrality`, `Analytic Hierarchy Process (AHP)`, `Wilson EOQ`, `Safety Stock`, `Multi-Agent Consensus`.
- **Common Mistakes**:
  - Listing future wishlist items (like real-time GPS satellite vessel tracking) as existing features.

---

### Q10. How did you test your project? What bugs did you encounter, and how did you fix them?
**Priority**: `Very High Priority`

- **Interview-Ready Answer**:
  > *"I tested the project using **Pytest** across two test suites totaling **16 automated tests**, alongside TypeScript type-checking (`tsc --noEmit`), Next.js production builds (`next build`), and GitHub Actions CI. `tests/test_api_endpoints.py` tests 10 FastAPI endpoints via `TestClient`—covering `/health`, single and batch disruption prediction with SHAP, AHP scoring, NetworkX graph, inventory forecasting, Digital Twin simulation, signals, RAG copilot, and the Multi-Agent Swarm. `tests/test_phase3_ml_models.py` tests 6 ML inference services including missing-key fallback handling. Key bugs I caught and fixed during testing included a missing `product_category` field causing HTTP `422`, an `UnboundLocalError` for `np` in `copilot_service.py`, a missing `snippet` field causing HTTP `500` in the Multi-Agent Swarm, and `sqlite+aiosqlite` failing sync SQLAlchemy startup."*
- **Detailed Explanation**:
  Testing happened at three levels:
  1. **ML Unit/Inference Tests** (`test_phase3_ml_models.py`): Verify `.joblib` loading, valid probability ranges (`0.0 <= p <= 1.0`), missing feature resilience, and output schemas.
  2. **Backend API Integration Tests** (`test_api_endpoints.py`): Exercise FastAPI routers, Pydantic validation, ML engines, and SQLAlchemy DB writes using `TestClient(app)`.
  3. **Frontend & CI Verification**: `tsc --noEmit` + `next build` on GitHub Actions (`ubuntu-latest`). *(Honest note: Jest/Playwright frontend UI unit tests are not yet implemented.)*
- **Repository Evidence**:
  - `tests/test_api_endpoints.py` (10 tests)
  - `tests/test_phase3_ml_models.py` (6 tests)
  - `.github/workflows/ci.yml` (`backend-tests` + `frontend-build`)
- **Follow-Up Questions**:
  1. *What is the difference between HTTP 422 and HTTP 500 in FastAPI?* -> `422 Unprocessable Entity` means the client sent invalid/missing request fields caught by Pydantic; `500 Internal Server Error` means an unhandled exception or response validation mismatch happened inside the server.
  2. *Why use `scope="module"` on Pytest fixtures in `test_phase3_ml_models.py`?* -> Loading `.joblib` files once per module instead of once per test makes the suite much faster.
  3. *What testing is still missing?* -> Frontend component tests (Jest/React Testing Library), dedicated `/auth` RBAC permission tests, and load/stress testing (Locust).
- **Important Keywords**: `Pytest`, `FastAPI TestClient`, `Fixtures`, `Regression Test`, `Schema Validation`, `GitHub Actions CI`.
- **Common Mistakes**:
  - Saying "Yes, I have full frontend Jest and Cypress E2E tests" when only Pytest + `next build` + `tsc` are in the repo.

---

### Q11. How did you implement security in your project?
**Priority**: `High Priority`

- **Interview-Ready Answer**:
  > *"I implemented authentication, password security, input validation, and secret isolation across the backend. Passwords are never stored in plain text—they are salted and hashed with **bcrypt** in `backend/app/core/security.py`, and login/registration issues **HS256-signed JWT tokens** via `pyjwt` with a 24-hour expiration. All incoming API payloads are strictly validated and bounded using **Pydantic** models (for example, `ge=0.0, le=10.0` on weather hazard index), which blocks malformed data. Sensitive files like `.env` and local `.db` files are excluded via `.gitignore`, and primary keys use **UUIDs** instead of sequential integers. Honestly, since this is a local/college evaluation platform, I also enabled a demo fallback user in `get_current_user` and open CORS (`*`)—for real enterprise deployment, I would restrict CORS origins, remove the demo backdoor, and enforce RBAC dependencies on protected routes."*
- **Detailed Explanation**:
  Interviewers *love* honesty on security! Pointing out both what you built (`bcrypt`, `JWT`, `Pydantic bounds`, `UUIDs`, `.gitignore`) and what is relaxed for demo convenience (`allow_origins=["*"]`, fallback `SECRET_KEY`, `demo@gscrp.ai` fallback in `get_current_user`, demo login check in `auth.py`, rate limiting not yet added) proves you understand real-world AppSec.
- **Repository Evidence**:
  - `backend/app/core/security.py` (`hash_password`, `verify_password`, `create_access_token`, `decode_access_token`, `get_current_user`)
  - `backend/app/api/v1/endpoints/auth.py` (`/login`, `/register`, `/me`)
  - `backend/app/schemas/shipments.py`, `suppliers.py`, `inventory.py`, `simulation.py` (`Field(..., ge=..., le=..., gt=...)`)
  - `.gitignore` (`.env`, `*.db`)
- **Follow-Up Questions**:
  1. *Why use `bcrypt` instead of SHA-256 for passwords?* -> SHA-256 is fast and vulnerable to GPU brute-force/rainbow tables; `bcrypt` is intentionally slow and embeds a unique random salt per password (`bcrypt.gensalt()`).
  2. *How does JWT authentication work statelessly?* -> The server signs header + payload (`sub`, `role`, `exp`, `iat`) with `SECRET_KEY`; on later requests, `decode_access_token` verifies the signature and expiration without querying a session table.
  3. *How do you prevent SQL injection?* -> SQLAlchemy ORM parameterizes all queries (`db.query(User).filter(User.email == payload.email)`), rather than concatenating raw SQL strings.
- **Important Keywords**: `bcrypt`, `Salt`, `JWT (HS256)`, `Pydantic Input Bounds`, `ORM Parameterization`, `CORS`, `IDOR Prevention (UUID)`.
- **Common Mistakes**:
  - Claiming you implemented rate limiting or strict route-level RBAC enforcement when `/shipments`, `/suppliers`, and `/simulation` don't currently depend on `get_current_user`.

---

### Q12. Which software development methodology did you follow and why?
**Priority**: `Medium Priority`

*(Note: Development methodology cannot be verified solely from git commits; use this framing tailored to the phased project structure visible in `READMEPHASE2&3.md` and `git log`.)*

- **Interview-Ready Answer**:
  > *"I followed an **Iterative, Phase-Gated Agile-like workflow**, broken into 8 sequential milestones as documented in `READMEPHASE2&3.md` and our git history. Each phase had an explicit verification gate before moving to the next: Phase 1 established the architecture and baseline API; Phase 2 completed data ingestion, cleaning, and EDA; Phase 3 trained, benchmarked, and serialized the ML models with Pytest checks; Phases 4–7 incrementally wired the database, Next.js UI, RAG/Multi-Agent Swarm, and Digital Twin; and Phase 8 finalized Dockerization and CI/CD. This approach was ideal for an AI project because ML model viability had to be validated in Phase 3 before connecting production APIs."*
- **Detailed Explanation**:
  Unlike pure Waterfall (where you don't test until the end) or ad-hoc coding, a phased iterative approach ensures every layer (Data $\rightarrow$ ML $\rightarrow$ Backend $\rightarrow$ Frontend $\rightarrow$ CI) has working tests before integration.
- **Repository Evidence**:
  - `READMEPHASE2&3.md` (explicit quality gates after Phase 2 and Phase 3)
  - `git log --oneline` (`224e99a` $\rightarrow$ `f02e035` $\rightarrow$ `991b257` $\rightarrow$ `2c2158e` $\rightarrow$ fix commits)
- **Follow-Up Questions**:
  1. *Why enforce a stop/quality gate after Phase 3?* -> To verify there is zero target leakage, models beat naive baselines, and artifacts load cleanly before coupling them to FastAPI.
  2. *How does Git fit into iterative development?* -> Feature commits (`feat(phase3)`, `feat(phase4-8)`) followed by targeted bug-fix commits (`fix(db)`, `fix(copilot)`, `fix(ci)`) triggered automated CI checks on every push.
  3. *What CI/CD practices did you use?* -> `.github/workflows/ci.yml` runs `pytest` and `next build` automatically on every `push` or `pull_request` to `main`.
- **Important Keywords**: `Iterative Development`, `Quality Gates`, `CI/CD`, `Incremental Integration`, `Regression Verification`.
- **Common Mistakes**:
  - Saying "We ran 2-week Scrum sprints with Jira standups" if you actually worked solo in phased milestones. Keep it truthful to the repo's phased structure.

---

### Q13. What are the limitations of your project?
**Priority**: `Very High Priority`

- **Interview-Ready Answer**:
  > *"I am very transparent about the current technical limitations of the project:*
  > *1. **Modeled/Simulated Data Inputs**: Because real proprietary enterprise ERP logs and paid maritime AIS feeds are restricted, the 50,000-row dataset and curated weather/news feeds in `signals_service.py` use DataCo-modeled distributions rather than a live streaming Kafka feed.*
  > *2. **Schema Drift Between Phase 1 & Phase 3 ML Artifacts**: FastAPI's `disruption_service.py` uses the Phase 1 9-feature bundle (`disruption_model.joblib`), while `supplier_scorer.py` and `inventory_forecaster.py` currently fall back to AHP/seasonality formulas when encountering feature-name differences with Phase 3 `.joblib` bundles (`ml/inference/` uses the Phase 3 models directly).*
  > *3. **Deterministic Local RAG & Simulator**: `copilot_service.py` uses keyword-based retrieval and rule templates rather than live vector embeddings or an LLM, and `DigitalTwinSimulator` uses analytical NumPy formulas rather than discrete-event queueing.*
  > *4. **Moderate $R^2$ on Delay Regression (`0.0819`)**: Delay duration has high variance caused by unmeasured real-world customs/port events, so regression MAE is `0.746` days even though classification ROC-AUC is `0.7488`."*
- **Detailed Explanation**:
  Plus two minor codebase polish notes worth knowing if an interviewer reads closely:
  - `backend/Dockerfile` says `COPY requirements.txt .` while `requirements.txt` lives at `backend/requirements.txt` (when built from root context `.` in `docker-compose.yml`).
  - `frontend/package.json` includes `leaflet`/`react-leaflet`, which are rendered in `backend/app/static/dashboard.html` but not yet mounted in `frontend/src/app/page.tsx`.
- **Repository Evidence**:
  - `ml_pipeline/src/dataset_builder.py` vs `ml/training/train_disruption.py`
  - `ml/reports/model_comparison.csv` (`Delay Duration Regression` $R^2 = 0.0819$)
  - `backend/app/ml_engine/supplier_scorer.py` (uses `historical_otif_pct` in trained model vs `otif_compliance_pct` in API dataframe)
  - `backend/app/ml_engine/inventory_forecaster.py` (uses `demand_lag_1` vs `lag_1` in `train_demand_forecast.py`)
- **Follow-Up Questions**:
  1. *Why is $R^2 = 0.0819$ acceptable or expected here, and what does it tell you?* -> It tells us honestly that exact *hour/day* delay length depends on stochastic port events we don't observe (like customs inspections), whereas binary disruption classification (`ROC-AUC 0.7488`) is still useful for flagging risk tiers.
  2. *How fast could you align the Phase 3 `.joblib` bundles into `supplier_scorer.py` and `inventory_forecaster.py`?* -> In minutes, by mapping the exact feature dictionary keys (`historical_otif_pct`, `lag_1`, `rolling_mean_7`) or delegating directly to `ml/inference/supplier_risk_predictor.py` and `demand_forecaster.py`.
  3. *Are your 8 database tables linked by foreign keys?* -> Not yet—they are decoupled tables, which makes adding `ForeignKey` relations and Alembic migrations a clean next step.
- **Important Keywords**: `Honest Limitations`, `Stochastic Noise`, `Schema Alignment`, `Static Fallbacks`, `Synthetic vs Live Telemetry`.
- **Common Mistakes**:
  - Claiming "My project has zero limitations and 99% accuracy everywhere." That destroys credibility immediately.

---

### Q14. How would you improve and scale your project in the future?
**Priority**: `High Priority`

- **Interview-Ready Answer**:
  > *"To scale GSCRP from a local MVP into a cloud enterprise product, I would prioritize five improvements:*
  > *1. **Unify Phase 3 Inference Services**: Wire `ml/inference/` (`champion_disruption_model`, `champion_delay_regressor`, `champion_supplier_risk_model`, `champion_demand_forecaster`) directly into FastAPI so all 5 trained models power live API endpoints without fallback paths.*
  > *2. **Managed Cloud DB + Vector Store**: Migrate SQLite to **PostgreSQL + pgvector** (e.g., Supabase) with **Alembic** migrations and foreign key constraints, storing SOP document embeddings for true semantic RAG.*
  > *3. **Live Event Streaming & LLM Upgrade**: Schedule background workers (Celery or FastAPI tasks) to poll `api_connectors.py` (Open-Meteo, GDELT, World Bank) into the database, and connect `SupplyChainCopilot` to Gemini or OpenAI APIs with strict prompt grounding.*
  > *4. **Interactive GIS & Discrete-Event Simulation**: Embed the `react-leaflet` route map in `page.tsx` and upgrade `DigitalTwinSimulator` to `SimPy` queue modeling.*
  > *5. **Production Hardening**: Fix `backend/Dockerfile` (`COPY backend/requirements.txt .`), add Redis caching, enforce RBAC on routes, add rate limiting, and add Jest/Playwright UI tests."*
- **Detailed Explanation**:
  Separating **Phase A (Quick code cleanups)** from **Phase B (Cloud scaling)** shows architectural foresight without overclaiming what is currently built.
- **Repository Evidence**:
  - Existing ready connectors: `ml/data_collection/api_connectors.py` (`OpenMeteoMarineConnector`, `GDELTNewsConnector`, `WorldBankCommodityConnector`)
  - Phase 3 inference layer already tested: `ml/inference/*.py`
  - Unused frontend dependency ready to wire: `react-leaflet` in `frontend/package.json`
- **Follow-Up Questions**:
  1. *How would you handle 10,000 concurrent prediction requests?* -> Run multiple Uvicorn/Gunicorn workers behind NGINX/AWS ALB, cache repeated route/weather lookups in Redis, and offload batch predictions to Celery/RabbitMQ workers.
  2. *How would you detect model drift over time?* -> Log prediction probabilities and actual arrival delays in PostgreSQL, then track PSI (Population Stability Index) or rolling ROC-AUC weekly to trigger retraining.
  3. *How would you secure the `/auth` and prediction APIs in production?* -> Restrict `CORSMiddleware` to the Vercel frontend domain, remove the demo fallback in `get_current_user`, and require `Depends(get_current_user)` with role checks on write/admin endpoints.
- **Important Keywords**: `Horizontal Scaling`, `Model Drift (PSI)`, `pgvector`, `Alembic Migrations`, `Celery Async Queue`, `Redis Caching`.
- **Common Mistakes**:
  - Suggesting vague buzzwords like "add blockchain and quantum AI" instead of concrete upgrades tied to your actual files.

---

### Q15. What did you learn from this project, and how will this experience help you in our company?
**Priority**: `Medium Priority`

- **Interview-Ready Answer**:
  > *"Building GSCRP taught me that real software engineering is much more than training a model in a notebook. I learned how to prevent temporal data leakage in time-series pipelines, how to wrap ML models inside type-safe FastAPI microservices with Pydantic and SQLAlchemy, how to debug full-stack integration issues across Python and TypeScript, and how to automate builds with Pytest and GitHub Actions CI. In your company, this experience means I can contribute quickly across backend APIs, data/ML integration, automated testing, and debugging deployment pipelines without needing hand-holding on how frontend, backend, and databases connect."*
- **Detailed Explanation**:
  Tie your technical takeaways directly to fresher job readiness: writing clean modular code, reading stack traces (`ResponseValidationError`, `EADDRINUSE`, `aiosqlite`, `.gitignore`), writing tests, and communicating technical trade-offs honestly.
- **Repository Evidence**:
  - Modular separation across `ml/`, `backend/`, `frontend/`, `tests/`, `.github/workflows/ci.yml`.
- **Follow-Up Questions**:
  1. *Are you more comfortable in Backend, Frontend, or ML?* -> Answer honestly based on your strength, while emphasizing full-stack awareness (e.g., *"My primary interest is Backend & AI/ML engineering with FastAPI and Python, and I'm comfortable building React/Next.js interfaces to consume those APIs."*).
  2. *How do you debug an error when the frontend says "Unable to process query"?* -> Check browser Network tab (status code 422 vs 500) $\rightarrow$ inspect FastAPI terminal traceback $\rightarrow$ verify Pydantic input/output schemas $\rightarrow$ write a regression test in Pytest.
- **Important Keywords**: `Full-Stack Integration`, `Root-Cause Debugging`, `Production Mindset`, `Automated Testing`.
- **Common Mistakes**:
  - Giving a generic HR answer like "I learned teamwork and hard work" without naming specific technical lessons (data leakage, schema validation, CI/CD, API design).

---

## Task 4: Additional Technical Interview Preparation

### 4.1 30-Second Project Introduction
> *"Hi, I'm an MCA Integrated student, and my major project is the **Global Supply Chain Risk Predictor (GSCRP)**. It is a full-stack AI platform built with FastAPI, Next.js, SQLAlchemy, XGBoost, LightGBM, and SHAP. Instead of detecting shipping delays after they happen, it predicts shipment disruption risk before dispatch, explains the root causes with TreeSHAP values, evaluates supplier default risk using AHP and Logistic Regression, forecasts 30-day SKU demand, and lets managers run What-If disruption simulations—backed by 16 automated Pytest tests and GitHub Actions CI."*

### 4.2 60-Second Project Introduction
> *"My final-year major project is the **Global Supply Chain Risk Predictor (GSCRP)**, an end-to-end AI decision-support platform for supply chain risk management. Legacy ERP tools are reactive—they only show delays after a container is stuck or a warehouse runs out of stock. To solve this, I built a three-tier system: a **Next.js 14 + TypeScript** dashboard, a **FastAPI + SQLAlchemy** REST backend, and a **Python ML pipeline** trained on 50,000 multi-modal shipments using strict chronological train-validation-test splits to prevent data leakage.*
> *The platform predicts shipment disruptions using **XGBoost** (`72.57%` accuracy, `0.7488` ROC-AUC) and generates exact **TreeSHAP** explanations showing whether port congestion, weather, or distance drove the score. It also maps multi-tier supplier bottlenecks with **NetworkX betweenness centrality**, forecasts SKU demand with **Autoregressive LightGBM**, runs Monte Carlo What-If stress tests, and includes a grounded RAG Copilot with a 5-step multi-agent workflow."*

### 4.3 Detailed 2-Minute Project Explanation
> *"Global supply networks face frequent disruptions from port congestion, severe ocean weather, supplier insolvency, and geopolitical events. Traditional logistics systems only track these failures after the damage is done. I built the **Global Supply Chain Risk Predictor (GSCRP)** to provide proactive risk intelligence across four layers.*
>
> *First, in the **Data & ML Pipeline (`ml/` and `ml_pipeline/`)**, I ingested 7 supply chain domains—shipments, suppliers, warehouse demand, marine weather, port congestion, commodity fuel prices, and news—and engineered a 30-column feature store (`master_features_dataset.csv`). To eliminate temporal lookahead bias, I sorted records chronologically by `order_date`, split them 70/15/15, fitted preprocessing pipelines (`OneHotEncoder`, `StandardScaler`) strictly on training data, and used `shift(1).expanding().mean()` and backward `merge_asof` joins. Across 16 benchmarked models, **XGBoost** was selected as the tree champion for disruption classification (`0.7488` ROC-AUC) and delay regression (`0.746` days MAE), **Logistic Regression** achieved `0.9993` ROC-AUC for supplier default risk, **Autoregressive LightGBM** cut SKU demand forecast MAE by `20.3%` (`3.72` vs `4.67` naive), and **Isolation Forest** flagged `3%` anomalies.*
>
> *Second, in the **Backend Layer (`backend/`)**, FastAPI exposes versioned `/api/v1` endpoints validated with Pydantic v2. On startup, SQLAlchemy initializes 8 tables (`users`, `suppliers`, `shipments`, `inventory_items`, `disruption_alerts`, `simulation_scenarios`, `external_signals`, `copilot_chat_logs`) in SQLite (or PostgreSQL via `DATABASE_URL`) and auto-seeds real records. Security uses `bcrypt` password hashing and `HS256` JWT tokens.*
>
> *Third, in the **Intelligence & Simulation Layer**, `DisruptionPredictionService` computes local **TreeSHAP** attributions, `SupplierScorer` applies **Analytic Hierarchy Process (AHP)** eigenvector weights, `suppliers.py` builds a **NetworkX** dependency graph to find bottleneck hubs via betweenness centrality, `DigitalTwinSimulator` simulates port closures, and `SupplyChainCopilot` retrieves enterprise SOP citations or orchestrates a 5-agent workflow.*
>
> *Finally, the **Frontend (`frontend/`)** connects to these APIs via an 8-tab Next.js 14 dashboard, verified end-to-end by 16 Pytest tests and GitHub Actions CI."*

### 4.4 Project Architecture Diagram

```mermaid
flowchart TB
    subgraph Frontend["Presentation Layer (Next.js 14 / React / TypeScript / Tailwind)"]
        UI["8-Tab Enterprise Dashboard (page.tsx)"]
        APIClient["Typed Fetch Client (src/lib/api.ts)"]
        UI --> APIClient
    end

    subgraph Backend["Application Layer (FastAPI / Pydantic / JWT)"]
        Main["FastAPI App + CORS + Lifespan (main.py)"]
        Router["API v1 Router (/api/v1/*)"]
        Auth["Auth & Bcrypt/JWT (security.py, auth.py)"]
        Main --> Router
        Router --> Auth
    end

    subgraph Services["ML, Graph, Simulation & RAG Services"]
        Disrupt["DisruptionPredictionService (XGBoost + TreeSHAP)"]
        SupScore["SupplierScorer (AHP Eigenvector) + NetworkX Graph"]
        InvFC["InventoryForecaster (Safety Stock, ROP, EOQ, LightGBM)"]
        Twin["DigitalTwinSimulator (Monte Carlo Impact)"]
        Copilot["SupplyChainCopilot + MultiAgentSupervisor (5 Agents)"]
    end

    subgraph Data["Persistence & Offline ML Artifacts"]
        DB[("SQLAlchemy DB: SQLite (gscrp.db) / PostgreSQL")]
        Artifacts[("Serialized .joblib Bundles (artifacts/ & ml/saved_models/)")]
        CSV[("Cleaned CSVs & 50K Master Feature Store")]
    end

    APIClient <-->|"HTTP JSON REST"| Main
    Router --> Services
    Services --> DB
    Services --> Artifacts
    CSV -->|"Seed on Startup & Offline Training"| DB
    CSV -->|"Chronological Training"| Artifacts
```

### 4.5 Step-by-Step Project Execution Flowchart

```
[1. Offline ML Pipeline]
  download_datasets.py / dataset_builder.py
        │
        ▼
  clean_*.py + feature_engineering.py (sort by order_date, shift(1), backward merge_asof)
        │
        ▼
  train_*.py + shap_analysis.py (70/15/15 chronological split) ──► Save .joblib bundles & CSV reports

[2. Runtime Backend Startup: uvicorn backend.app.main:app]
  Load .env & normalize DATABASE_URL (sqlite+aiosqlite -> sqlite)
        │
        ▼
  lifespan(): Base.metadata.create_all(engine) ──► seed_database() populates 8 tables if empty
        │
        ▼
  Initialize Singletons (disruption_service, supplier_scorer, inventory_forecaster, digital_twin, copilot)

[3. Live User Request Flow: Next.js http://localhost:3000]
  User opens dashboard ──► Promise.all() loads KPIs, alerts, suppliers, graph, inventory, weather, news
        │
        ├──► Submit Shipment Form ──► POST /api/v1/shipments/predict
        │         └──► Pydantic validates ──► Preprocessor + XGBoost + TreeSHAP ──► Save Shipment ──► Return JSON
        │
        ├──► Run Digital Twin ──► POST /api/v1/simulation/what-if
        │         └──► DigitalTwinSimulator computes delays, stockouts, USD at risk ──► Save SimulationScenario
        │
        └──► Ask AI Copilot ──► POST /api/v1/copilot/chat
                  ├──► Analysis/Recommend keywords? ──► MultiAgentSupervisor (5 agents + live ML)
                  └──► Otherwise ──► Keyword SOP Retrieval ──► Log CopilotChatLog ──► Return Citations + Actions
```

### 4.6 Complete Technology Stack & Justification

| Layer | Technology / Library | Why Chosen | Alternative Considered |
|---|---|---|---|
| **Backend API** | FastAPI + Uvicorn | Async-ready, automatic Swagger UI (`/docs`), native Pydantic v2 validation | Flask (manual schema validation), Django (heavier ORM/template coupling) |
| **Validation** | Pydantic v2 (`BaseModel`, `BaseSettings`) | Enforces min/max bounds (`ge`, `le`, `gt`) and response schemas automatically | Manual `if/else` dictionary checks |
| **Database & ORM** | SQLAlchemy 2.0 + SQLite (`gscrp.db`) | Zero-cost local setup with seamless PostgreSQL switch via `DATABASE_URL` | Raw `sqlite3` (no ORM portability), MongoDB (we have tabular numeric records) |
| **Security** | `pyjwt`, `bcrypt`, `HTTPBearer` | Standard stateless HS256 JWT + salted bcrypt password hashing | Plain SHA-256 (unsafe for passwords), session cookies |
| **Frontend** | Next.js 14, React 18, TypeScript, Tailwind CSS | Component modularity, static build optimization, compile-time type safety | Plain HTML/JS (`dashboard.html` baseline), Angular (steeper boilerplate) |
| **ML Modeling** | Scikit-learn, XGBoost, LightGBM | Best accuracy/speed on tabular logistics datasets; built-in `ColumnTransformer` | PyTorch/TensorFlow MLP (overfits small/medium tabular data, slower inference) |
| **Explainability** | SHAP (`TreeExplainer`) | Exact Shapley values in $O(TLD^2)$ time; deterministic local attributions | LIME (random sampling instability), Permutation Importance (global only) |
| **Graph Analytics** | NetworkX (`DiGraph`, `betweenness_centrality`) | Fast in-memory directed supply network modeling and bottleneck scoring | Neo4j (requires separate DB server/JVM) |
| **Visualization** | Matplotlib / Seaborn (ML notebooks), Lucide Icons (UI), Plotly/Leaflet (HTML baseline) | 300 DPI publication charts in `ml/figures/` and clean dark-mode React UI | Tableau / Power BI (paid proprietary licenses) |
| **Testing & DevOps** | Pytest, `httpx`/`TestClient`, Docker, GitHub Actions | Automated 16-test regression checks and CI builds on every push | Manual Postman clicking |

### 4.7 File-by-File Explanation of the Repository

#### Root Configuration, Docker & Documentation
- `.env.example` / `.env`: Environment variable templates (`DATABASE_URL`, `JWT_SECRET`, `NEXT_PUBLIC_API_URL`, placeholder LLM keys). `.env` is gitignored.
- `.gitignore`: Ignores `.env`, `*.db`, `node_modules/`, `.next/`, `*.tsbuildinfo`, and root `/build/`, `/dist/`, `/lib/`.
- `.vscode/settings.json`: Configures VS Code Python interpreter/env injection.
- `.github/workflows/ci.yml`: GitHub Actions CI running `backend-tests` (Python 3.11 + `pytest`) and `frontend-build` (Node 20 + `npm install` + `next build`).
- `docker-compose.yml`, `backend/Dockerfile`, `frontend/Dockerfile`: Container definitions for backend (`8000`) and frontend (`3000`). *(Limitation: `backend/Dockerfile` writes `COPY requirements.txt .` while the file is at `backend/requirements.txt`.)*
- `README.md`, `READMEPHASE2&3.md`, `COMPLETE_SETUP_GUIDE.md`, `SETUP_GUIDE.md`, `USER_MANUAL.md`, `PRESENTATION_PITCH.md`: Project overview, phase instructions, setup guides, user manual, and viva pitch.

#### Backend (`backend/`)
- `backend/requirements.txt`: Python dependencies (`fastapi`, `uvicorn`, `sqlalchemy`, `pyjwt`, `bcrypt`, `networkx`, `scikit-learn`, `xgboost`, `lightgbm`, `shap`, `pandas`, `numpy`, `httpx`, `pytest`).
- `backend/app/main.py`: FastAPI initialization, `lifespan` DB creation/seeding, static mount, CORS middleware, `/health`, `/dashboard`, and `/` redirect to `/docs`.
- `backend/app/core/config.py`: `Settings` (`BaseSettings`) for app name, port, CORS origins, model paths, and `.env` loading.
- `backend/app/core/security.py`: `hash_password`, `verify_password`, `create_access_token`, `decode_access_token`, `get_current_user` (with demo fallback).
- `backend/app/db/database.py`: Creates SQLAlchemy `engine` (normalizing `sqlite+aiosqlite://` to `sqlite://`), `SessionLocal`, `Base`, and `get_db()` generator.
- `backend/app/db/models.py`: 8 ORM models (`User`, `Supplier`, `Shipment`, `InventoryItem`, `DisruptionAlert`, `SimulationScenario`, `ExternalSignal`, `CopilotChatLog`).
- `backend/app/db/seed_data.py`: `seed_database()` populates initial admin user, 100 suppliers, 150 shipments, 4 SKUs, 3 alerts, and 3 signals from Phase 2 CSVs.
- `backend/app/api/v1/router.py`: Registers all 8 endpoint routers under `/api/v1`.
- `backend/app/api/v1/endpoints/auth.py`: `/auth/login`, `/auth/register`, `/auth/me`.
- `backend/app/api/v1/endpoints/analytics.py`: `/analytics/executive-summary`, `/analytics/alerts`, `/analytics/alerts/{id}/resolve`.
- `backend/app/api/v1/endpoints/shipments.py`: `/shipments/` (DB query), `/shipments/predict`, `/shipments/batch-predict`, `/shipments/samples`.
- `backend/app/api/v1/endpoints/suppliers.py`: `/suppliers/`, `/suppliers/evaluate`, `/suppliers/list`, `/suppliers/graph` (`NetworkX` betweenness centrality).
- `backend/app/api/v1/endpoints/inventory.py`: `/inventory/`, `/inventory/forecast`, `/inventory/critical-skus`.
- `backend/app/api/v1/endpoints/simulation.py`: `/simulation/what-if` (persists to DB), `/simulation/scenarios`, `/simulation/preset-scenarios`.
- `backend/app/api/v1/endpoints/signals.py`: `/signals/weather-corridors`, `/signals/geopolitical-news`.
- `backend/app/api/v1/endpoints/copilot.py`: `/copilot/chat` (invokes `copilot_service`, saves to `CopilotChatLog`).
- `backend/app/schemas/*.py`: Pydantic request/response models (`copilot.py`, `inventory.py`, `shipments.py`, `signals.py`, `simulation.py`, `suppliers.py`).
- `backend/app/ml_engine/disruption_service.py`: Loads `backend/app/ml_engine/artifacts/disruption_model.joblib`, predicts probability + Wilson CI + TreeSHAP top 6 risk drivers.
- `backend/app/ml_engine/supplier_scorer.py`: `SupplierScorer` with AHP pairwise matrix eigenvector weights and ML fallback.
- `backend/app/ml_engine/inventory_forecaster.py`: `InventoryForecaster` projecting 30-day trajectories, 95% bounds, Safety Stock, ROP, and Wilson EOQ.
- `backend/app/ml_engine/digital_twin.py`: `DigitalTwinSimulator` estimating delayed shipments, stockouts, revenue at risk, extra freight cost, and mitigations.
- `backend/app/ml_engine/signals_service.py`: Curated maritime weather corridor & GDELT news records.
- `backend/app/rag/copilot_service.py`: `SupplyChainCopilot` (SOP keyword retrieval) + `MultiAgentSupervisor` (5-agent workflow calling `disruption_service.predict`).
- `backend/app/static/dashboard.html`: Phase 1 standalone HTML/Tailwind/Plotly/Leaflet fallback UI served at `/dashboard`.

#### Frontend (`frontend/`)
- `frontend/package.json` & `package-lock.json`: Node dependencies (`next`, `react`, `lucide-react`, `leaflet`, `react-leaflet`, `typescript`, `tailwindcss`).
- `frontend/next.config.js`, `tsconfig.json`, `tailwind.config.ts`, `postcss.config.js`, `next-env.d.ts`: Next.js build and compiler configs (`eslint.ignoreDuringBuilds: true`, `typescript.ignoreBuildErrors: false`).
- `frontend/src/types/index.ts`: TypeScript interfaces for shipments, SHAP contributions, suppliers, graph nodes/edges, inventory, weather, news, simulations, and copilot responses.
- `frontend/src/lib/api.ts`: Async `fetch` wrapper functions for all `/api/v1/*` endpoints.
- `frontend/src/app/layout.tsx` & `globals.css`: Dark theme layout (`#0B0F19`) and Tailwind base styles.
- `frontend/src/app/page.tsx`: Main 8-tab dashboard client component managing React state, forms, search filter, SHAP bar rendering, Digital Twin inputs, and Copilot chat UI.

#### Offline ML Pipeline (`ml/` and `ml_pipeline/`)
- `ml_pipeline/src/dataset_builder.py` & `train_disruption_model.py`: Phase 1 50K DataCo-modeled generator and XGBoost+TreeSHAP trainer producing `backend/app/ml_engine/artifacts/disruption_model.joblib`.
- `ml/data_collection/source_registry.py`: Metadata catalog for supply chain domains.
- `ml/data_collection/api_connectors.py`: `BaseConnector` (exponential backoff retries) + `OpenMeteoMarineConnector`, `GDELTNewsConnector`, `WorldBankCommodityConnector`.
- `ml/data_collection/download_datasets.py`: Builds/ingests 7 raw CSVs into `ml/datasets/raw/` and writes SHA-256 checksums + counts into `ml/datasets/metadata/*.json`.
- `ml/preprocessing/clean_*.py`: Cleans shipments, suppliers, inventory, weather, and market datasets into `ml/datasets/processed/`.
- `ml/preprocessing/feature_engineering.py`: Combines cleaned domains into `master_features_dataset.csv` (50,000 rows × 30 cols) with `shift(1)` causal rolling delay rates and backward `merge_asof`.
- `ml/notebooks/*.ipynb`, `create_notebooks.py`, `generate_eda_visualizations.py`: 5 EDA notebooks + 8 300-DPI PNG charts in `ml/figures/`.
- `ml/training/train_*.py`: Trains and benchmarks 5 disruption classifiers, 5 delay regressors, 3 supplier classifiers, 3 demand forecasters, and Isolation Forest (`ml/saved_models/`).
- `ml/explainability/shap_analysis.py`: Generates `shap_global_feature_importance.png` and `shap_local_waterfall_example.png`, and saves explainer into `champion_disruption_model.joblib`.
- `ml/evaluation/compare_models.py`: Aggregates per-task CSVs into `ml/reports/model_comparison.csv`.
- `ml/inference/*.py`: Modular Phase 3 inference classes (`DisruptionPredictor`, `DelayPredictor`, `SupplierRiskPredictor`, `DemandForecaster`, `AnomalyDetector`).
- `ml/reports/*`: Benchmark CSVs/JSONs, `model_card.md`, `model_evaluation_report.md`, `phase2_final_report.md`, `phase3_dataset_readiness.md`, `feature_dictionary.md`, `data_quality_report.md`, `target_variable_feasibility.md`, `dataset_source_registry.md`.

#### Automated Tests (`tests/`)
- `tests/test_api_endpoints.py`: 10 FastAPI integration tests.
- `tests/test_phase3_ml_models.py`: 6 Phase 3 ML model inference tests.

---

### 4.8 Important Functions, Classes, and Algorithms

1. **`DisruptionPredictionService.predict(input_dict)`** (`backend/app/ml_engine/disruption_service.py`)
   - **Algorithm**: `XGBClassifier` + `shap.TreeExplainer`.
   - **How it works**: Aligns columns to `preprocessor.feature_names_in_`, scales/one-hot encodes input, predicts delay probability (`predict_proba[:, 1]`), extracts positive-class Shapley values, sorts top 6 drivers by `abs(attribution)`, and assigns severity tier + Wilson-style `[proba - 0.06, proba + 0.06]` interval.
2. **`SupplierScorer.evaluate(...)`** (`backend/app/ml_engine/supplier_scorer.py`)
   - **Algorithm**: **Analytic Hierarchy Process (AHP)** via eigenvalue decomposition (`np.linalg.eig(self.ahp_matrix)`).
   - **How it works**: Computes the normalized principal eigenvector for 4 criteria (`operational_otif`, `quality_defects`, `financial_health`, `lead_time_stability`), converts raw metrics into 0–100 risk scores, applies a `1.25x` penalty if `single_source_criticality=True`, and produces category + mitigation advice.
3. **`get_supplier_dependency_graph()`** (`backend/app/api/v1/endpoints/suppliers.py`)
   - **Algorithm**: **Directed Graph & Betweenness Centrality** (`nx.DiGraph`, `nx.betweenness_centrality(G)`).
   - **How it works**: Models Tier-2 $\rightarrow$ Tier-1 $\rightarrow$ Hub $\rightarrow$ Plant edges weighted by annual USD spend, then ranks the top 2 structural bottleneck nodes.
4. **`InventoryForecaster.forecast(...)`** (`backend/app/ml_engine/inventory_forecaster.py`) and **`DemandForecaster.forecast_demand(...)`** (`ml/inference/demand_forecaster.py`)
   - **Algorithms**: Autoregressive `LGBMRegressor` + Inventory Optimization (**Safety Stock**, **ROP**, **Wilson EOQ**).
   - **Formulas**:
     - Safety Stock: $\lceil 1.65 \times \sqrt{\text{LeadTime}} \times \sigma_{\text{daily}} \rceil$
     - ROP: $\lceil (\text{LeadTime} \times \text{AvgDemand}) + \text{SafetyStock} \rceil$
     - EOQ: $\lceil \sqrt{\frac{2 \times (\text{AvgDemand} \times 365) \times 75}{12}} \rceil$
5. **`DigitalTwinSimulator.run_simulation(...)`** (`backend/app/ml_engine/digital_twin.py`)
   - **Algorithm**: Parameterized scenario impact equations (`delayed_shipments = nodes * duration * 18.5 * capacity_factor`, `revenue_at_risk = delayed * 42500 * 0.12`, `critical_stockouts = round(delayed * 0.18)`).
6. **`MultiAgentSupervisor.run_multi_agent_workflow(query)`** (`backend/app/rag/copilot_service.py`)
   - **Pattern**: Sequential 5-agent pipeline: `_monitoring_agent` $\rightarrow$ `_news_intelligence_agent` $\rightarrow$ `_prediction_agent` (calls `disruption_service.predict`) $\rightarrow$ `_impact_analysis_agent` $\rightarrow$ `_recommendation_agent`.
7. **`build_master_features()`** (`ml/preprocessing/feature_engineering.py`)
   - **Technique**: Strict causal time-series feature engineering using `shift(1).expanding(min_periods=20).mean()` and `pd.merge_asof(..., direction='backward')`.
8. **`train_anomaly_detectors()`** (`ml/training/train_anomaly_detection.py`)
   - **Algorithm**: `IsolationForest(n_estimators=150, contamination=0.03)` on 6 standardized logistics features (`StandardScaler`), identifying 1,500 anomalies out of 50,000 records.

---

### 4.9 25 Additional Project-Specific Technical Questions

1. `[Very High]` **Why did you sort by `order_date` before splitting train/val/test in `train_disruption.py`?** -> To prevent temporal data leakage; random splitting leaks future congestion/seasonal patterns into training.
2. `[Very High]` **How does `ColumnTransformer` prevent leakage during preprocessing?** -> `fit_transform(X_train)` learns means, standard deviations, and one-hot categories *only* from `X_train`, then `transform()` applies those exact parameters to validation/test sets.
3. `[Very High]` **In `train_disruption.py`, Logistic Regression had `ROC-AUC = 0.7492` vs XGBoost `0.7488`. Why choose XGBoost?** -> Because XGBoost achieved higher accuracy (`72.57%` vs `66.51%`) and precision (`59.38%` vs `47.59%`), won the composite score (`0.40*ROC + 0.35*F1 + 0.25*Acc`), and supports exact `TreeExplainer`.
4. `[High]` **What happens in `OneHotEncoder(handle_unknown='ignore')` if an unseen region arrives at inference?** -> Instead of throwing a `ValueError`, it encodes unknown categories as an all-zero vector safely.
5. `[Very High]` **Why is Precision vs Recall a trade-off in `disruption_model_comparison.csv`?** -> Logistic Regression used `class_weight='balanced'`, giving `74.73%` recall (catches more delays) at `47.59%` precision (more false alarms), whereas XGBoost gives `59.38%` precision (fewer false alarms) at `37.69%` recall.
6. `[High]` **What does `shap_values = self.explainer.shap_values(X_trans)` return, and why check `isinstance(shap_values, list)` and `len(shape) == 3`?** -> Different SHAP/XGBoost versions return either a list of arrays per class, a 3D array `(samples, features, classes)`, or a 2D array `(samples, features)`; handling all three makes inference version-safe.
7. `[High]` **How did you handle imbalanced classes in supplier risk training?** -> `train_test_split(..., stratify=y)` preserves the exact default class ratio in both 80% train and 20% test splits.
8. `[High]` **Why does `train_demand_forecast.py` shift by 1 before `.rolling(7).mean()`?** -> `sku_df['daily_demand_units'].shift(1).rolling(7).mean()` ensures day $t$'s rolling average only uses days $t-7$ through $t-1$, preventing target leakage from day $t$.
9. `[High]` **How does `DemandForecaster` forecast multiple days into the future?** -> Autoregressively: it predicts day $t+1$, appends that prediction to `history`, recalculates `lag_1`, `lag_7`, `rolling_mean_7`, and predicts day $t+2$.
10. `[Medium]` **Why did you clip predicted delay days in `train_delay_regression.py` (`np.clip(y_pred, 0, 30)`)?** -> Negative delay days are physically meaningless for fulfillment overrun, and clipping at 30 prevents extreme linear extrapolation outliers.
11. `[High]` **Explain how `BaseConnector.fetch_with_retry` handles API failures.** -> In `ml/data_collection/api_connectors.py`, it uses `requests.Session()`, retries up to `max_retries=3` times, and doubles `delay` (`1s -> 2s -> 4s`, exponential backoff) on HTTP `429` rate limits or timeouts.
12. `[Medium]` **How do you guarantee raw dataset integrity in Phase 2?** -> `download_datasets.py` writes immutable raw CSVs to `ml/datasets/raw/`, computes `SHA-256` checksums in 64KB chunks, and logs row/column counts and missing values to `ml/datasets/metadata/*.json`.
13. `[Very High]` **How does FastAPI dependency injection work in `get_db()`?** -> `get_db()` is a generator yielding a `SessionLocal()` inside `try...finally: db.close()`. FastAPI injects it via `db: Session = Depends(get_db)` and guarantees connection cleanup even if an exception occurs.
14. `[High]` **Why did you store `affected_nodes` and `results_json` as `JSON` columns in SQLAlchemy?** -> Lists of variable length (like node names or simulation dictionaries) map cleanly without extra join tables in SQLite/PostgreSQL.
15. `[Medium]` **What is `pool_pre_ping=True` in `create_engine`?** -> It tests database connections before reusing them from the pool, preventing stale connection crashes after database timeouts.
16. `[High]` **Why does `frontend/src/app/page.tsx` have `'use client';` at line 1?** -> Next.js 14 App Router defaults components to Server Components; `useState`, `useEffect`, and click handlers require a Client Component (`'use client'`).
17. `[Medium]` **How does `loadDashboardData()` in `page.tsx` load 7 endpoints quickly?** -> It uses `Promise.all([...])` to dispatch all 7 HTTP requests concurrently instead of waiting one by one, with `.catch()` per call so one failed endpoint doesn't break the whole page.
18. `[High]` **How does `backend/app/main.py` enable Next.js (`localhost:3000`) to call FastAPI (`localhost:8000`)?** -> By attaching `CORSMiddleware` so browsers don't block cross-origin requests across different ports.
19. `[Medium]` **What is `StandardScaler` doing, and do tree models actually need it?** -> `StandardScaler` transforms features to mean 0 and unit variance. Logistic Regression and Isolation Forest *need* it so large features (like `distance_km` up to 22,000) don't dominate small ones (`order_profit_ratio`); tree models don't strictly need scaling, but sharing one `ColumnTransformer` keeps benchmarking fair.
20. `[High]` **In `IsolationForest`, what does `predict()` return (`-1` vs `1`)?** -> `-1` means outlier/anomaly and `1` means normal inlier; `train_anomaly_detection.py` maps `-1 -> 1` and `1 -> 0` for reporting.
21. `[Medium]` **Why use `matplotlib.use('Agg')` in `shap_analysis.py`?** -> It selects a non-interactive headless backend so charts render to PNG files (`300 dpi`) inside servers/CI without needing a GUI window.
22. `[Medium]` **Why does `frontend/next.config.js` set `typescript.ignoreBuildErrors: false`?** -> To ensure `next build` fails immediately in CI if any TypeScript type mismatch exists.
23. `[Medium]` **What is `Consistency Ratio (CR)` in AHP (`supplier_scorer.py`)?** -> It verifies that pairwise judgments in the AHP matrix aren't contradictory (e.g., A > B > C > A); a CR `< 0.10` confirms logical weight consistency.
24. `[High]` **Why does `disruption_service.py` align columns using `self.preprocessor.feature_names_in_`?** -> So extra fields in `ShipmentPredictionRequest` (like `customer_country`) or unordered dict keys don't crash `ColumnTransformer.transform(df)`.
25. `[Medium]` **What is the difference between `/api/v1/shipments/` (GET) and `/api/v1/shipments/predict` (POST)?** -> `GET /` queries persisted `Shipment` rows from the DB with optional `risk_level` and `shipping_mode` filters plus pagination (`limit`, `offset`); `POST /predict` runs live ML + SHAP inference and saves the new record.

---

### 4.10 10 Tricky Cross-Questions from Experienced Interviewers

1. **Q: "Your `README.md` says PostgreSQL + pgvector + LangGraph + SimPy + Leaflet, but I don't see `langgraph`, `pgvector`, `simpy`, or Leaflet components in `page.tsx`. Why?"**
   - *A*: *"That was our target full-platform blueprint in Phase 1. To make the working major project 100% free, fast, and runnable offline without paid keys or heavy servers, I implemented local SQLite (with PostgreSQL support in `database.py`), a custom 5-agent Python supervisor (`MultiAgentSupervisor`), a NumPy scenario engine (`DigitalTwinSimulator`), and placed the Leaflet map in `backend/app/static/dashboard.html` while keeping `react-leaflet` queued for the Next.js UI."*
2. **Q: "In `backend/app/ml_engine/supplier_scorer.py`, you try loading `champion_supplier_risk_model.joblib`, then wrap `preproc = self.ml_bundle['preprocessor']` in `try/except`. Does that `try` actually succeed?"**
   - *A*: *"Great catch—actually, in `train_supplier_risk.py`, the saved keys are `'scaler'` and `'features'`, not `'preprocessor'`, so `supplier_scorer.py` hits the `except` fallback (`composite_score / 100.0`) while AHP runs normally. Meanwhile, `ml/inference/supplier_risk_predictor.py` loads `'scaler'` and `'features'` directly and passes Pytest. Unifying the backend service to call `SupplierRiskPredictor` directly is an easy immediate refactor."*
3. **Q: "How is `inventory_forecaster.py` in `backend/` different from `DemandForecaster` in `ml/inference/`?"**
   - *A*: *"In `ml/inference/demand_forecaster.py`, the feature names (`lag_1`, `rolling_mean_7`) match `champion_demand_forecaster.joblib` exactly and pass `test_demand_forecaster`. In `backend/app/ml_engine/inventory_forecaster.py`, the wrapper additionally computes Safety Stock, ROP, and Wilson EOQ, and falls back to weekday seasonality (`1.22`/`0.94`) because of slightly different lag key names (`demand_lag_1`). Aligning those 4 key names in `inventory_forecaster.py` eliminates the fallback."*
4. **Q: "Look at `security.py` line 40: if someone sends NO Authorization header, `get_current_user` returns a demo user instead of 401! Isn't that an authentication bypass?"**
   - *A*: *"Yes, if deployed to production as-is! I designed `HTTPBearer(auto_error=False)` intentionally for frictionless college/recruiter evaluation without a mandatory login screen, while invalid tokens *do* trigger HTTP `401`. For production, changing that to `auto_error=True` or raising `401` when `not credentials` locks it down immediately."*
5. **Q: "If `XGBoost` only has `37.69%` recall on `shipment_disrupted`, aren't you missing 62% of late shipments?"**
   - *A*: *"At the default `0.50` probability threshold, yes—it misses 1,455 out of 2,335 late shipments (`FN=1455, TP=880`) in favor of `59.38%` precision. In supply chain operations, lowering the classification threshold from `0.50` to `0.35` or using the Logistic Regression baseline (`74.73%` recall) catches far more delays when missing a disruption is costlier than a false alarm."*
6. **Q: "Look at `feature_engineering.py` line 56: `.fillna(shipments['shipment_disrupted'].mean())` — isn't taking the whole dataset's mean for the first 20 rows a tiny data leakage?"**
   - *A*: *"Yes, technically those first 20 cold-start rows per region use the full-series mean fallback. Filling cold-start rows with the training-split mean (or `0.28` global prior) makes it 100% leak-free even for the first 20 rows."*
7. **Q: "Why does `master_features_dataset.csv` randomly sample suppliers (`suppliers.sample(..., replace=True)`) onto shipments?"**
   - *A*: *"Because public DataCo shipment logs don't include a separate vendor financial/OTIF table, so `feature_engineering.py` links supplier reliability features reproducibly (`np.random.seed(42)`) across the 50,000 rows to model multi-domain interactions."*
8. **Q: "Your `User` model has `email`, `hashed_password`, `role`—can any user register themselves as `role='Admin'` via `/auth/register`?"**
   - *A*: *"Currently `UserRegister` accepts `role: str = 'LogisticsManager'` from the payload without an allowlist check, so that's a classic privilege-escalation gap I would fix in production by hardcoding the registration role to `'Viewer'` or `'LogisticsManager'` and letting only Admins promote roles."*
9. **Q: "If I run `docker compose up --build` right now, would `backend/Dockerfile` succeed?"**
   - *A*: *"Because `docker-compose.yml` uses `context: .` while `backend/Dockerfile` has `COPY requirements.txt .`, Docker would fail unless updated to `COPY backend/requirements.txt .`. Catching that before cloud deployment is on my checklist."*
10. **Q: "Your `COPILOT_CHAT_LOGS` table stores chat history, and `shipments` stores predictions, but `models.py` has no `ForeignKey` links. How do you know which user ran which prediction?"**
    - *A*: *"Right now the endpoints don't enforce user ownership on shipment predictions or simulation runs. Adding a nullable `user_id = Column(String(36), ForeignKey('users.id'))` column will tie audit logs directly to the logged-in JWT user."*

---

### 4.11 10 Code-Based & Output-Based Questions from Actual Source Code

1. **Question**: Look at `backend/app/db/database.py`:
   ```python
   DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./gscrp.db")
   if DATABASE_URL.startswith("sqlite+aiosqlite://"):
       DATABASE_URL = DATABASE_URL.replace("sqlite+aiosqlite://", "sqlite://", 1)
   ```
   What happens if `DATABASE_URL` is `"sqlite+aiosqlite:///./supply_chain.db"`?
   - **Answer**: It normalizes once (`count=1`) to `"sqlite:///./supply_chain.db"`, allowing synchronous `create_engine` to connect with Python's built-in `sqlite3` module without needing `aiosqlite`.

2. **Question**: Look at `backend/app/ml_engine/disruption_service.py`:
   ```python
   ci_margin = 0.06
   ci_lower = max(0.0, float(np.round(proba - ci_margin, 3)))
   ci_upper = min(1.0, float(np.round(proba + ci_margin, 3)))
   ```
   If `proba = 0.97`, what is `confidence_interval`?
   - **Answer**: `[0.91, 1.0]` (`0.97 + 0.06 = 1.03`, capped by `min(1.0, ...)`).

3. **Question**: Look at `backend/app/rag/copilot_service.py`:
   ```python
   if any(term in query_lower for term in ["agent", "swarm", "workflow", "analyze", "evaluate", "investigate", "recommend"]):
       swarm_res = self.swarm.run_multi_agent_workflow(query)
   ```
   Which execution path runs for `"What should we do about Rotterdam congestion?"` vs `"Evaluate Rotterdam congestion risks"`?
   - **Answer**: The first has none of the 7 swarm keywords, so it runs standard keyword SOP retrieval (`Port of Rotterdam Disruption Escalation Playbook`, `Relevance: 0.90`). The second contains `"evaluate"`, so it triggers the 5-agent `MultiAgentSupervisor` workflow.

4. **Question**: Look at `ml/training/train_disruption.py`:
   ```python
   X_train, y_train = X.iloc[:train_end], y.iloc[:train_end]
   X_val, y_val = X.iloc[train_end:val_end], y.iloc[train_end:val_end]
   X_test, y_test = X.iloc[val_end:], y.iloc[val_end:]
   ```
   With 50,000 rows (`train_end = 35000`, `val_end = 42500`), how many rows are in `X_train`, `X_val`, and `X_test`?
   - **Answer**: `X_train` = 35,000 rows (`70%`), `X_val` = 7,500 rows (`15%`), `X_test` = 7,500 rows (`15%`), with zero overlap.

5. **Question**: Look at `backend/app/ml_engine/supplier_scorer.py`:
   ```python
   op_risk = np.clip((100.0 - otif_compliance_pct) * 2.0, 0.0, 100.0)
   ```
   If a supplier has `otif_compliance_pct = 40.0`, what is `op_risk`?
   - **Answer**: `(100 - 40) * 2 = 120.0`, clipped to `100.0`! Anything $\le 50\%$ OTIF hits maximum `100.0` operational risk.

6. **Question**: Look at `ml/training/train_anomaly_detection.py`:
   ```python
   df['iso_anomaly_flag'] = iso_forest.predict(X_scaled)
   df['iso_anomaly_flag'] = df['iso_anomaly_flag'].apply(lambda x: 1 if x == -1 else 0)
   ```
   Why remap `-1` to `1`?
   - **Answer**: Scikit-learn's `IsolationForest.predict()` outputs `-1` for anomalies and `1` for normal points; remapping converts it to a standard binary indicator (`1 = anomaly`, `0 = normal`) so `.sum()` counts total anomalies (`1500` out of `50000` = `3.0%`).

7. **Question**: Look at `ml/inference/demand_forecaster.py`:
   ```python
   if len(recent_history_units) < 14:
       recent_history_units = [35.0] * (14 - len(recent_history_units)) + recent_history_units
   ```
   What is the output length of `recent_history_units` if the caller passes `[20.0, 22.0, 25.0]`?
   - **Answer**: Length `14` — eleven `35.0` padding values prepended on the left (`[35.0, ..., 35.0, 20.0, 22.0, 25.0]`) so `history[-14]` never raises an `IndexError`.

8. **Question**: Look at `backend/app/api/v1/endpoints/shipments.py`:
   ```python
   avg_prob = total_prob / max(1, n)
   ```
   Why divide by `max(1, n)`?
   - **Answer**: Defensive programming to prevent `ZeroDivisionError` if an empty list `{"shipments": []}` is posted to `/batch-predict`.

9. **Question**: Look at `backend/app/ml_engine/digital_twin.py`:
   ```python
   delayed_shipments = int(n_disrupted * duration_days * 18.5 * (capacity_reduction_pct / 100.0))
   ```
   What is `delayed_shipments_count` when `disrupted_nodes = ["Port of Suez"]`, `duration_days = 10`, `capacity_reduction_pct = 80.0` (exact inputs from `test_digital_twin_what_if_simulation`)?
   - **Answer**: `1 * 10 * 18.5 * 0.80 = 148`, and `critical_stockouts = int(np.round(148 * 0.18)) = 27`.

10. **Question**: Look at `backend/app/core/security.py`:
    ```python
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    ```
    Why can't an attacker change `"role": "Viewer"` to `"role": "Admin"` inside the JWT on the client side?
    - **Answer**: Because HS256 appends an HMAC-SHA256 signature computed using `SECRET_KEY`; modifying the payload invalidates the signature, causing `jwt.decode` in `decode_access_token` to raise `PyJWTError` and return HTTP `401`.

---

### 4.12 5 Scenario-Based Questions with Answers

1. **Scenario**: *A client says the ML model flagged their shipment with 82% risk, and they refuse to pay \$5,000 for emergency air freight without proof. What do you show them using your system?*
   - **Answer**: I open the **Disruption Predictor** response (`top_risk_drivers` from TreeSHAP) and show the exact feature attributions—for example, `port_congestion_level_High` (`+0.14`) and `weather_hazard_index` (`+0.11`)—alongside the `95%` confidence interval and the grounded SOP citation from **AI Copilot**.
2. **Scenario**: *A new shipping mode `"Drone Express"` arrives in production that wasn't seen during training. Will your FastAPI endpoint crash?*
   - **Answer**: No. Our `ColumnTransformer` configures `OneHotEncoder(handle_unknown='ignore')`, so `"Drone Express"` safely maps to all-zero category columns without raising an error, while `disruption_service.py` aligns missing columns defensively.
3. **Scenario**: *Your company wants to switch from local SQLite to Supabase PostgreSQL tomorrow. How many code files do you need to rewrite?*
   - **Answer**: Zero Python application files need rewriting—just install `psycopg2-binary` (or `psycopg`) and update `DATABASE_URL` in `.env` to the Supabase PostgreSQL URI; SQLAlchemy handles the dialect switch automatically.
4. **Scenario**: *A warehouse holds 180 units of `SKU-MEM-3304`, safety stock is 250, and supplier lead time is 18 days. What does your platform do?*
   - **Answer**: `InventoryForecaster` flags `stockout_predicted = True`, computes the exact `stockout_date`, calculates a dynamic Reorder Point (`ROP`) and Wilson `EOQ`, and alerts the manager via `Executive Overview` / `Demand & Stockouts`.
5. **Scenario**: *Port of Rotterdam goes on strike for 7 days (`75%` capacity cut). How do you quantify business exposure before it ends?*
   - **Answer**: In the **Digital Twin Sandbox**, I run `/api/v1/simulation/what-if` with `["Port of Rotterdam Container Terminal"]`, `duration_days=7`, `capacity_reduction_pct=75`. It outputs estimated delayed shipments, critical stockouts, revenue at risk, extra freight cost, and SOP diversion steps, and saves the run to `simulation_scenarios`.

---

### 4.13 Important Git & GitHub Questions Related to Your Repository

1. **Q: How is your repository structured on GitHub, and how many commits does it have?**
   - It is hosted on `main` with **9 commits** progressing from initial Phase 1 architecture (`224e99a`) $\rightarrow$ Phase 2 data engineering (`f02e035`) $\rightarrow$ Phase 3 ML & SHAP (`991b257`) $\rightarrow$ Phases 4–8 full-stack integration (`2c2158e`) $\rightarrow$ documentation & CI/runtime bug fixes (`c7a69a4`, `deacb44`, `724866f`, `47f1224`, `06a550c`).
2. **Q: Tell me about a real Git / CI bug you fixed in this repo.**
   - In commit `06a550c`, `frontend-build` kept failing in GitHub Actions even though it built locally. Running `git check-ignore -v frontend/src/lib/api.ts` revealed that `.gitignore` had an unanchored `lib/` entry (for Python builds), which caused Git to skip `frontend/src/lib/api.ts` on push! Anchoring `/lib/` to the root and committing `frontend/src/lib/api.ts` turned GitHub Actions green (run `46593897431`).
3. **Q: Why is `.env` in `.gitignore` while `.env.example` is committed?**
   - `.env` holds local configuration and secrets (`JWT_SECRET`, API keys) that must never leak to GitHub, whereas `.env.example` gives collaborators a safe template of required keys.
4. **Q: What does your `.github/workflows/ci.yml` check automatically?**
   - On every `push` or `pull_request` to `main`, it runs two parallel Ubuntu jobs: `backend-tests` (Python 3.11, installs `backend/requirements.txt`, runs `python -m pytest tests/ -v`) and `frontend-build` (Node 20, installs `frontend` packages, runs `npm run build`).
5. **Q: What is the difference between `git commit` and `git push`, and what commit naming convention did you follow?**
   - `git commit` snapshots staged changes into the local `.git` repository; `git push origin main` uploads local commits to GitHub. I followed **Conventional Commits** (`feat(...)`, `fix(...)`, `docs:`).

---

### 4.14 Live Project Demonstration Script (3-Minute Interview Demo)

1. **Before Interview**: Start terminal 1 (`python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload`) and terminal 2 (`cd frontend && npm run dev`). Open `http://localhost:3000` and `http://localhost:8000/docs`.
2. **Step 1 — Executive Overview (`0:00–0:30`)**: Show KPI cards (`1,250` tracked shipments, `27.7%` disruption baseline, `92.4%` fleet OTIF), live threat banner, and weather/GDELT summary cards.
3. **Step 2 — Disruption Predictor + TreeSHAP (`0:30–1:15`)**: Open **Disruption Predictor**, keep `Standard Class`, `High` congestion, `7850 km`, `5.5` weather hazard, click **Execute Machine Learning Inference**. Point out probability, `95% CI`, and red/green **TreeSHAP** bars explaining *why*.
4. **Step 3 — Supplier Intelligence & Graph (`1:15–1:45`)**: Switch to **Supplier Intelligence**, show NetworkX bottleneck suppliers (`betweenness centrality`), systemic risk index, and search the supplier table.
5. **Step 4 — Demand & Digital Twin (`1:45–2:20`)**: Click **Demand & Stockouts** (switch SKUs to show ROP/EOQ and 30-day predictions), then run **Digital Twin Sandbox** (`14` days, `80%` capacity cut) to display delayed shipments and USD revenue at risk.
6. **Step 5 — AI Copilot & Swagger/Pytest (`2:20–3:00`)**: In **AI Copilot & Swarm**, run `"Analyze the impact of Rotterdam delays and recommend mitigation actions"` to show the 5-agent brief + cited SOPs, then briefly show `/docs` (Swagger UI) and `pytest` `16 passed`.

---

### 4.15 One-Page Last-Minute Revision Cheat Sheet

- **Project Goal**: Proactive supply chain risk prediction + Explainable AI (XAI) + Digital Twin + SOP Copilot.
- **Tech Stack**: FastAPI + Pydantic v2 + SQLAlchemy (SQLite/PostgreSQL) + Next.js 14 (TS/Tailwind) + XGBoost + LightGBM + Scikit-learn + SHAP + NetworkX + Pytest + GitHub Actions.
- **8 DB Tables (`models.py`)**: `users`, `suppliers`, `shipments`, `inventory_items`, `disruption_alerts`, `simulation_scenarios`, `external_signals`, `copilot_chat_logs` (UUID PKs, auto-seeded by `seed_data.py`).
- **8 API Groups (`/api/v1`)**: `/auth`, `/analytics`, `/shipments`, `/suppliers`, `/inventory`, `/simulation`, `/signals`, `/copilot`.
- **Key ML Benchmarks (`ml/reports/model_comparison.csv`)**:
  - *Disruption Clf*: **XGBoost** (`Acc 72.57%`, `Prec 59.38%`, `Rec 37.69%`, `ROC-AUC 0.7488`) vs Logistic Reg (`ROC-AUC 0.7492`, `Rec 74.73%`).
  - *Delay Reg*: **XGBoost Regressor** (`MAE 0.746 days`, `RMSE 1.178`, `R² 0.0819`).
  - *Supplier Default*: **Logistic Regression** (`ROC-AUC 0.9993`, `F1 0.9724`, `Acc 98%`).
  - *SKU Demand*: **Autoregressive LightGBM** (`MAE 3.72 units`, `-20.3%` vs Seasonal Naive `4.67`).
  - *Anomaly*: **Isolation Forest** (`3.0%` contamination = `1,500 / 50,000` anomalies).
- **Leakage Prevention**: Chronological sort by `order_date` $\rightarrow$ 70/15/15 split $\rightarrow$ `fit_transform` on Train only $\rightarrow$ `shift(1).expanding().mean()` + backward `merge_asof`.
- **Security**: `bcrypt` salted password hashes + `HS256` JWT + Pydantic bounds + `.env` ignored. *(Demo fallback enabled for local evaluation.)*
- **Testing**: `python -m pytest tests/ -v` $\rightarrow$ **16 / 16 passing** (`10` API + `6` ML). CI green on commit `06a550c`.
- **Honest Caveats to Remember**: No external OpenAI/Gemini API calls in code (local RAG + 5-agent Python supervisor); SQLite locally (`pgvector`/Redis/SimPy/LangGraph not wired); `disruption_service.py` uses Phase 1 `.joblib` while `ml/inference/` holds Phase 3 services.
