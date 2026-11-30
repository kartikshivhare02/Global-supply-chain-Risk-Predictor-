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
  predicted_default_risk?: number;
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

export interface ExecutiveSummary {
  kpi_metrics: {
    total_tracked_shipments: number;
    disruption_rate_pct: number;
    high_risk_consignments: number;
    active_suppliers_count: number;
    critical_suppliers_count: number;
    fleet_average_otif_pct: number;
    total_inventory_valuation_usd: number;
    at_risk_inventory_valuation_usd: number;
    unresolved_threat_alerts: number;
  };
  system_status: {
    ml_inference_engine: string;
    marine_weather_telemetry: string;
    geopolitical_news_nlp: string;
    digital_twin_nodes_active: number;
  };
}

export interface DisruptionAlertItem {
  id: string;
  alert_type: string;
  severity: string;
  title: string;
  description: string;
  affected_nodes: string[];
  is_resolved: boolean;
  created_at: string;
}

export interface WeatherCorridorItem {
  corridor_id: string;
  origin_port: string;
  destination_port: string;
  hazard_type: string;
  severity_level: string;
  wind_speed_knots: number;
  wave_height_meters: number;
  estimated_delay_hours: number;
  affected_routes_count: number;
}

export interface GeopoliticalNewsItem {
  event_id: string;
  headline: string;
  country_affected: string;
  risk_category: string;
  sentiment_score: number;
  goldstein_scale: number;
  impact_level: string;
  source_url: string;
  published_date: string;
}

export interface DependencyGraphNode {
  id: string;
  name: string;
  country: string;
  tier: string;
  risk_score: number;
  risk_category: string;
}

export interface DependencyGraphEdge {
  source: string;
  target: string;
  dependency_level: string;
  annual_spend_usd: number;
}

export interface SupplierDependencyGraph {
  nodes: DependencyGraphNode[];
  edges: DependencyGraphEdge[];
  bottleneck_suppliers: string[];
  systemic_risk_index: number;
}

export interface CopilotResponse {
  query: string;
  answer: string;
  citations: Array<{ source_title: string; section: string; relevance_score: number; snippet: string }>;
  recommended_actions: string[];
  confidence_score: number;
}
