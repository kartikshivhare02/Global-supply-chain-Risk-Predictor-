# Global Supply Chain Risk Predictor (GSCRP)
## Master Feature Dictionary

**Dataset**: `ml/datasets/processed/master_features_dataset.csv`  
**Total Records**: 50,000  
**Total Features**: 30  

---

| # | Feature Identifier | Data Type | Domain | Calculation / Source | Available at Prediction Time? | Business Meaning & Predictive Role |
|---|---|---|---|---|---|---|
| **1** | `order_date` | `datetime64[ns]` | Metadata | ISO-8601 order placement timestamp | Yes | Chronological index used for strict temporal train/val/test partitioning. |
| **2** | `shipping_mode` | `category` | Logistics | Selected carrier speed (`Standard Class`, `Second Class`, `First Class`, `Same Day`) | Yes | Carrier fulfillment tier determining promised SLA delivery windows. |
| **3** | `order_region` | `category` | Geographic | Destination region (e.g., `Western Europe`, `North America`, `East Asia`) | Yes | Regional destination capturing customs, port density, and inland logistics infrastructure. |
| **4** | `product_category` | `category` | Product | Classification (e.g., `Semiconductors`, `Consumer Electronics`, `Automotive`) | Yes | Cargo category reflecting fragility, temperature requirements, and handling sensitivity. |
| **5** | `port_congestion_level` | `category` | Port | Terminal congestion status (`Low`, `Medium`, `High`, `Severe`) | Yes | Nodal congestion level at primary gateway port of entry. |
| **6** | `distance_km` | `float64` | Geospatial | Great-circle Haversine distance between origin and destination ports | Yes | Transit distance exposing shipment to cumulative transit hazards. |
| **7** | `order_item_quantity` | `int64` | Transaction | Number of units in consignment ($1$ to $20+$) | Yes | Shipment physical volume; larger bulk orders take longer to de-consolidate. |
| **8** | `product_price` | `float64` | Financial | Unit selling price ($ USD) | Yes | High-value cargo receives higher handling scrutiny and expedited priority. |
| **9** | `total_order_value_usd` | `float64` | Financial | $\text{order\_item\_quantity} \times \text{product\_price}$ | Yes | Financial exposure associated with the shipment. |
| **10** | `order_profit_ratio` | `float64` | Financial | Operating margin ratio per order ($-0.40$ to $+0.50$) | Yes | High-margin consignments typically justify emergency buffer freight reallocation. |
| **11** | `scheduled_days` | `int64` | Logistics | Promised contractual fulfillment window in calendar days ($0$ to $5$) | Yes | Baseline SLA delivery target. |
| **12** | `shipping_mode_priority` | `float64` | Logistics | Numerical priority mapping: Same Day (4.0), First Class (3.0), etc. | Yes | Express ranking of carrier dispatch. |
| **13** | `congestion_severity_index` | `int64` | Port | Numerical ordinal mapping: Low (0), Medium (1), High (2), Severe (3) | Yes | Quantifies berth dwell friction at destination hubs. |
| **14** | `order_month` | `int64` | Temporal | Calendar month ($1$ to $12$) | Yes | Seasonal macro-demand and weather cycles. |
| **15** | `order_day_of_week` | `int64` | Temporal | Day of week ($0 = \text{Monday}$ to $6 = \text{Sunday}$) | Yes | Weekly warehouse dispatch rhythms and weekend customs closures. |
| **16** | `is_q4_peak_season` | `int64` | Temporal | Binary flag: $1$ if $\text{order\_month} \in \{10, 11, 12\}$ | Yes | Captures holiday shipping surges, container shortages, and peak freight rates. |
| **17** | `historical_region_delay_rate` | `float64` | Engineered | Expanding average delay rate in region up to $t-1$ | Yes (Shifted $t-1$) | Historical regional fulfillment friction without lookahead leakage. |
| **18** | `weather_hazard_index` | `float64` | Weather | Meteorological severity score ($0.0$ to $10.0$) along corridor | Yes | Satellite storm severity, swell heights, and gale wind intensity. |
| **19** | `supplier_otif_pct` | `float64` | Supplier | Historical On-Time In-Full compliance % ($55.0\%$ to $99.8\%$) | Yes | Vendor dispatch reliability track record. |
| **20** | `supplier_defect_ppm` | `float64` | Supplier | Quality defect rate in Parts Per Million | Yes | Vendor quality friction indicator. |
| **21** | `supplier_financial_score` | `float64` | Supplier | Altman Z-score financial health proxy ($0$ to $100$) | Yes | Financial stability indicator capturing insolvency/operational disruption risk. |
| **22** | `supplier_single_source` | `int64` | Supplier | Binary flag ($1$ if vendor is sole supplier of part) | Yes | Single point of failure (SPOF) indicator. |
| **23** | `supplier_lead_time_variance` | `float64` | Supplier | Standard deviation of historical manufacturing lead time | Yes | Manufacturing dispatch volatility. |
| **24** | `bunker_fuel_price_usd_ton` | `float64` | Economic | Spot price of VLSFO bunker fuel as of order placement | Yes (Merged As-of) | Direct cost pressure impacting vessel cruising speeds. |
| **25** | `bunker_fuel_30d_pct_change` | `float64` | Economic | Rolling 30-day percentage change in bunker fuel price | Yes (Backward Rolling) | Fuel price surge indicator. |
| **26** | `freight_volatility_index` | `float64` | Economic | 14-day rolling coefficient of variation of the Baltic Dry Index | Yes (Backward Rolling) | Macroeconomic freight capacity volatility. |
| **27** | `actual_days` | `int64` | Target | Actual calendar days taken to deliver shipment | **NO (Target Only)** | Ground-truth transit duration (Used to formulate targets; NEVER fed to $X$). |
| **28** | `delay_days` | `int64` | Target | $\max(0, \text{actual\_days} - \text{scheduled\_days})$ | **NO (Target Only)** | Continuous target for regression delay duration models. |
| **29** | `late_delivery_risk` | `int64` | Target | Binary flag indicating late delivery | **NO (Target Only)** | Direct DataCo target label. |
| **30** | `shipment_disrupted` | `int64` | Target | $\mathbb{I}(\text{actual\_days} > \text{scheduled\_days})$ | **NO (Target Only)** | Primary binary classification target. |
