# 📘 Global Supply Chain Risk Predictor (GSCRP)
# Official Enterprise User Manual & Operations Guide

> **Audience**: Logistics Directors, Supply Chain Analysts, Procurement Leads, Port Dispatchers, and Evaluators.  
> **Platform Version**: 1.0.0 (Production Release)  
> **Access URL**: `http://localhost:3000`

---

## 📌 Table of Contents
1. [Platform Overview & User Roles](#1-platform-overview--user-roles)
2. [Navigation & Workspace Layout](#2-navigation--workspace-layout)
3. [Module 1: Executive Overview Command Center](#3-module-1-executive-overview-command-center)
4. [Module 2: Shipment Disruption Predictor & TreeSHAP](#4-module-2-shipment-disruption-predictor--treeshap)
5. [Module 3: Supplier Intelligence & Dependency Graph](#5-module-3-supplier-intelligence--dependency-graph)
6. [Module 4: Demand Forecasting & Dynamic Stockout Sizing](#6-module-4-demand-forecasting--dynamic-stockout-sizing)
7. [Module 5: Weather Corridors & Geopolitical News NLP](#7-module-5-weather-corridors--geopolitical-news-nlp)
8. [Module 6: Digital Twin What-If Stress Sandbox](#8-module-6-digital-twin-what-if-stress-sandbox)
9. [Module 7: AI Copilot & Multi-Agent Swarm](#9-module-7-ai-copilot--multi-agent-swarm)
10. [Module 8: Active Threat Alerts & Incident Management](#10-module-8-active-threat-alerts--incident-management)
11. [Standard Operating Procedures (SOP) Workflows](#11-standard-operating-procedures-sop-workflows)

---

## 1. Platform Overview & User Roles

The **Global Supply Chain Risk Predictor (GSCRP)** is an AI-powered autonomous operations platform designed to eliminate blind spots in multi-modal international freight networks. It shifts supply chain management from reactive post-delay firefighting to proactive algorithmic mitigation.

### Supported User Personas:
- **Chief Supply Chain Officer (CSCO)**: Monitors high-level operational KPIs, systemic vulnerabilities, and at-risk revenue.
- **Logistics & Freight Dispatcher**: Evaluates live shipments, executes disruption predictions, and redirects vessels around severe weather and congested berths.
- **Strategic Procurement Manager**: Assesses supplier insolvency risks, OTIF compliance, and dual-sourcing triggers.
- **Warehouse Inventory Controller**: Tracks forward SKU demand trajectories, dynamic Reorder Points (ROP), and Wilson Economic Order Quantities (EOQ).

---

## 2. Navigation & Workspace Layout

The application utilizes a dark-mode, high-density enterprise dashboard layout:

```
┌─────────────────┬────────────────────────────────────────────────────────┐
│  GSCRP SIDEBAR  │  TOP STATUS BAR (Active Module Title, Telemetry Sync)  │
├─────────────────┼────────────────────────────────────────────────────────┤
│                 │                                                        │
│ • Overview      │                                                        │
│ • Predictor     │                                                        │
│ • Suppliers     │                   WORKSPACE VIEW                       │
│ • Inventory     │           (Dynamic Data Grids, Forms,                  │
│ • Weather/News  │            TreeSHAP Charts, Copilot Chat)              │
│ • Digital Twin  │                                                        │
│ • AI Copilot    │                                                        │
│ • Threat Alerts │                                                        │
│                 │                                                        │
├─────────────────┼────────────────────────────────────────────────────────┤
│  DIAGNOSTICS    │  FOOTER (ML Engine Status: ONLINE, DB: CONNECTED)      │
└─────────────────┴────────────────────────────────────────────────────────┘
```

---

## 3. Module 1: Executive Overview Command Center

The default landing page provides an immediate snapshot of global network health:

### Key Metrics Explained:
1. **Tracked Shipments**: Total active consignments across all international freight corridors (Baseline: 1,250 shipments).
2. **Disruption Baseline**: The current network-wide historical late delivery frequency ($27.7\%$).
3. **High-Risk Shipments**: Consignments flagged with a disruption probability exceeding $55.0\%$.
4. **Fleet OTIF Average**: Global supplier On-Time In-Full performance rating ($92.4\%$).
5. **At-Risk Inventory**: Total USD valuation of warehouse stock currently falling below dynamic safety thresholds.

### Live Threat Alert Banner:
- Surfaces the highest-severity operational threat in real time (e.g., *Typhoon Warning in South China Sea* or *Port of Rotterdam Berth Delays*), displaying affected transshipment nodes and direct links to mitigation procedures.

---

## 4. Module 2: Shipment Disruption Predictor & TreeSHAP

This module allows dispatchers to input consignment parameters and obtain real-time machine learning predictions powered by the **Champion XGBoost Classifier**.

### How to Execute a Prediction:
1. Click **Disruption Predictor** in the left sidebar.
2. Select parameters:
   - **Shipping Mode**: *Standard Class, Second Class, First Class, Same Day*.
   - **Destination Region**: *Western Europe, North America, East Asia, etc.*
   - **Port Congestion Level**: *Low, Medium, High, Severe*.
   - **Route Distance**: Enter transit distance in kilometers (e.g., `7850`).
   - **Weather Hazard Index**: Numerical index from `0.0` (calm) to `10.0` (severe tropical storm).
   - **Order Quantity & Unit Price**: Line item quantity and declared commercial value.
3. Click **Execute Machine Learning Inference**.

### Understanding the Results:
- **Disruption Probability**: Calibrated probability between $0.0\%$ and $100.0\%$.
- **Severity Tier**: Categorized as *Low Risk, Moderate Risk, High Risk, or Critical Risk*.
- **95% Confidence Interval**: Wilson score interval (e.g., `[73% - 85%]`).
- **Prescriptive Operational Advice**: Specific action recommendations (e.g., *“Trigger proactive carrier escalation, reserve secondary berth slot”*).

### TreeSHAP Local Feature Attribution Waterfall:
Directly below the prediction score, the platform displays exact Shapley values ($\phi_i$) for the top risk drivers:
- **Red Bars (`increases_risk`)**: Features that pushed the consignment toward delay (e.g., `weather_hazard_index: +0.142`, `port_congestion: +0.118`).
- **Green Bars (`decreases_risk`)**: Features that mitigated delay risk (e.g., `shipping_mode_First Class: -0.065`).

---

## 5. Module 3: Supplier Intelligence & Dependency Graph

Combines multi-criteria **Analytic Hierarchy Process (AHP)** scoring with machine learning insolvency classification and **NetworkX** graph analytics.

### Multi-Tier Dependency Graph:
- Visualizes supply connections across Tier-1 manufacturers, Tier-2 component vendors, regional distribution hubs, and OEM assembly facilities.
- **Betweenness Centrality Analysis**: Automatically flags hidden bottleneck suppliers (e.g., *Taiwan Micro-Silicon Fab*, *Shanghai Dynamic Battery*) whose failure would halt downstream production.
- **Systemic Risk Index**: Composite vulnerability rating out of 100.

### Supplier Evaluation Table:
- Search suppliers by name or country.
- Inspect individual metrics: **OTIF Compliance**, **Defect PPM**, **Financial Score (Altman Proxy)**, and **Composite Risk Category** (*Low, Medium, High, Critical*).

---

## 6. Module 4: Demand Forecasting & Dynamic Stockout Sizing

Powered by the **Champion Autoregressive LightGBM Forecaster** trained on historical daily demand series.

### Features & Controls:
1. **SKU Selector**: Switch between critical parts (`SKU-SEMI-5501` Microcontrollers, `SKU-BATT-8820` Lithium Cells, etc.).
2. **Current Stock vs. Safety Threshold**: Instant visual audit of inventory buffers.
3. **Dynamic Reorder Point (ROP)**:
   $$\text{ROP} = (\text{LeadTime} \times \text{AvgDailyDemand}) + \text{SafetyStock}$$
4. **Wilson Economic Order Quantity (EOQ)**: Minimum total cost order batch size.
5. **Stockout Warning**: Flags exact projected stockout dates (e.g., *“Stockout in 12 Days”*).
6. **30-Day Demand Trajectory**: Daily forecasted unit sales with 95% confidence bounds.

---

## 7. Module 5: Weather Corridors & Geopolitical News NLP

Integrates live external intelligence into the supply chain decision loop:

### Monitored Marine Corridors (Open-Meteo Telemetry):
- Displays active international shipping lanes (e.g., *Shanghai → Los Angeles*, *Rotterdam → New York*).
- Displays real-time wave heights (meters), wind speed (knots), and projected transit delay hours.

### Geopolitical News Signals (GDELT 2.0 NLP):
- Ingests global news articles related to trade, dockworker strikes, and export restrictions.
- Analyzes sentiment scores, Goldstein conflict scales, and risk categories (*Port Strike, Customs Embargo, Fuel Price Volatility*).

---

## 8. Module 6: Digital Twin What-If Stress Sandbox

A discrete-event Monte Carlo simulator enabling risk officers to stress-test their supply chain against catastrophic black-swan events.

### How to Run a Simulation:
1. Click **Digital Twin Sandbox**.
2. Select or enter a scenario name (e.g., *Suez Canal Transit Blockage*, *Panama Canal Drought*).
3. Adjust sliders:
   - **Disruption Duration**: `1` to `180` days.
   - **Capacity Degradation**: Percentage reduction in throughput (e.g., `80%`).
   - **Fuel Price Surge**: Anticipated spot bunker fuel increase (e.g., `18%`).
4. Click **Run Monte Carlo Simulation**.

### Projected Output Metrics:
- **Delayed Shipments Count**: Estimated number of affected sea/air consignments.
- **Critical Stockouts**: Projected stockouts across regional assembly plants.
- **Estimated Revenue at Risk ($)**: Total commercial inventory value immobilized.
- **Lead Time Surge (+Days)**: Average fulfillment delay across the network.
- **Actionable Mitigation Playbook**: Specific prescriptive recovery steps.

---

## 9. Module 7: AI Copilot & Multi-Agent Swarm

A conversational assistant combining grounded Retrieval-Augmented Generation (RAG) with a 5-agent supervisor swarm.

### How to Interact:
Type natural-language questions in the chat box at the bottom, such as:
- *"What is our SOP when Rotterdam dwelling time exceeds 72 hours?"*
- *"Analyze the impact of a typhoon in the South China Sea on our semiconductor buffer."*
- *"Evaluate supplier insolvency risks for Tier-1 battery vendors."*

### Multi-Agent Swarm Consensus:
When complex analysis is requested, 5 autonomous agents collaborate to formulate a unified response:
1. **Monitoring Agent**: Gathers live telemetry and dwell escalations.
2. **News Intelligence Agent**: Correlates GDELT geopolitical feeds.
3. **Prediction Agent**: Retrieves model disruption probabilities.
4. **Impact Analysis Agent**: Estimates downstream assembly loss in USD.
5. **Recommendation Agent**: Cites relevant Standard Operating Procedure (SOP) clauses.

---

## 10. Module 8: Active Threat Alerts & Incident Management

Displays all unresolved system threats categorized by severity:
- **CRITICAL**: Immediate operational threat requiring emergency diversion orders (e.g., Category 3 typhoon, canal closure).
- **HIGH**: Impending terminal congestion or port labor strike.
- **MEDIUM**: Lead time variance or supplier quality drift.

Each alert lists affected transit nodes, estimated delay impact, and timestamps.

---

## 11. Standard Operating Procedures (SOP) Workflows

### Scenario A: High-Risk Shipment Detected (>70% Probability)
1. Navigate to **Disruption Predictor**.
2. Review the **TreeSHAP waterfall** to identify the primary delay factor.
3. If caused by **Port Congestion**: Navigate to **AI Copilot** and request feeder port diversion options (e.g., Antwerp or Wilhelmshaven).
4. If caused by **Marine Weather**: Alert shipping line to adjust passage south of storm tracks.

### Scenario B: Critical Inventory Stockout Imminent (<14 Days)
1. Navigate to **Demand & Stockouts**.
2. Check the **Reorder Point (ROP)** and **Wilson EOQ** for the affected SKU.
3. Open **Supplier Intelligence** to confirm lead time consistency for the primary vendor.
4. Issue an expedited purchase order and reserve spot air-cargo space if marine transit exceeds remaining stock days.
