# Model Cards: Global Supply Chain Risk Predictor (GSCRP)

Following the standard Model Card framework (*Mitchell et al., 2019*), this document details the machine learning models trained, validated, and serialized in Phase 3 of the Global Supply Chain Risk Predictor platform.

---

## Model Card 1: Shipment Disruption Classifier

### 1. Model Details
- **Model Name**: Shipment Disruption XGBoost Classifier
- **Model Identifier**: `disruption_xgboost_v1`
- **Model Version**: 1.0.0 (Production Candidate)
- **Model Type**: Extreme Gradient Boosting (`xgboost.XGBClassifier`) with Scikit-learn Pipeline
- **Release Date**: November 2026
- **License**: MIT
- **Primary Maintainer**: GSCRP ML Engineering Team
- **Serialized Artifact**: `ml/saved_models/disruption/champion_disruption_model.joblib`

### 2. Intended Use
- **Primary Intended Use**: Real-time probabilistic classification of whether an inbound/outbound freight consignment will experience a fulfillment disruption (`delay_days > 0.0`).
- **Primary Users**: Logistics dispatchers, procurement managers, warehouse operations leads, supply chain analysts.
- **Out-of-Scope Use Cases**: Automated legal penalty enforcement, contract cancellation without human oversight, or credit underwriting.

### 3. Training & Validation Data
- **Dataset**: `ml/datasets/processed/master_features_dataset.csv`
- **Total Records**: 50,000 multimodal shipments
- **Temporal Splitting Strategy**: Chronological partition (preventing temporal data leakage)
  - **Training Set**: Earliest 35,000 records ($70\%$)
  - **Validation Set**: Next 7,500 records ($15\%$)
  - **Out-of-Time Test Set**: Final 7,500 records ($15\%$)
- **Feature Set (18 features)**:
  - *Numerical*: `shipping_distance_km`, `freight_cost_usd`, `declared_value_usd`, `gross_weight_kg`, `transit_time_days`, `historical_delay_rate`, `port_congestion_index`, `marine_wave_height_max_m`, `marine_wind_speed_max_kmh`, `severe_weather_warning`, `fuel_price_index`, `geopolitical_risk_score`, `supplier_rating`, `supplier_lead_time_days`, `lead_time_buffer_ratio`.
  - *Categorical (Target Encoded / Scaled)*: `transport_mode`, `origin_region`, `destination_region`.

### 4. Quantitative Evaluation Metrics
Evaluated on out-of-time test partition ($N=7,500$):
- **Accuracy**: $72.57\%$
- **Precision**: $59.38\%$
- **Recall**: $37.69\%$
- **F1-Score**: $0.4611$
- **ROC-AUC**: $0.7488$
- **PR-AUC**: $0.5499$

### 5. Ethical Considerations & Limitations
- **Geographic Bias**: Data reflects international shipping lanes; landlocked regional distribution in developing economies may require recalibration.
- **Extreme Weather Shift**: Extreme climate anomalies exceeding historical thresholds may produce under-predicted disruption risks unless marine telemetry is refreshed hourly.

---

## Model Card 2: Shipment Delay Duration Regressor

### 1. Model Details
- **Model Name**: Shipment Delay Duration XGBoost Regressor
- **Model Identifier**: `delay_regression_xgboost_v1`
- **Model Version**: 1.0.0
- **Model Type**: Extreme Gradient Boosted Decision Trees (`xgboost.XGBRegressor`)
- **Serialized Artifact**: `ml/saved_models/delay/champion_delay_regressor.joblib`

### 2. Intended Use
- **Primary Intended Use**: Quantify the expected duration overrun (in days) beyond scheduled fulfillment dates.
- **Intended Downstream Action**: Buffer scheduling for dock berths, inventory safety stock adjustments, automated ETA revision.

### 3. Quantitative Evaluation Metrics
- **Mean Absolute Error (MAE)**: $0.746\text{ days}$ ($< 18\text{ hours}$)
- **Root Mean Squared Error (RMSE)**: $1.178\text{ days}$
- **$R^2$ Score**: $0.0819$

---

## Model Card 3: Supplier Default & Risk Classifier

### 1. Model Details
- **Model Name**: Supplier Financial & Operational Distress Classifier
- **Model Identifier**: `supplier_risk_logistic_v1`
- **Model Version**: 1.0.0
- **Model Type**: L2-Regularized Logistic Regression with StandardScaler
- **Serialized Artifact**: `ml/saved_models/supplier/champion_supplier_risk_model.joblib`

### 2. Intended Use
- **Primary Intended Use**: Predict Tier-1 & Tier-2 vendor operational failure, solvency risk, or contract abandonment.
- **Key Predictors**: Altman Z-Score Proxy, On-Time In-Full (OTIF) Delivery Rate, Quality Defect PPM, Single-Source Concentration Index.

### 3. Quantitative Evaluation Metrics
- **Accuracy**: $98.00\%$
- **Precision**: $96.55\%$
- **Recall**: $97.96\%$
- **F1-Score**: $0.9724$
- **ROC-AUC**: $0.9993$

---

## Model Card 4: Warehouse SKU Demand Forecaster

### 1. Model Details
- **Model Name**: Autoregressive LightGBM Multi-horizon Demand Forecaster
- **Model Identifier**: `demand_forecast_lgbm_v1`
- **Model Version**: 1.0.0
- **Model Type**: Gradient Boosting Machine on autoregressive lag and rolling statistics (`lightgbm.LGBMRegressor`)
- **Serialized Artifact**: `ml/saved_models/demand/champion_demand_forecaster.joblib`

### 2. Intended Use
- **Primary Intended Use**: Multi-step warehouse SKU demand forecasting to prevent stockouts and over-allocation.
- **Engineered Lag Features**: 1-day, 7-day, 14-day lags; 7-day and 14-day rolling means and standard deviations.

### 3. Quantitative Evaluation Metrics
Evaluated on 60-day out-of-sample forward horizon:
- **Mean Absolute Error (MAE)**: $3.72\text{ units}$ ($-20.3\%$ error reduction over seasonal naive baseline of $4.67$)
- **Root Mean Squared Error (RMSE)**: $4.86\text{ units}$ ($-20.8\%$ error reduction over baseline of $6.14$)

---

## Model Card 5: Logistics Anomaly Detector

### 1. Model Details
- **Model Name**: Unsupervised Isolation Forest Anomaly Detector
- **Model Identifier**: `anomaly_detector_isolation_forest_v1`
- **Model Version**: 1.0.0
- **Model Type**: `sklearn.ensemble.IsolationForest` ($N_{\text{estimators}}=150$, $\text{contamination}=0.03$)
- **Serialized Artifact**: `ml/saved_models/anomaly/champion_anomaly_detector.joblib`

### 2. Intended Use
- **Primary Intended Use**: Surface atypical logistics events, erratic price spikes, abnormal transit durations, and data collection anomalies that may bypass supervised rules.
- **Flagged Anomaly Rate**: $3.00\%$ ($1,500$ outliers detected across $50,000$ shipments).
