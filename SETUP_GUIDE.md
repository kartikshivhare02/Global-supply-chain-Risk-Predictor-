# 🌐 Global Supply Chain Risk Predictor (GSCRP)
## Complete Zero-Cost Local & Production Setup Guide

> **100% Free & Open-Source**: This platform runs entirely locally without requiring paid API keys, commercial cloud databases, or subscription services. It includes local database persistence, trained production machine learning models, an explainable TreeSHAP engine, an AI Copilot with grounded SCM retrieval, a discrete-event Digital Twin, and an enterprise Next.js dashboard.

---

## 📋 System Prerequisites

Ensure you have the following installed on your machine:
- **Operating System**: Windows 10/11, macOS, or Linux
- **Python**: Version `3.10`, `3.11`, or `3.12+` (installed and added to PATH)
- **Node.js**: Version `18.x`, `20.x`, or `22.x` (LTS recommended)
- **Git**: Installed for version control
- *(Optional)* **Docker Desktop**: If running via containers

---

## ⚡ Quickstart Option A: Native Local Execution (Recommended)

### Step 1: Clone and Enter the Project Root

```bash
git clone https://github.com/kartikshivhare02/Global-supply-chain-Risk-Predictor-.git
cd Global-supply-chain-Risk-Predictor-
```

### Step 2: Set Up Backend & Run FastAPI Engine

1. Create and activate a Python virtual environment:
   ```powershell
   # Windows PowerShell
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install backend dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```

3. Start the FastAPI backend server:
   ```bash
   python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
   ```

   - **Interactive API Documentation (Swagger UI)**: [http://localhost:8000/docs](http://localhost:8000/docs)
   - **Alternative ReDoc Documentation**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
   - **API Health Check**: [http://localhost:8000/health](http://localhost:8000/health)

> **💡 Zero-Config Auto-Database**: On first launch, the backend automatically initializes an embedded SQLite database (`gscrp.db`) and seeds 100 real enterprise suppliers, 150 multi-modal shipments, 4 critical warehouse SKUs, and active threat advisories from Phase 2/3 datasets. Zero manual SQL setup is needed!

---

### Step 3: Set Up and Run the Next.js Frontend Dashboard

1. In a **new terminal window**, navigate to the `frontend/` directory:
   ```bash
   cd frontend
   ```

2. Install frontend dependencies:
   ```bash
   npm install
   ```

3. Launch the Next.js development server:
   ```bash
   npm run dev
   ```

4. Open your browser and navigate to:  
   👉 **`http://localhost:3000`**

---

## 🐳 Quickstart Option B: One-Command Docker Setup

If you prefer to run the full stack inside isolated Docker containers:

```bash
docker compose up --build
```

- **Frontend Application**: `http://localhost:3000`
- **Backend API**: `http://localhost:8000/docs`

To stop the containers:
```bash
docker compose down
```

---

## 🧪 Verifying the Installation (Running the Test Suite)

To verify that all machine learning models, database connections, and REST endpoints are operating at 100% capacity, run `pytest` from the root directory:

```bash
python -m pytest tests/ -v
```

✅ **Expected Output**:
```
tests/test_api_endpoints.py::test_health_check PASSED
tests/test_api_endpoints.py::test_shipment_disruption_prediction_with_shap PASSED
tests/test_api_endpoints.py::test_batch_shipment_prediction PASSED
tests/test_api_endpoints.py::test_supplier_ahp_scoring PASSED
tests/test_api_endpoints.py::test_supplier_graph PASSED
tests/test_api_endpoints.py::test_inventory_forecast PASSED
tests/test_api_endpoints.py::test_digital_twin_what_if_simulation PASSED
tests/test_api_endpoints.py::test_external_signals PASSED
tests/test_api_endpoints.py::test_rag_copilot PASSED
tests/test_phase3_ml_models.py::test_disruption_predictor_valid_inference PASSED
tests/test_phase3_ml_models.py::test_disruption_predictor_handles_missing_keys PASSED
tests/test_phase3_ml_models.py::test_delay_regressor_valid_inference PASSED
tests/test_phase3_ml_models.py::test_supplier_risk_predictor PASSED
tests/test_phase3_ml_models.py::test_demand_forecaster PASSED
tests/test_phase3_ml_models.py::test_anomaly_detector PASSED
======================= 15 passed in ~8s =======================
```

---

## 🖥️ Platform Modules Walkthrough

When you open `http://localhost:3000`, explore the following 8 integrated modules:

1. **Executive Overview**: Real-time KPI counters, global disruption rates, fleet OTIF averages, and at-risk inventory value.
2. **Disruption Predictor**: Select transport mode, route distance, weather hazard, and port congestion. Click **Execute Machine Learning Inference** to see calibrated XGBoost delay probabilities and dynamic **TreeSHAP waterfall charts** explaining root causes.
3. **Supplier Intelligence & NetworkX Dependency Graph**: Multi-criteria AHP + ML default probabilities, supplier performance table, and identified single-points-of-failure.
4. **Demand & Stockouts**: Forward-looking 30-day demand trajectories generated by Autoregressive LightGBM, dynamic safety stock sizing, and Wilson Economic Order Quantity (EOQ).
5. **Weather & News Telemetry**: Marine storm tracks, wave heights, wind speeds, and real-time GDELT 2.0 geopolitical events.
6. **Digital Twin Sandbox**: Configure stress events (e.g. Suez Canal Blockage, labor strikes, fuel surges) and simulate cascaded downstream delayed shipments and revenue at risk.
7. **AI Copilot & Multi-Agent Swarm**: Conversational interface with 5 specialized agents (Monitoring, News, Prediction, Impact, Recommendation) grounded in enterprise SOPs with exact clause citations.
8. **Active Threat Advisories**: Priority-tiered operational threats requiring dispatcher intervention.

---

## 🎯 Placement Drive & College Major Project Presentation Script

Use this structured defense framework when presenting to recruiters, technical interviewers, or university examiners:

### 1. High-Level Elevator Pitch (30 Seconds)
> *"Global supply networks fail because conventional ERP systems are reactive—they report delays only after containers are stuck. The Global Supply Chain Risk Predictor is an end-to-end AI platform that shifts supply chain management to proactive algorithmic mitigation. We combine XGBoost disruption classification, exact TreeSHAP explainability, an Analytic Hierarchy Process supplier risk engine, Autoregressive LightGBM inventory forecasting, and a SimPy/NetworkX Digital Twin, all accessible via an enterprise Next.js dashboard."*

### 2. Technical Differentiation Points
- **Strict Data Integrity**: Trained on 50,000 multi-modal freight shipments using strict chronological train/val/test splits ($T_{\text{train}} < T_{\text{val}} < T_{\text{test}}$) to completely eliminate lookahead bias.
- **Explainability by Design**: Unlike black-box models, we output exact local Shapley values using TreeSHAP ($O(TLD^2)$ time), pinpointing the exact factors driving delay risk (e.g., origin port congestion: +14.2%, storm swell: +11.8%).
- **Multi-Agent Orchestration**: A 5-agent supervisor swarm that cross-references live telemetry, news, and ML predictions against company Standard Operating Procedures (SOPs).
- **Turnkey Deployment**: Fully dockerized with GitHub Actions CI/CD and zero paid dependencies.

---

## 📄 License & Credits

- **Author**: Kartik Shivhare
- **License**: MIT Open Source
- **Repository**: [https://github.com/kartikshivhare02/Global-supply-chain-Risk-Predictor-](https://github.com/kartikshivhare02/Global-supply-chain-Risk-Predictor-)
