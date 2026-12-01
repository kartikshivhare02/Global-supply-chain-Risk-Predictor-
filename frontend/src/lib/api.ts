import {
  ShipmentPredictionPayload,
  ShipmentPredictionResult,
  SupplierRecord,
  InventoryForecastResult,
  SimulationResult,
  ExecutiveSummary,
  DisruptionAlertItem,
  WeatherCorridorItem,
  GeopoliticalNewsItem,
  SupplierDependencyGraph,
  CopilotResponse
} from '../types';

const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export async function getExecutiveSummary(): Promise<ExecutiveSummary> {
  const res = await fetch(`${API_BASE}/analytics/executive-summary`);
  if (!res.ok) throw new Error('Failed to fetch executive summary');
  return res.json();
}

export async function getDisruptionAlerts(): Promise<DisruptionAlertItem[]> {
  const res = await fetch(`${API_BASE}/analytics/alerts`);
  if (!res.ok) throw new Error('Failed to fetch alerts');
  return res.json();
}

export async function predictShipment(payload: ShipmentPredictionPayload): Promise<ShipmentPredictionResult> {
  const res = await fetch(`${API_BASE}/shipments/predict`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  if (!res.ok) throw new Error(`Prediction failed: ${res.statusText}`);
  return res.json();
}

export async function getShipmentSamples(): Promise<any[]> {
  const res = await fetch(`${API_BASE}/shipments/samples`);
  if (!res.ok) throw new Error('Failed to fetch sample shipments');
  return res.json();
}

export async function getSuppliers(): Promise<SupplierRecord[]> {
  const res = await fetch(`${API_BASE}/suppliers/list`);
  if (!res.ok) throw new Error('Failed to fetch suppliers');
  return res.json();
}

export async function getSupplierDependencyGraph(): Promise<SupplierDependencyGraph> {
  const res = await fetch(`${API_BASE}/suppliers/graph`);
  if (!res.ok) throw new Error('Failed to fetch supplier dependency graph');
  return res.json();
}

export async function forecastInventory(sku: string): Promise<InventoryForecastResult> {
  const res = await fetch(`${API_BASE}/inventory/forecast`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      sku,
      warehouse_id: 'WH-ROTTERDAM',
      current_stock: 280,
      safety_stock_threshold: 150,
      forecast_days: 30,
      lead_time_days: 14
    })
  });
  if (!res.ok) throw new Error('Failed to forecast inventory');
  return res.json();
}

export async function getWeatherCorridors(): Promise<WeatherCorridorItem[]> {
  const res = await fetch(`${API_BASE}/signals/weather-corridors`);
  if (!res.ok) throw new Error('Failed to fetch weather corridors');
  return res.json();
}

export async function getGeopoliticalNews(): Promise<GeopoliticalNewsItem[]> {
  const res = await fetch(`${API_BASE}/signals/geopolitical-news`);
  if (!res.ok) throw new Error('Failed to fetch geopolitical news');
  return res.json();
}

export async function runSimulation(scenario: any): Promise<SimulationResult> {
  const res = await fetch(`${API_BASE}/simulation/what-if`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(scenario)
  });
  if (!res.ok) throw new Error('Simulation execution failed');
  return res.json();
}

export async function chatWithCopilot(query: string, sessionId: string = 'default'): Promise<CopilotResponse> {
  const res = await fetch(`${API_BASE}/copilot/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query, session_id: sessionId })
  });
  if (!res.ok) throw new Error('Copilot response failed');
  return res.json();
}
