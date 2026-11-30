PHASE 2: DATA ENGINEERING AND DATASET PREPARATION

Project: Global Supply Chain Risk Predictor (GSCRP)

Act as a Senior Data Scientist, Data Engineer, and Machine Learning Research Engineer.

You are continuing the development of my final-year major project: Global Supply Chain Risk Predictor (GSCRP).

Follow the architecture, technology stack, modules, database design, and folder structure approved in Phase 1. Do not unnecessarily change the approved architecture. If a change is essential, explain why before implementing it.

MAIN OBJECTIVE

Build a reliable, documented, reproducible data pipeline that collects real-world supply-chain-related data, cleans it, performs Exploratory Data Analysis (EDA), and prepares datasets for machine learning.

This phase is strictly about data engineering and preparation.

Do not train machine learning models in Phase 2.

1. DATASET RESEARCH AND VERIFICATION

Identify and investigate genuine datasets for the following areas:

1. Supplier information and supplier reliability.
2. Shipment and logistics data.
3. Shipment delays and disruptions.
4. Inventory and stock levels.
5. Product demand and sales.
6. Weather events and natural disasters.
7. Commodity prices and market trends.
8. Port congestion and transportation disruptions.
9. Geopolitical events and supply-chain-related news.

Potential sources include:

- Kaggle
- NOAA
- World Bank
- UN Comtrade
- GDELT
- OpenStreetMap
- Other reliable public datasets and APIs.

For every selected dataset, document:

- Dataset name.
- Original source URL.
- Data owner/provider.
- License and usage restrictions.
- Download/API access method.
- Number of records and columns.
- Data collection period.
- Available fields.
- Missing values.
- Whether it contains genuine target labels.
- How it contributes to GSCRP.

Do not invent datasets, URLs, records, labels, or API responses.

If a source is inaccessible, report it honestly and suggest an alternative.

2. DATA COLLECTION PIPELINE

Create a reproducible data collection pipeline.

Requirements:

- Download or retrieve datasets from verified sources.
- Support CSV, Excel, JSON, and API responses where relevant.
- Keep original data unchanged.
- Store raw datasets separately from processed datasets.
- Add timestamps and source metadata.
- Handle API failures, missing responses, rate limits, and duplicate downloads.
- Create reusable Python scripts.
- Add logging and error handling.

Folder structure:

ml/
datasets/
raw/
processed/
external/
metadata/
data_collection/
download_datasets.py
api_connectors.py
source_registry.py
preprocessing/
notebooks/

Do not commit API keys, credentials, or private data to GitHub.

3. DATA CLEANING AND PREPROCESSING

Perform proper data cleaning for each dataset.

Include:

- Missing-value analysis and treatment.
- Duplicate detection and removal.
- Incorrect data type correction.
- Date and timestamp standardization.
- Currency and unit standardization where applicable.
- Outlier detection and investigation.
- Invalid record detection.
- Inconsistent category handling.
- Country, supplier, product, and location normalization.
- Data validation.

Do not blindly delete outliers or fill every missing value with the mean.

Document the reasoning behind each cleaning decision.

Preserve the original raw datasets.

4. EXPLORATORY DATA ANALYSIS (EDA)

Perform detailed EDA using Pandas, NumPy, Matplotlib, and Seaborn.

Create separate Jupyter notebooks for relevant datasets.

Analyze:

- Dataset dimensions and structure.
- Statistical summaries.
- Missing-value distributions.
- Correlation analysis.
- Outlier distributions.
- Shipment delay patterns.
- Supplier performance patterns.
- Inventory and demand trends.
- Weather-related disruption patterns.
- Commodity price fluctuations.
- Country and geographical patterns.
- Time-based trends and seasonality.

Create professional visualizations:

- Histograms.
- Box plots.
- Correlation heatmaps.
- Time-series charts.
- Bar charts.
- Geographic distributions where coordinates exist.

Every visualization must have a meaningful title, axis labels, and interpretation.

Do not create visualizations merely for appearance. Explain the business insight behind each important finding.

5. FEATURE ENGINEERING

Prepare meaningful features for future ML models.

Potential features include:

Shipment features

- Planned transit time.
- Actual transit time, if available.
- Distance.
- Transport mode.
- Origin and destination.
- Historical delay frequency.
- Route risk indicators.

Supplier features

- Historical delivery performance.
- Supplier reliability.
- Average delay.
- Supplier concentration.
- Dependency indicators.

Weather features

- Weather severity.
- Extreme rainfall indicators.
- Temperature anomalies.
- Storm and flood indicators.

Inventory features

- Current stock.
- Average demand.
- Inventory turnover.
- Stock coverage days.
- Reorder indicators.

Market features

- Commodity price changes.
- Price volatility.
- Inflation indicators.
- Historical trends.

News features

- Event category.
- Country or region.
- Mentioned supplier or commodity.
- Event date.
- Sentiment or severity, if reliably derived.

Clearly document each feature, its calculation, source columns, and business meaning.

Avoid data leakage. Features must only use information that would realistically have been available at prediction time.

6. TARGET VARIABLE INVESTIGATION

Investigate whether the available shipment data supports a genuine prediction target:

"shipment_disrupted"

Possible definition:

Whether a shipment experienced a disruption or delay beyond its planned delivery window.

Before creating this target:

- Verify that planned and actual delivery dates genuinely exist.
- Check whether the dates are reliable.
- Define the disruption threshold explicitly.
- Explain how missing or cancelled shipments are handled.
- Check class balance.
- Identify possible label noise.

If genuine labels are unavailable, DO NOT fabricate them.

Instead:

- Report the limitation.
- Identify suitable alternative datasets.
- Recommend a realistic target that can be supported by available data.
- Keep the project architecture flexible for future supervised learning.

7. DATA QUALITY AND LEAKAGE REPORT

Generate a detailed report covering:

- Dataset completeness.
- Missing-value percentage.
- Duplicate percentage.
- Data type issues.
- Outlier analysis.
- Label availability.
- Class distribution, if labels exist.
- Data leakage risks.
- Dataset limitations.
- Potential bias.
- Suitability for future ML training.

Include a clear conclusion about which datasets are ready for ML, which need more work, and which should not be used.

8. REQUIRED DELIVERABLES

By the end of Phase 2, create:

1. Verified dataset source registry.
2. Raw datasets.
3. Cleaned and processed datasets.
4. Reproducible data collection scripts.
5. Data cleaning scripts.
6. EDA Jupyter notebooks.
7. EDA charts and visualizations.
8. Feature engineering scripts.
9. Feature dictionary.
10. Dataset documentation.
11. Data quality report.
12. Target-variable feasibility report.
13. Updated README documenting Phase 2 progress.

Use clear filenames and maintain the approved project structure.

9. QUALITY REQUIREMENTS

- Use Python best practices.
- Write modular, reusable code.
- Add meaningful comments and docstrings.
- Include error handling and logging.
- Use reproducible data-processing steps.
- Avoid hardcoded fake data.
- Never claim that a dataset was downloaded unless it actually exists.
- Never fabricate API results or ML labels.
- Keep raw and processed data separate.
- Ensure that all important steps can be reproduced.

10. FINAL PHASE 2 REPORT

At completion, provide:

1. Datasets successfully obtained.
2. Dataset sources and licenses.
3. Total records and columns for each dataset.
4. Cleaning and preprocessing performed.
5. Important EDA findings.
6. Features engineered.
7. Target variable feasibility.
8. Data leakage and quality issues.
9. Files and notebooks created.
10. Remaining limitations.
11. Readiness assessment for Phase 3.

IMPORTANT: STOP AFTER PHASE 2

Do not start model training, backend implementation, frontend development, or AI-agent development.

First complete Phase 2, test the data pipeline, document everything, and present the final report.

Wait for my explicit approval before starting Phase 3: Machine Learning Model Development and Evaluation.

The priority is genuine data, scientifically correct preprocessing, reproducibility, and a strong foundation for a real-world AI/ML project—not simply creating files or impressive-looking dashboards.

PHASE 3: MACHINE LEARNING MODEL DEVELOPMENT AND EVALUATION

Project: Global Supply Chain Risk Predictor (GSCRP)

Act as a Senior Machine Learning Engineer, Data Scientist, and AI Researcher.

Continue development using the approved Phase 1 architecture and Phase 2 datasets.

Your objective is to develop, train, evaluate, compare, explain, and save genuine machine learning models for the Global Supply Chain Risk Predictor.

IMPORTANT:

- Use actual datasets prepared in Phase 2.
- Do not generate fake training data.
- Do not hardcode prediction results.
- Do not fabricate model accuracy.
- Do not skip model evaluation.
- Do not train on features that would not be available at prediction time.
- Every model must be reproducible.

Do not move to Phase 4 until I approve Phase 3.

---

1. REVIEW PHASE 2 DATASETS

Before writing model-training code:

1. Inspect the Phase 2 dataset documentation.
2. Identify all processed datasets.
3. Review the feature dictionary.
4. Verify target-variable availability.
5. Check missing values and class distributions.
6. Identify possible data leakage.
7. Identify datasets suitable for supervised and unsupervised learning.

Create:

"ml/reports/phase3_dataset_readiness.md"

Do not assume all datasets are suitable for every ML task.

If a target variable is unavailable, do not invent labels. Explain the limitation and recommend a scientifically valid alternative.

2. BUILD THE SHIPMENT DISRUPTION PREDICTION MODEL

Primary objective:

Predict whether a shipment is likely to experience a delay or disruption.

Target:

"shipment_disrupted"

Only use this target if Phase 2 established that it can be derived from genuine shipment records.

Train and compare:

1. Logistic Regression – baseline model.
2. Decision Tree.
3. Random Forest.
4. XGBoost.
5. LightGBM, if compatible with the environment.

Requirements:

- Define positive and negative classes.
- Handle class imbalance where appropriate.
- Use stratified splitting when appropriate.
- Prefer chronological or group-aware splitting when the data structure requires it.
- Prevent the same shipment, supplier, or related records from leaking across train and test sets.
- Apply preprocessing through reproducible pipelines.
- Tune hyperparameters using cross-validation on training data only.

Evaluate using:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- ROC-AUC.
- PR-AUC.
- Confusion matrix.

Explain why recall or precision may matter more for different disruption scenarios.

Do not optimize accuracy alone.

3. SHIPMENT DELAY DURATION PREDICTION

If genuine numerical delay-duration labels are available, build a regression model to estimate expected delay duration.

Try suitable algorithms:

- Linear Regression.
- Random Forest Regressor.
- XGBoost Regressor.
- LightGBM Regressor, if available.

Evaluate using:

- MAE.
- RMSE.
- R².

Compare model performance and explain prediction errors in business terms.

If reliable numerical labels are unavailable, document this limitation rather than fabricating values.

4. SUPPLIER RISK PREDICTION

Develop a supplier risk assessment module.

Use available historical supplier information such as:

- On-time delivery rate.
- Historical delays.
- Supplier failure records.
- Delivery consistency.
- Geographic exposure.
- Dependency or concentration indicators.

Possible approaches:

- Classification, if genuine supplier-risk labels exist.
- Regression, if a genuine numerical risk outcome exists.
- Explainable rule-based scoring if labels do not exist.

Clearly distinguish between:

- ML-predicted risk.
- Historical performance metrics.
- Rule-based risk indicators.

Never describe an arbitrary weighted score as a trained ML prediction.

Produce supplier-level risk outputs with explanations.

5. INVENTORY AND DEMAND FORECASTING

If suitable time-series data exists, develop demand forecasting models.

Compare appropriate methods:

- Naive seasonal baseline.
- Moving average.
- ARIMA or SARIMA.
- Prophet, if suitable.
- Machine learning regression with lag features, where appropriate.

Evaluate with:

- MAE.
- RMSE.
- MAPE or sMAPE, where mathematically appropriate.

Use chronological validation and avoid future information leaking into training.

Generate forecasts with prediction dates and uncertainty estimates when supported by the model.

Do not forecast products or regions for which the available data is insufficient.

6. ANOMALY DETECTION

Develop an anomaly detection module to identify unusual patterns in:

- Shipment duration.
- Supplier performance.
- Inventory levels.
- Commodity prices.

Try:

- Isolation Forest.
- Local Outlier Factor, where appropriate.

Requirements:

- Define the features used.
- Explain the meaning of an anomaly.
- Separate anomaly detection from confirmed disruption prediction.
- Evaluate using known labels if available.
- If labels are unavailable, use careful qualitative validation and document the limitations.

An anomaly must not automatically be classified as a confirmed supply-chain disruption.

7. MODEL EXPLAINABILITY USING SHAP

Implement explainability for suitable trained models using SHAP.

Include:

- Global feature importance.
- SHAP summary plots.
- Individual prediction explanations.
- Important positive and negative risk contributors.

For example, a shipment may receive a high predicted risk because of:

- Historical route delays.
- Severe weather exposure.
- Supplier reliability issues.
- Extended transit time.

Only show explanations based on actual model features and outputs.

Do not fabricate explanations.

8. MODEL COMPARISON AND SELECTION

Create a model comparison framework.

Compare models using their relevant evaluation metrics.

Produce:

- Model comparison tables.
- Confusion matrices.
- ROC curves.
- Precision-recall curves.
- Regression error plots.
- Feature importance plots.
- Training and validation performance.

Select the final model based on:

- Generalization performance.
- Relevant business metric.
- Robustness.
- Interpretability.
- Computational requirements.

Check for overfitting and underfitting.

Do not select a model just because it has the highest accuracy.

9. MODEL VERSIONING AND SAVING

Save trained models and preprocessing pipelines.

Recommended structure:

ml/
training/
train_disruption.py
train_delay_regression.py
train_supplier_risk.py
train_demand_forecast.py
train_anomaly_detection.py

evaluation/
evaluate_classification.py
evaluate_regression.py
compare_models.py

explainability/
shap_analysis.py

saved_models/
disruption/
delay/
supplier/
demand/
anomaly/

reports/
phase3_dataset_readiness.md
model_evaluation_report.md
model_comparison.csv
model_card.md

Requirements:

- Save models using joblib or an appropriate framework format.
- Save preprocessing pipelines with their corresponding models.
- Record model version, training date, dataset version, features, and evaluation metrics.
- Use a consistent feature schema during inference.
- Never save API credentials in model files or GitHub.
- Add a reproducible training configuration.

10. CREATE A PREDICTION SERVICE LAYER

Prepare modular Python functions for future backend integration.

Example:

"ml/inference/disruption_predictor.py"

"ml/inference/delay_predictor.py"

"ml/inference/supplier_risk_predictor.py"

"ml/inference/demand_forecaster.py"

Each prediction service should:

1. Load the correct trained model.
2. Validate incoming features.
3. Apply the saved preprocessing pipeline.
4. Generate predictions.
5. Return structured results.
6. Handle missing or invalid inputs.
7. Include model version information.

Example response structure:

{
"prediction_type": "shipment_disruption",
"predicted_class": "high_risk",
"risk_probability": 0.82,
"model_version": "v1",
"explanation": [],
"prediction_timestamp": "ISO-8601 timestamp"
}

This is only an example schema. Actual prediction values must come from the trained model.

Do not implement FastAPI endpoints in this phase.

11. TESTING AND VALIDATION

Create tests to verify:

- Dataset loading.
- Preprocessing consistency.
- Feature schema validation.
- Model loading.
- Prediction output format.
- Missing-value handling.
- Invalid input handling.
- Reproducibility.
- Model inference.

Run all tests and document the results.

12. FINAL DELIVERABLES

At the end of Phase 3, provide:

1. Dataset readiness report.
2. Trained ML models where data permits.
3. Model comparison report.
4. Classification evaluation metrics.
5. Regression evaluation metrics.
6. Demand forecasting results, if supported.
7. Anomaly detection results.
8. SHAP explainability reports.
9. Saved model files.
10. Model inference services.
11. Automated tests.
12. Updated README with Phase 3 progress.
13. Technical documentation explaining each model.

For every model, clearly state:

- Dataset used.
- Number of training and testing records.
- Target variable.
- Features used.
- Algorithm.
- Evaluation metrics.
- Limitations.
- Why the model was selected.

13. FINAL QUALITY GATE

Before completing Phase 3, verify:

- Every trained model uses genuine data.
- No target leakage exists.
- Training and test sets are properly separated.
- Evaluation metrics are calculated from actual predictions.
- Saved models can be loaded successfully.
- Predictions work on unseen valid records.
- SHAP explanations correspond to actual predictions.
- Results are reproducible.

If any model cannot be trained due to insufficient data, document the reason and do not fabricate results.

IMPORTANT: STOP AFTER PHASE 3

Do not start FastAPI backend development, frontend integration, RAG, LLM agents, or dashboard implementation.

Complete the ML development, testing, documentation, and final evaluation report.

Present the results and wait for my explicit approval before starting:

PHASE 4: BACKEND DEVELOPMENT AND API INTEGRATION.

GSCRP – COMBINED DEVELOPMENT PROMPT (PHASE 4 TO PHASE 8)

Act as a Senior AI/ML Engineer, Full-Stack Developer, Backend Architect, and DevOps Engineer.

Continue my project:

Global Supply Chain Risk Predictor (GSCRP)

Phases 1–3 cover architecture, data engineering, and ML model development. Now complete Phases 4–8 as one integrated development workflow.

Follow the approved architecture, folder structure, datasets, and trained ML models. Do not unnecessarily change the existing implementation.

PHASE 4: BACKEND DEVELOPMENT

Build a production-oriented backend using Python, FastAPI, Pydantic, SQLAlchemy, and PostgreSQL/Supabase.

Requirements:

- Implement database models, schemas, migrations, and relationships.
- Integrate existing trained ML models from Phase 3.
- Build secure REST APIs.
- Implement authentication and role-based access where required.
- Add input validation, error handling, logging, and API documentation.

Create APIs for:

- Suppliers and supplier risk.
- Shipments and disruption predictions.
- Inventory and demand forecasts.
- Market and weather intelligence.
- Analytics and alerts.
- AI copilot and recommendations.
- Simulation scenarios and results.

Never replace actual ML predictions with hardcoded responses.

PHASE 5: FRONTEND DEVELOPMENT

Build a modern, responsive dashboard using Next.js, React, TypeScript, and Tailwind CSS.

Design should look like a professional enterprise supply-chain intelligence platform.

Create these modules:

1. Executive Overview.
2. Global Supply Chain Map.
3. Supplier Intelligence.
4. Shipment Monitoring.
5. Inventory & Demand Forecasting.
6. Market Intelligence.
7. Weather & Risk Monitoring.
8. AI Intelligence Center.
9. Digital Twin / Simulation.
10. Alerts and Reports.
11. Settings and User Management.

Requirements:

- Use real backend APIs.
- Display actual ML predictions and metrics.
- Add interactive charts, tables, filters, and search.
- Show risk levels with clear visual indicators.
- Add loading, empty, and error states.
- Ensure mobile, tablet, and desktop responsiveness.
- Avoid static or fabricated dashboard data.
- Use Leaflet or an appropriate map library for geographical visualization.

PHASE 6: AI INTEGRATION

Implement an AI-powered supply-chain intelligence layer.

A. RAG-based AI Copilot

- Integrate an LLM API.
- Build a retrieval-augmented generation pipeline.
- Use relevant project data, reports, supplier records, shipment information, and news.
- Use PostgreSQL pgvector or another suitable vector database.
- Provide context-aware answers with source references.
- Never invent facts when supporting information is unavailable.

B. News Intelligence

- Collect supply-chain-related news using verified sources or APIs.
- Use NLP to extract events, locations, commodities, companies, and risk categories.
- Identify relevant disruptions and summarize their possible impact.
- Link news events to affected suppliers, routes, or regions where evidence supports it.

C. Multi-Agent AI System

Implement specialized agents:

1. Monitoring Agent – monitors supply-chain data and alerts.
2. News Intelligence Agent – analyzes relevant news and events.
3. Prediction Agent – retrieves ML model predictions.
4. Impact Analysis Agent – evaluates potential downstream effects.
5. Recommendation Agent – suggests practical mitigation actions.

Agents must use actual data and tools, not simply generate impressive-looking responses.

Add guardrails, source validation, logging, and human approval for consequential actions.

PHASE 7: DIGITAL TWIN AND ADVANCED SIMULATION

Build an interactive supply-chain simulation engine.

Allow users to simulate scenarios such as:

- Major supplier failure.
- Port closure.
- Severe weather disruption.
- Transportation delays.
- Commodity price increases.
- Sudden demand spikes.
- Inventory shortages.

For each scenario:

- Allow users to configure assumptions.
- Identify potentially affected suppliers, shipments, and products.
- Estimate delays, inventory impact, and potential business consequences where data supports it.
- Compare baseline and simulated outcomes.
- Show risk changes and recommended mitigation strategies.
- Clearly distinguish simulated estimates from actual observed outcomes.

Build a supplier dependency graph to visualize connections and potential downstream effects.

Do not fabricate financial losses, supply-chain relationships, or simulation certainty. Document assumptions and limitations.

PHASE 8: TESTING, SECURITY AND DEPLOYMENT

Testing

- Unit testing.
- API integration testing.
- ML inference testing.
- Frontend testing.
- Database testing.
- Authentication and authorization testing.
- AI/RAG evaluation.
- Simulation validation.
- End-to-end testing.

Use Pytest for Python and suitable testing tools for Next.js.

Security

- Secure API keys and environment variables.
- Validate and sanitize inputs.
- Apply authentication and authorization.
- Protect database access.
- Add rate limiting where appropriate.
- Avoid exposing sensitive data.
- Configure CORS securely.

Deployment

- Dockerize backend and supporting services.
- Deploy frontend to Vercel or a suitable platform.
- Deploy backend to a compatible hosting provider.
- Use Supabase/PostgreSQL for database hosting.
- Configure environment variables.
- Set up GitHub-based deployment and CI/CD.
- Add health checks, logs, and error monitoring.
- Verify the deployed application end to end.

Do not commit secrets or credentials to GitHub.

FINAL PROJECT REQUIREMENTS

The final application must have:

1. A working frontend connected to the backend.
2. Real database integration.
3. Actual trained ML model integration.
4. Working prediction APIs.
5. Interactive global supply-chain dashboard.
6. Supplier and shipment risk intelligence.
7. Inventory forecasting where supported by data.
8. Weather and market intelligence integrations.
9. RAG-based AI copilot.
10. Functional multi-agent workflows.
11. Digital twin and scenario simulation.
12. Supplier dependency visualization.
13. Alerts and reports.
14. Authentication and security.
15. Automated tests.
16. Deployment documentation.

STRICT DEVELOPMENT INSTRUCTIONS

- Inspect existing code before making changes.
- Preserve working Phase 1–3 implementations.
- Do not overwrite or delete existing datasets and trained models.
- Do not use fake data or hardcoded predictions in the final application.
- Do not create buttons or modules that do not work.
- Connect every feature to its actual backend service.
- Clearly label unavailable integrations and incomplete features.
- Use modular, maintainable, documented code.
- Test each major module before integrating it.
- Maintain Git commits and update README documentation.
- Fix errors rather than hiding them.
- Never claim a feature is complete without testing it.

FINAL DELIVERY

When all phases are complete, provide:

- Complete source code.
- Updated project architecture.
- Working application.
- Database schema and migrations.
- API documentation.
- ML and AI integration documentation.
- Test results.
- Deployment instructions.
- Environment variable template.
- Final README.
- Known limitations and future improvements.

First inspect the existing repository and Phase 1–3 deliverables. Create an implementation plan, then execute Phases 4–8 in order without skipping dependencies.

You may proceed through all phases without asking for approval after each phase, but report progress, test results, and blockers clearly.

Final objective: Deliver a functional, tested, deployed, end-to-end AI-powered Global Supply Chain Risk Predictor—not just a UI prototype or collection of disconnected modules.