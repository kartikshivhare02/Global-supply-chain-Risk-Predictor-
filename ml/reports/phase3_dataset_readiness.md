# Global Supply Chain Risk Predictor (GSCRP)
## Phase 3: Dataset Readiness & Pre-Modeling Audit Report

**Phase**: Phase 3 (Machine Learning Model Development and Evaluation)  
**Author**: Senior Machine Learning Engineer & AI Researcher  
**Status**: Approved & Ready for Modeling  

---

### 1. Verification of Phase 2 Processed Datasets

Before initiating model training, all processed datasets generated in Phase 2 have been audited for algorithmic compatibility, dimensional integrity, and leak-free feature boundaries:

| Dataset | File Path | Records | Features | Target Variable | Suitable ML Paradigms |
|---|---|---|---|---|---|
| **Master Shipment Features** | `ml/datasets/processed/master_features_dataset.csv` | 50,000 | 30 | `shipment_disrupted` (Binary), `delay_days` (Continuous) | Supervised Classification & Regression |
| **Supplier Risk Matrix** | `ml/datasets/processed/suppliers_cleaned.csv` | 1,250 | 14 | `supplier_default_risk` (Binary) | Supervised Classification & Scoring |
| **Warehouse Inventory Series** | `ml/datasets/processed/inventory_cleaned.csv` | 20,440 | 10 | `daily_demand_units` (Continuous) | Time-Series Autoregressive Forecasting |
| **Marine Weather Corridors** | `ml/datasets/processed/marine_weather_cleaned.csv` | 3,650 | 10 | Physical Hazard Variables | Anomaly Detection & Cross-Corridor Risk |
| **Commodity Markets Series** | `ml/datasets/processed/commodity_market_cleaned.csv` | 1,461 | 7 | Fuel & Charter Index Metrics | Macroeconomic Risk Attribution |

---

### 2. Feature Schema & Leakage Guardrails

1. **Strict Target Isolation**:
   - `actual_days`, `delay_days`, `late_delivery_risk`, and `shipment_disrupted` are strictly designated as ground-truth target variables.
   - None of these four target variables are ever included in the training feature matrix $X$.
2. **Chronological Splitting Strategy**:
   - All temporal modeling uses strict chronological ordering ($2024\text{-}01\text{-}01$ through $2025\text{-}11\text{-}30$):
     - **Train Split**: First $70\%$ ($35,000$ transactions)
     - **Validation Split**: Next $15\%$ ($7,500$ transactions)
     - **Test Split**: Final $15\%$ ($7,500$ out-of-time transactions)
3. **Pipeline Encapsulation**:
   - Preprocessing transformers (`OneHotEncoder`, `StandardScaler`) are fitted strictly on the $70\%$ training partition, preventing data distribution leakages into validation or test partitions.

---

### 3. Machine Learning Modeling Scope for Phase 3

In compliance with the Phase 3 specification, we will develop, evaluate, and benchmark:
1. **Shipment Disruption Classification**:
   - Benchmark 5 algorithms: Logistic Regression (baseline), Decision Tree, Random Forest, XGBoost, and LightGBM.
   - Evaluate using Accuracy, Precision, Recall, F1-Score, ROC-AUC, PR-AUC, and Confusion Matrix.
2. **Shipment Delay Duration Regression**:
   - Predict continuous `delay_days` using Linear Regression, Random Forest Regressor, XGBoost Regressor, and LightGBM Regressor.
   - Evaluate using MAE, RMSE, and $R^2$.
3. **Supplier Risk Classification**:
   - Predict `supplier_default_risk` using Logistic Regression, Random Forest, and XGBoost.
4. **Inventory Demand Forecasting**:
   - Benchmark Naive Seasonal Baseline, Moving Average, and Autoregressive Gradient Boosted Forecaster on SKU daily demand series.
5. **Unsupervised Anomaly Detection**:
   - Detect anomalous multivariate shipment delays and supplier performance using **Isolation Forest** and **Local Outlier Factor (LOF)**.
6. **Model Explainability with TreeSHAP**:
   - Global feature importance (beeswarm & summary plots) and localized individual sample waterfall attributions.
7. **Production Prediction Service Layer**:
   - Modular inference classes in `ml/inference/` for future backend integration.
