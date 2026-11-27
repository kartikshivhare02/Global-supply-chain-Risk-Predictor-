export interface ShipmentPredictionPayload {
  shipping_mode: string;
  order_region: string;
  customer_country: string;
  order_item_quantity: number;
  product_category: string;
  product_price: number;
  order_profit_ratio: number;
  distance_km: number;
  weather_hazard_index: number;
  port_congestion_level: string;
}

export interface SHAPContribution {
  feature: string;
  value: string;
  attribution: number;
  direction: 'increases_risk' | 'decreases_risk';
}

export interface ShipmentPredictionResult {
  prediction_id: string;
  late_delivery_risk: boolean;
  risk_probability: number;
  severity_tier: string;
  confidence_interval: [number, number];
  top_risk_drivers: SHAPContribution[];
  base_value: number;
  recommendation: string;
}

export interface SupplierRecord {
  id: string;
  name: string;
  country: string;
  tier: string;
  otif_compliance: number;
  defect_ppm: number;
  financial_score: number;
  lead_time_days: number;
  composite_risk_score: number;
  risk_category: 'Low' | 'Medium' | 'High' | 'Critical';
}

export interface ForecastPoint {
  date: string;
  predicted_demand: number;
  lower_bound_95: number;
  upper_bound_95: number;
  projected_stock_level: number;
}

export interface InventoryForecastResult {
  sku: string;
  warehouse_id: string;
  current_stock: number;
  safety_stock_threshold: number;
  stockout_predicted: boolean;
  stockout_date?: string;
  days_until_stockout?: number;
  recommended_reorder_point: number;
  economic_order_quantity: number;
  forecast_trajectory: ForecastPoint[];
}

export interface SimulationResult {
  scenario_name: string;
  duration_days: number;
  delayed_shipments_count: number;
  critical_stockouts_count: number;
  estimated_revenue_at_risk_usd: number;
  additional_freight_cost_usd: number;
  mean_lead_time_increase_days: number;
  highest_impact_categories: string[];
  mitigation_strategies: string[];
}

