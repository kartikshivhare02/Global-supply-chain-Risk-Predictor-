'use client';

import React, { useState, useEffect } from 'react';
import {
  ShieldAlert,
  Globe,
  Boxes,
  Cpu,
  Network,
  Sliders,
  Bot,
  AlertTriangle,
  Ship,
  DollarSign,
  Building2,
  Play,
  TrendingUp,
  CloudRain,
  Compass,
  FileText,
  Activity,
  CheckCircle2,
  RefreshCw,
  Search,
  ChevronRight,
  Database,
  ExternalLink
} from 'lucide-react';
import {
  getExecutiveSummary,
  getDisruptionAlerts,
  predictShipment,
  getShipmentSamples,
  getSuppliers,
  getSupplierDependencyGraph,
  forecastInventory,
  getWeatherCorridors,
  getGeopoliticalNews,
  runSimulation,
  chatWithCopilot
} from '../lib/api';
import {
  ExecutiveSummary,
  DisruptionAlertItem,
  ShipmentPredictionResult,
  SupplierRecord,
  SupplierDependencyGraph,
  InventoryForecastResult,
  WeatherCorridorItem,
  GeopoliticalNewsItem,
  SimulationResult,
  CopilotResponse
} from '../types';

export default function Home() {
  const [activeTab, setActiveTab] = useState<
    'overview' | 'predictor' | 'suppliers' | 'inventory' | 'simulation' | 'signals' | 'copilot' | 'alerts'
  >('overview');

  // Overview / Executive State
  const [summary, setSummary] = useState<ExecutiveSummary | null>(null);
  const [alerts, setAlerts] = useState<DisruptionAlertItem[]>([]);
  const [loadingSummary, setLoadingSummary] = useState(true);

  // Predictor Form State
  const [shippingMode, setShippingMode] = useState('Standard Class');
  const [orderRegion, setOrderRegion] = useState('Western Europe');
  const [customerCountry, setCustomerCountry] = useState('United States');
  const [productCategory, setProductCategory] = useState('Consumer Electronics');
  const [portCongestion, setPortCongestion] = useState('High');
  const [distanceKm, setDistanceKm] = useState(7850);
  const [weatherHazard, setWeatherHazard] = useState(5.5);
  const [quantity, setQuantity] = useState(3);
  const [productPrice, setProductPrice] = useState(280.0);
  const [profitRatio, setProfitRatio] = useState(0.18);
  const [prediction, setPrediction] = useState<ShipmentPredictionResult | null>(null);
  const [predictLoading, setPredictLoading] = useState(false);
  const [sampleShipments, setSampleShipments] = useState<any[]>([]);

  // Suppliers & Graph State
  const [suppliers, setSuppliers] = useState<SupplierRecord[]>([]);
  const [depGraph, setDepGraph] = useState<SupplierDependencyGraph | null>(null);
  const [supplierSearch, setSupplierSearch] = useState('');

  // Inventory & Forecasting State
  const [inventory, setInventory] = useState<InventoryForecastResult | null>(null);
  const [selectedSku, setSelectedSku] = useState('SKU-SEMI-5501');
  const [invLoading, setInvLoading] = useState(false);

  // Weather & News Signals State
  const [weatherCorridors, setWeatherCorridors] = useState<WeatherCorridorItem[]>([]);
  const [geoNews, setGeoNews] = useState<GeopoliticalNewsItem[]>([]);

  // Simulation State
  const [simScenario, setSimScenario] = useState('Suez Canal Transit Blockage');
  const [simDuration, setSimDuration] = useState(14);
  const [simCapacity, setSimCapacity] = useState(80);
  const [simFuel, setSimFuel] = useState(18);
  const [simulation, setSimulation] = useState<SimulationResult | null>(null);
  const [simLoading, setSimLoading] = useState(false);

  // Copilot State
  const [copilotQuery, setCopilotQuery] = useState('');
  const [copilotLoading, setCopilotLoading] = useState(false);
  const [chatHistory, setChatHistory] = useState<
    Array<{ sender: 'user' | 'ai'; text: string; citations?: any[]; actions?: string[] }>
  >([
    {
      sender: 'ai',
      text: 'Hello! I am your AI Supply Chain Copilot grounded on enterprise SOPs, carrier contracts, and predictive telemetry. Ask me about container diversions, semiconductor buffers, or supplier risks.'
    }
  ]);

  // Initial Load
  useEffect(() => {
    loadDashboardData();
  }, []);

  async function loadDashboardData() {
    setLoadingSummary(true);
    try {
      const [sumData, alertData, supData, graphData, samples, weatherData, newsData] = await Promise.all([
        getExecutiveSummary().catch(() => null),
        getDisruptionAlerts().catch(() => []),
        getSuppliers().catch(() => []),
        getSupplierDependencyGraph().catch(() => null),
        getShipmentSamples().catch(() => []),
        getWeatherCorridors().catch(() => []),
        getGeopoliticalNews().catch(() => [])
      ]);
      if (sumData) setSummary(sumData);
      setAlerts(alertData);
      setSuppliers(supData);
      setDepGraph(graphData);
      setSampleShipments(samples);
      setWeatherCorridors(weatherData);
      setGeoNews(newsData);
      loadInventoryForecast('SKU-SEMI-5501');
    } catch (err) {
      console.error('Initial load error:', err);
    } finally {
      setLoadingSummary(false);
    }
  }

  async function handlePredict(e: React.FormEvent) {
    e.preventDefault();
    setPredictLoading(true);
    try {
      const res = await predictShipment({
        shipping_mode: shippingMode,
        order_region: orderRegion,
        customer_country: customerCountry,
        order_item_quantity: quantity,
        product_category: productCategory,
        product_price: productPrice,
        order_profit_ratio: profitRatio,
        distance_km: distanceKm,
        weather_hazard_index: weatherHazard,
        port_congestion_level: portCongestion
      });
      setPrediction(res);
    } catch (err) {
      console.error(err);
      alert('Prediction request failed. Ensure backend is running.');
    } finally {
      setPredictLoading(false);
    }
  }

  async function loadInventoryForecast(sku: string) {
    setSelectedSku(sku);
    setInvLoading(true);
    try {
      const res = await forecastInventory(sku);
      setInventory(res);
    } catch (err) {
      console.error(err);
    } finally {
      setInvLoading(false);
    }
  }

  async function handleRunSimulation() {
    setSimLoading(true);
    try {
      const res = await runSimulation({
        scenario_name: simScenario,
        disrupted_nodes: ['Port of Suez', 'Port of Rotterdam'],
        duration_days: simDuration,
        capacity_reduction_pct: simCapacity,
        fuel_price_surge_pct: simFuel,
        reroute_available: true
      });
      setSimulation(res);
    } catch (err) {
      console.error(err);
    } finally {
      setSimLoading(false);
    }
  }

  async function handleSendCopilot(e: React.FormEvent) {
    e.preventDefault();
    if (!copilotQuery.trim() || copilotLoading) return;
    const q = copilotQuery;
    setCopilotQuery('');
    setChatHistory((prev) => [...prev, { sender: 'user', text: q }]);
    setCopilotLoading(true);
    try {
      const res = await chatWithCopilot(q);
      setChatHistory((prev) => [
        ...prev,
        {
          sender: 'ai',
          text: res.answer,
          citations: res.citations,
          actions: res.recommended_actions
        }
      ]);
    } catch (err) {
      setChatHistory((prev) => [
        ...prev,
        {
          sender: 'ai',
          text: 'Unable to process query at this time. Please verify backend connection.'
        }
      ]);
    } finally {
      setCopilotLoading(false);
    }
  }

  return (
    <div className="flex h-screen bg-slate-950 text-slate-100 font-sans overflow-hidden">
      {/* Sidebar Navigation */}
      <aside className="w-64 bg-slate-900 border-r border-slate-800 flex flex-col justify-between shrink-0">
        <div>
          <div className="p-5 border-b border-slate-800 flex items-center space-x-3">
            <div className="p-2 bg-blue-600/20 text-blue-400 rounded-lg border border-blue-500/30">
              <Compass className="w-6 h-6 animate-pulse" />
            </div>
            <div>
              <h1 className="font-bold text-sm tracking-wide text-white">GSCRP ENTERPRISE</h1>
              <p className="text-xs text-slate-400">Risk & AI Forecaster</p>
            </div>
          </div>

          <nav className="p-3 space-y-1">
            <button
              onClick={() => setActiveTab('overview')}
              className={`w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                activeTab === 'overview'
                  ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/20'
                  : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
              }`}
            >
              <Activity className="w-4 h-4" />
              <span>Executive Overview</span>
            </button>

            <button
              onClick={() => setActiveTab('predictor')}
              className={`w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                activeTab === 'predictor'
                  ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/20'
                  : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
              }`}
            >
              <Ship className="w-4 h-4" />
              <span>Disruption Predictor</span>
            </button>

            <button
              onClick={() => setActiveTab('suppliers')}
              className={`w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                activeTab === 'suppliers'
                  ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/20'
                  : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
              }`}
            >
              <Building2 className="w-4 h-4" />
              <span>Supplier Intelligence</span>
            </button>

            <button
              onClick={() => setActiveTab('inventory')}
              className={`w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                activeTab === 'inventory'
                  ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/20'
                  : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
              }`}
            >
              <Boxes className="w-4 h-4" />
              <span>Demand & Stockouts</span>
            </button>

            <button
              onClick={() => setActiveTab('signals')}
              className={`w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                activeTab === 'signals'
                  ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/20'
                  : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
              }`}
            >
              <Globe className="w-4 h-4" />
              <span>Weather & News Telemetry</span>
            </button>

            <button
              onClick={() => setActiveTab('simulation')}
              className={`w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                activeTab === 'simulation'
                  ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/20'
                  : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
              }`}
            >
              <Sliders className="w-4 h-4" />
              <span>Digital Twin Sandbox</span>
            </button>

            <button
              onClick={() => setActiveTab('copilot')}
              className={`w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                activeTab === 'copilot'
                  ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/20'
                  : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
              }`}
            >
              <Bot className="w-4 h-4" />
              <span>AI Copilot & Swarm</span>
            </button>

            <button
              onClick={() => setActiveTab('alerts')}
              className={`w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                activeTab === 'alerts'
                  ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/20'
                  : 'text-slate-400 hover:bg-slate-800/60 hover:text-slate-200'
              }`}
            >
              <AlertTriangle className="w-4 h-4" />
              <span>Active Threat Alerts</span>
              {alerts.length > 0 && (
                <span className="ml-auto px-1.5 py-0.5 text-xs bg-red-500/20 text-red-400 rounded-full border border-red-500/40">
                  {alerts.length}
                </span>
              )}
            </button>
          </nav>
        </div>

        {/* Engine Diagnostics Footnote */}
        <div className="p-4 border-t border-slate-800 text-xs text-slate-400 space-y-2">
          <div className="flex items-center justify-between">
            <span className="flex items-center space-x-1.5">
              <span className="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
              <span className="text-slate-300 font-medium">FastAPI Engine</span>
            </span>
            <span className="text-emerald-400 font-mono">ONLINE</span>
          </div>
          <div className="text-[11px] text-slate-500">
            Model: <span className="text-slate-400">XGBoost + TreeSHAP</span>
          </div>
          <div className="text-[11px] text-slate-500">
            Database: <span className="text-slate-400">PostgreSQL / SQLite</span>
          </div>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 flex flex-col overflow-y-auto">
        {/* Top Header Bar */}
        <header className="h-16 border-b border-slate-800 bg-slate-900/40 backdrop-blur px-8 flex items-center justify-between shrink-0">
          <div className="flex items-center space-x-4">
            <h2 className="text-lg font-semibold text-white capitalize">
              {activeTab === 'overview'
                ? 'Global Supply Chain Operations Command Center'
                : activeTab === 'predictor'
                ? 'Shipment Disruption & TreeSHAP Attribution'
                : activeTab === 'suppliers'
                ? 'Supplier Risk & Multi-Tier Dependency Graph'
                : activeTab === 'inventory'
                ? 'Autoregressive Demand Forecasting & Stockout Sizing'
                : activeTab === 'signals'
                ? 'Maritime Weather Corridors & Geopolitical NLP'
                : activeTab === 'simulation'
                ? 'Digital Twin Monte Carlo Stress Sandbox'
                : activeTab === 'copilot'
                ? 'AI Supply Chain Copilot & Multi-Agent Swarm'
                : 'Active System Threat Advisories'}
            </h2>
          </div>

          <div className="flex items-center space-x-3">
            <button
              onClick={loadDashboardData}
              className="flex items-center space-x-1.5 px-3 py-1.5 text-xs bg-slate-800 hover:bg-slate-700 text-slate-200 rounded-md border border-slate-700 transition"
            >
              <RefreshCw className="w-3.5 h-3.5" />
              <span>Refresh Telemetry</span>
            </button>
            <span className="px-2.5 py-1 text-xs rounded-full bg-blue-500/10 text-blue-400 border border-blue-500/20 font-medium">
              v1.0.0 Production Candidate
            </span>
          </div>
        </header>

        {/* Tab 1: Executive Overview */}
        {activeTab === 'overview' && (
          <div className="p-8 space-y-8">
            {/* KPI Cards */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-5">
              <div className="bg-slate-900/60 border border-slate-800 p-5 rounded-xl">
                <div className="flex items-center justify-between text-slate-400 text-xs font-medium">
                  <span>TRACKED SHIPMENTS</span>
                  <Ship className="w-4 h-4 text-blue-400" />
                </div>
                <div className="mt-2 text-2xl font-bold text-white">
                  {summary ? summary.kpi_metrics.total_tracked_shipments.toLocaleString() : '1,250'}
                </div>
                <div className="mt-1 text-xs text-amber-400 flex items-center space-x-1">
                  <span>Disruption Baseline: {summary ? summary.kpi_metrics.disruption_rate_pct : '27.7'}%</span>
                </div>
              </div>

              <div className="bg-slate-900/60 border border-slate-800 p-5 rounded-xl">
                <div className="flex items-center justify-between text-slate-400 text-xs font-medium">
                  <span>HIGH-RISK SHIPMENTS</span>
                  <ShieldAlert className="w-4 h-4 text-rose-400" />
                </div>
                <div className="mt-2 text-2xl font-bold text-rose-400">
                  {summary ? summary.kpi_metrics.high_risk_consignments : '342'}
                </div>
                <div className="mt-1 text-xs text-slate-400">Delay probability &gt; 55%</div>
              </div>

              <div className="bg-slate-900/60 border border-slate-800 p-5 rounded-xl">
                <div className="flex items-center justify-between text-slate-400 text-xs font-medium">
                  <span>SUPPLIERS EVALUATED</span>
                  <Building2 className="w-4 h-4 text-emerald-400" />
                </div>
                <div className="mt-2 text-2xl font-bold text-white">
                  {summary ? summary.kpi_metrics.active_suppliers_count : '1,250'}
                </div>
                <div className="mt-1 text-xs text-emerald-400">
                  Fleet OTIF Avg: {summary ? summary.kpi_metrics.fleet_average_otif_pct : '92.4'}%
                </div>
              </div>

              <div className="bg-slate-900/60 border border-slate-800 p-5 rounded-xl">
                <div className="flex items-center justify-between text-slate-400 text-xs font-medium">
                  <span>AT-RISK INVENTORY</span>
                  <DollarSign className="w-4 h-4 text-amber-400" />
                </div>
                <div className="mt-2 text-2xl font-bold text-amber-400">
                  ${summary ? (summary.kpi_metrics.at_risk_inventory_valuation_usd / 1000).toFixed(0) : '182'}k
                </div>
                <div className="mt-1 text-xs text-slate-400">Below safety threshold</div>
              </div>
            </div>

            {/* Live Threat Banner */}
            {alerts.length > 0 && (
              <div className="bg-gradient-to-r from-red-950/40 via-slate-900 to-slate-900 border border-red-500/30 rounded-xl p-5">
                <div className="flex items-start space-x-4">
                  <div className="p-2 bg-red-500/20 text-red-400 rounded-lg">
                    <AlertTriangle className="w-5 h-5 animate-pulse" />
                  </div>
                  <div className="flex-1">
                    <div className="flex items-center space-x-2">
                      <span className="px-2 py-0.5 text-xs font-semibold rounded bg-red-500/20 text-red-400 border border-red-500/30">
                        {alerts[0].severity}
                      </span>
                      <h4 className="text-sm font-semibold text-white">{alerts[0].title}</h4>
                    </div>
                    <p className="mt-1 text-xs text-slate-300 leading-relaxed">{alerts[0].description}</p>
                    <div className="mt-2 flex flex-wrap gap-2">
                      {alerts[0].affected_nodes.map((node, i) => (
                        <span key={i} className="text-[11px] px-2 py-0.5 rounded bg-slate-800 text-slate-400 border border-slate-700">
                          {node}
                        </span>
                      ))}
                    </div>
                  </div>
                  <button
                    onClick={() => setActiveTab('alerts')}
                    className="px-3 py-1.5 text-xs font-medium bg-red-500/20 hover:bg-red-500/30 text-red-300 rounded-md border border-red-500/40 transition"
                  >
                    View All Threats ({alerts.length})
                  </button>
                </div>
              </div>
            )}

            {/* Quick Overview Grid: Weather + News */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
                <div className="flex items-center justify-between pb-4 border-b border-slate-800">
                  <h3 className="text-sm font-semibold text-white flex items-center space-x-2">
                    <CloudRain className="w-4 h-4 text-blue-400" />
                    <span>Critical Marine Corridors</span>
                  </h3>
                  <button onClick={() => setActiveTab('signals')} className="text-xs text-blue-400 hover:underline">
                    View GIS Map
                  </button>
                </div>
                <div className="mt-4 space-y-3">
                  {weatherCorridors.slice(0, 3).map((w, idx) => (
                    <div key={idx} className="p-3 bg-slate-800/40 border border-slate-800 rounded-lg flex items-center justify-between">
                      <div>
                        <div className="text-xs font-medium text-white">
                          {w.origin_port} → {w.destination_port}
                        </div>
                        <div className="text-xs text-slate-400 mt-0.5">
                          {w.hazard_type} • Wave: {w.wave_height_meters}m • Wind: {w.wind_speed_knots} kts
                        </div>
                      </div>
                      <div className="text-right">
                        <span className="text-xs font-semibold text-rose-400">+{w.estimated_delay_hours}h</span>
                        <div className="text-[10px] text-slate-500">{w.affected_routes_count} routes</div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
                <div className="flex items-center justify-between pb-4 border-b border-slate-800">
                  <h3 className="text-sm font-semibold text-white flex items-center space-x-2">
                    <Globe className="w-4 h-4 text-purple-400" />
                    <span>GDELT Geopolitical News Signals</span>
                  </h3>
                  <button onClick={() => setActiveTab('signals')} className="text-xs text-purple-400 hover:underline">
                    All News
                  </button>
                </div>
                <div className="mt-4 space-y-3">
                  {geoNews.slice(0, 3).map((n, idx) => (
                    <div key={idx} className="p-3 bg-slate-800/40 border border-slate-800 rounded-lg">
                      <div className="flex items-center justify-between text-xs">
                        <span className="font-semibold text-amber-400">{n.risk_category}</span>
                        <span className="text-slate-500">{n.country_affected}</span>
                      </div>
                      <p className="text-xs text-slate-300 mt-1 line-clamp-2">{n.headline}</p>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Tab 2: Disruption Predictor & SHAP */}
        {activeTab === 'predictor' && (
          <div className="p-8 space-y-8">
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
              {/* Form Input */}
              <div className="lg:col-span-5 bg-slate-900/60 border border-slate-800 rounded-xl p-6">
                <h3 className="text-sm font-semibold text-white pb-3 border-b border-slate-800 flex items-center space-x-2">
                  <Sliders className="w-4 h-4 text-blue-400" />
                  <span>Consignment Telemetry Inputs</span>
                </h3>

                <form onSubmit={handlePredict} className="mt-4 space-y-4 text-xs">
                  <div>
                    <label className="text-slate-400 block mb-1">Shipping Mode</label>
                    <select
                      value={shippingMode}
                      onChange={(e) => setShippingMode(e.target.value)}
                      className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                    >
                      <option>Standard Class</option>
                      <option>Second Class</option>
                      <option>First Class</option>
                      <option>Same Day</option>
                    </select>
                  </div>

                  <div className="grid grid-cols-2 gap-3">
                    <div>
                      <label className="text-slate-400 block mb-1">Destination Region</label>
                      <select
                        value={orderRegion}
                        onChange={(e) => setOrderRegion(e.target.value)}
                        className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                      >
                        <option>Western Europe</option>
                        <option>North America</option>
                        <option>East Asia</option>
                        <option>South Asia</option>
                        <option>Middle East</option>
                      </select>
                    </div>

                    <div>
                      <label className="text-slate-400 block mb-1">Port Congestion</label>
                      <select
                        value={portCongestion}
                        onChange={(e) => setPortCongestion(e.target.value)}
                        className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                      >
                        <option>Low</option>
                        <option>Medium</option>
                        <option>High</option>
                        <option>Severe</option>
                      </select>
                    </div>
                  </div>

                  <div className="grid grid-cols-2 gap-3">
                    <div>
                      <label className="text-slate-400 block mb-1">Distance (km)</label>
                      <input
                        type="number"
                        value={distanceKm}
                        onChange={(e) => setDistanceKm(Number(e.target.value))}
                        className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                      />
                    </div>
                    <div>
                      <label className="text-slate-400 block mb-1">Weather Hazard (0-10)</label>
                      <input
                        type="number"
                        step="0.1"
                        value={weatherHazard}
                        onChange={(e) => setWeatherHazard(Number(e.target.value))}
                        className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                      />
                    </div>
                  </div>

                  <div className="grid grid-cols-2 gap-3">
                    <div>
                      <label className="text-slate-400 block mb-1">Order Quantity</label>
                      <input
                        type="number"
                        value={quantity}
                        onChange={(e) => setQuantity(Number(e.target.value))}
                        className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                      />
                    </div>
                    <div>
                      <label className="text-slate-400 block mb-1">Unit Price ($)</label>
                      <input
                        type="number"
                        value={productPrice}
                        onChange={(e) => setProductPrice(Number(e.target.value))}
                        className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                      />
                    </div>
                  </div>

                  <button
                    type="submit"
                    disabled={predictLoading}
                    className="w-full mt-4 bg-blue-600 hover:bg-blue-500 text-white font-medium py-2.5 rounded-lg transition shadow-lg shadow-blue-500/20 flex items-center justify-center space-x-2"
                  >
                    {predictLoading ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4" />}
                    <span>Execute Machine Learning Inference</span>
                  </button>
                </form>
              </div>

              {/* Prediction Results & TreeSHAP Waterfall */}
              <div className="lg:col-span-7 space-y-6">
                {prediction ? (
                  <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6 space-y-5">
                    <div className="flex items-center justify-between pb-3 border-b border-slate-800">
                      <div>
                        <span className="text-xs text-slate-400">Disruption Probability</span>
                        <div className="text-3xl font-bold text-white mt-1">
                          {(prediction.risk_probability * 100).toFixed(1)}%
                        </div>
                      </div>
                      <div className="text-right">
                        <span
                          className={`px-3 py-1 text-xs font-bold rounded-full border ${
                            prediction.late_delivery_risk
                              ? 'bg-rose-500/20 text-rose-400 border-rose-500/40'
                              : 'bg-emerald-500/20 text-emerald-400 border-emerald-500/40'
                          }`}
                        >
                          {prediction.severity_tier}
                        </span>
                        <div className="text-xs text-slate-400 mt-1">
                          95% CI: [{(prediction.confidence_interval[0] * 100).toFixed(0)}% -{' '}
                          {(prediction.confidence_interval[1] * 100).toFixed(0)}%]
                        </div>
                      </div>
                    </div>

                    {/* Operational Recommendation */}
                    <div className="p-3 bg-blue-950/30 border border-blue-500/30 rounded-lg text-xs text-blue-200">
                      <strong className="text-blue-300">Prescriptive Action:</strong> {prediction.recommendation}
                    </div>

                    {/* TreeSHAP Feature Attribution Waterfall */}
                    <div>
                      <h4 className="text-xs font-semibold text-slate-300 mb-3 flex items-center space-x-1.5">
                        <Cpu className="w-4 h-4 text-emerald-400" />
                        <span>TreeSHAP Exact Local Feature Attributions (Shapley Values)</span>
                      </h4>
                      <div className="space-y-2">
                        {prediction.top_risk_drivers.map((drv, i) => (
                          <div key={i} className="text-xs bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
                            <div className="flex items-center justify-between">
                              <span className="font-mono text-slate-300">{drv.feature}</span>
                              <span
                                className={`font-semibold ${
                                  drv.direction === 'increases_risk' ? 'text-rose-400' : 'text-emerald-400'
                                }`}
                              >
                                {drv.attribution > 0 ? `+${drv.attribution}` : drv.attribution}
                              </span>
                            </div>
                            <div className="w-full bg-slate-700 h-1.5 rounded-full mt-1.5 overflow-hidden">
                              <div
                                className={`h-full ${
                                  drv.direction === 'increases_risk' ? 'bg-rose-500' : 'bg-emerald-500'
                                }`}
                                style={{ width: `${Math.min(100, Math.abs(drv.attribution) * 300)}%` }}
                              ></div>
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  </div>
                ) : (
                  <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-12 text-center text-slate-400 space-y-3">
                    <Ship className="w-12 h-12 text-slate-600 mx-auto" />
                    <h4 className="text-sm font-medium text-white">No Active Prediction Loaded</h4>
                    <p className="text-xs max-w-sm mx-auto">
                      Adjust consignment parameters on the left and execute inference to view calibrated XGBoost delay
                      probabilities and local TreeSHAP explanations.
                    </p>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* Tab 3: Suppliers & Dependency Graph */}
        {activeTab === 'suppliers' && (
          <div className="p-8 space-y-8">
            {/* Dependency Graph Summary Banner */}
            {depGraph && (
              <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
                <div className="flex items-center justify-between pb-4 border-b border-slate-800">
                  <h3 className="text-sm font-semibold text-white flex items-center space-x-2">
                    <Network className="w-4 h-4 text-blue-400" />
                    <span>Multi-Tier Supplier Dependency & Cascading Bottlenecks (NetworkX)</span>
                  </h3>
                  <span className="text-xs text-amber-400 font-medium">
                    Systemic Vulnerability Index: {depGraph.systemic_risk_index}/100
                  </span>
                </div>
                <div className="mt-4 grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
                  <div className="p-4 bg-slate-800/40 rounded-lg border border-slate-800">
                    <h4 className="font-semibold text-slate-300">Identified Single-Points-of-Failure:</h4>
                    <ul className="mt-2 space-y-1 text-slate-400">
                      {depGraph.bottleneck_suppliers.map((b, i) => (
                        <li key={i} className="flex items-center space-x-1.5 text-rose-400">
                          <span>•</span>
                          <span>{b}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                  <div className="p-4 bg-slate-800/40 rounded-lg border border-slate-800">
                    <h4 className="font-semibold text-slate-300">Critical Upstream Supply Links:</h4>
                    <div className="mt-2 space-y-1 text-slate-400">
                      {depGraph.edges.slice(0, 3).map((e, i) => (
                        <div key={i} className="flex justify-between">
                          <span>
                            {e.source} → {e.target}
                          </span>
                          <span className="text-slate-300">${(e.annual_spend_usd / 1e6).toFixed(1)}M/yr</span>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Suppliers Table */}
            <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
              <div className="flex items-center justify-between pb-4 border-b border-slate-800">
                <h3 className="text-sm font-semibold text-white">Evaluated Suppliers ({suppliers.length})</h3>
                <div className="relative">
                  <Search className="w-4 h-4 absolute left-3 top-2.5 text-slate-500" />
                  <input
                    type="text"
                    placeholder="Search supplier..."
                    value={supplierSearch}
                    onChange={(e) => setSupplierSearch(e.target.value)}
                    className="pl-9 pr-4 py-1.5 text-xs bg-slate-800 border border-slate-700 rounded-lg text-white"
                  />
                </div>
              </div>

              <div className="overflow-x-auto mt-4">
                <table className="w-full text-left text-xs text-slate-300">
                  <thead className="bg-slate-800/60 text-slate-400 text-[11px] uppercase">
                    <tr>
                      <th className="py-2.5 px-4">Supplier</th>
                      <th className="py-2.5 px-4">Tier</th>
                      <th className="py-2.5 px-4">Country</th>
                      <th className="py-2.5 px-4">OTIF</th>
                      <th className="py-2.5 px-4">Defect PPM</th>
                      <th className="py-2.5 px-4">Composite Risk</th>
                      <th className="py-2.5 px-4">Risk Level</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800">
                    {suppliers
                      .filter((s) => s.name.toLowerCase().includes(supplierSearch.toLowerCase()))
                      .map((sup, idx) => (
                        <tr key={idx} className="hover:bg-slate-800/40">
                          <td className="py-3 px-4 font-medium text-white">{sup.name}</td>
                          <td className="py-3 px-4">{sup.tier}</td>
                          <td className="py-3 px-4">{sup.country}</td>
                          <td className="py-3 px-4 text-emerald-400 font-semibold">{sup.otif_compliance}%</td>
                          <td className="py-3 px-4">{sup.defect_ppm}</td>
                          <td className="py-3 px-4 font-mono">{sup.composite_risk_score}</td>
                          <td className="py-3 px-4">
                            <span
                              className={`px-2 py-0.5 rounded text-[11px] font-semibold ${
                                sup.risk_category === 'Critical'
                                  ? 'bg-rose-500/20 text-rose-400 border border-rose-500/30'
                                  : sup.risk_category === 'High'
                                  ? 'bg-amber-500/20 text-amber-400 border border-amber-500/30'
                                  : 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30'
                              }`}
                            >
                              {sup.risk_category}
                            </span>
                          </td>
                        </tr>
                      ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        )}

        {/* Tab 4: Inventory & Demand Forecasting */}
        {activeTab === 'inventory' && (
          <div className="p-8 space-y-8">
            <div className="flex items-center space-x-3">
              {['SKU-SEMI-5501', 'SKU-BATT-8820', 'SKU-MEM-3304', 'SKU-CHIP-9901'].map((sku) => (
                <button
                  key={sku}
                  onClick={() => loadInventoryForecast(sku)}
                  className={`px-3 py-1.5 rounded-lg text-xs font-medium transition ${
                    selectedSku === sku
                      ? 'bg-blue-600 text-white shadow'
                      : 'bg-slate-900 border border-slate-800 text-slate-400 hover:text-white'
                  }`}
                >
                  {sku}
                </button>
              ))}
            </div>

            {inventory && (
              <div className="grid grid-cols-1 md:grid-cols-4 gap-5">
                <div className="bg-slate-900/60 border border-slate-800 p-5 rounded-xl">
                  <div className="text-xs text-slate-400">Current Stock</div>
                  <div className="text-2xl font-bold text-white mt-1">{inventory.current_stock} units</div>
                  <div className="text-xs text-slate-500 mt-1">Safety Threshold: {inventory.safety_stock_threshold}</div>
                </div>

                <div className="bg-slate-900/60 border border-slate-800 p-5 rounded-xl">
                  <div className="text-xs text-slate-400">Dynamic Reorder Point (ROP)</div>
                  <div className="text-2xl font-bold text-blue-400 mt-1">{inventory.recommended_reorder_point} units</div>
                  <div className="text-xs text-blue-300 mt-1">Recommended Reorder Level</div>
                </div>

                <div className="bg-slate-900/60 border border-slate-800 p-5 rounded-xl">
                  <div className="text-xs text-slate-400">Economic Order Quantity (EOQ)</div>
                  <div className="text-2xl font-bold text-emerald-400 mt-1">{inventory.economic_order_quantity} units</div>
                  <div className="text-xs text-emerald-300 mt-1">Wilson Minimum Cost Lot</div>
                </div>

                <div className="bg-slate-900/60 border border-slate-800 p-5 rounded-xl">
                  <div className="text-xs text-slate-400">Stockout Risk</div>
                  <div
                    className={`text-2xl font-bold mt-1 ${
                      inventory.stockout_predicted ? 'text-rose-400' : 'text-emerald-400'
                    }`}
                  >
                    {inventory.stockout_predicted ? `In ${inventory.days_until_stockout} Days` : 'Zero Risk'}
                  </div>
                  <div className="text-xs text-slate-500 mt-1">
                    {inventory.stockout_predicted ? `Expected: ${inventory.stockout_date}` : 'Adequate 30-Day Buffer'}
                  </div>
                </div>
              </div>
            )}

            {/* Demand Forecast Trajectory */}
            {inventory && (
              <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
                <h3 className="text-sm font-semibold text-white mb-4">
                  Autoregressive LightGBM Forward 30-Day Demand Forecast
                </h3>
                <div className="space-y-2">
                  {inventory.forecast_trajectory.slice(0, 7).map((pt, i) => (
                    <div key={i} className="flex items-center justify-between text-xs p-2.5 bg-slate-800/40 rounded-lg">
                      <span className="font-mono text-slate-300">{pt.date}</span>
                      <span className="text-white font-medium">Predicted: {pt.predicted_demand} units</span>
                      <span className="text-slate-400">
                        95% Band: [{pt.lower_bound_95} - {pt.upper_bound_95}]
                      </span>
                      <span
                        className={`font-semibold ${
                          pt.projected_stock_level < inventory.safety_stock_threshold
                            ? 'text-rose-400'
                            : 'text-slate-300'
                        }`}
                      >
                        Projected Stock: {pt.projected_stock_level}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}

        {/* Tab 5: Signals (Weather & News) */}
        {activeTab === 'signals' && (
          <div className="p-8 space-y-8">
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
              <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
                <h3 className="text-sm font-semibold text-white mb-4 flex items-center space-x-2">
                  <CloudRain className="w-4 h-4 text-blue-400" />
                  <span>Monitored Marine Weather Corridors (Open-Meteo)</span>
                </h3>
                <div className="space-y-3">
                  {weatherCorridors.map((w, idx) => (
                    <div key={idx} className="p-4 bg-slate-800/40 border border-slate-800 rounded-lg space-y-2">
                      <div className="flex justify-between items-center text-xs">
                        <span className="font-semibold text-white">
                          {w.origin_port} → {w.destination_port}
                        </span>
                        <span className="px-2 py-0.5 rounded text-[11px] bg-rose-500/20 text-rose-400 border border-rose-500/30">
                          {w.severity_level}
                        </span>
                      </div>
                      <div className="text-xs text-slate-300">{w.hazard_type}</div>
                      <div className="flex justify-between text-xs text-slate-400 pt-1 border-t border-slate-800">
                        <span>Wave: {w.wave_height_meters}m</span>
                        <span>Wind: {w.wind_speed_knots} kts</span>
                        <span className="text-rose-400 font-semibold">+{w.estimated_delay_hours}h Transit Lag</span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
                <h3 className="text-sm font-semibold text-white mb-4 flex items-center space-x-2">
                  <Globe className="w-4 h-4 text-purple-400" />
                  <span>GDELT 2.0 Real-Time Geopolitical Supply News</span>
                </h3>
                <div className="space-y-3">
                  {geoNews.map((n, idx) => (
                    <div key={idx} className="p-4 bg-slate-800/40 border border-slate-800 rounded-lg space-y-2">
                      <div className="flex justify-between text-xs">
                        <span className="px-2 py-0.5 rounded bg-purple-500/20 text-purple-400 border border-purple-500/30 font-semibold">
                          {n.risk_category}
                        </span>
                        <span className="text-slate-400">{n.country_affected}</span>
                      </div>
                      <p className="text-xs text-white font-medium leading-relaxed">{n.headline}</p>
                      <div className="flex justify-between text-[11px] text-slate-500 pt-1">
                        <span>Sentiment: {n.sentiment_score}</span>
                        <span>Goldstein: {n.goldstein_scale}</span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Tab 6: Digital Twin Simulation */}
        {activeTab === 'simulation' && (
          <div className="p-8 space-y-8">
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
              <div className="lg:col-span-4 bg-slate-900/60 border border-slate-800 rounded-xl p-6">
                <h3 className="text-sm font-semibold text-white pb-3 border-b border-slate-800 flex items-center space-x-2">
                  <Sliders className="w-4 h-4 text-amber-400" />
                  <span>Stress Test Configuration</span>
                </h3>

                <div className="mt-4 space-y-4 text-xs">
                  <div>
                    <label className="text-slate-400 block mb-1">Scenario Title</label>
                    <input
                      type="text"
                      value={simScenario}
                      onChange={(e) => setSimScenario(e.target.value)}
                      className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                    />
                  </div>

                  <div>
                    <label className="text-slate-400 block mb-1">Disruption Duration (Days)</label>
                    <input
                      type="number"
                      value={simDuration}
                      onChange={(e) => setSimDuration(Number(e.target.value))}
                      className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                    />
                  </div>

                  <div>
                    <label className="text-slate-400 block mb-1">Capacity Degradation (%)</label>
                    <input
                      type="number"
                      value={simCapacity}
                      onChange={(e) => setSimCapacity(Number(e.target.value))}
                      className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                    />
                  </div>

                  <div>
                    <label className="text-slate-400 block mb-1">Bunker Fuel Surcharge (%)</label>
                    <input
                      type="number"
                      value={simFuel}
                      onChange={(e) => setSimFuel(Number(e.target.value))}
                      className="w-full bg-slate-800 border border-slate-700 rounded-lg px-3 py-2 text-white"
                    />
                  </div>

                  <button
                    onClick={handleRunSimulation}
                    disabled={simLoading}
                    className="w-full mt-4 bg-amber-600 hover:bg-amber-500 text-white font-medium py-2.5 rounded-lg transition shadow-lg shadow-amber-500/20 flex items-center justify-center space-x-2"
                  >
                    {simLoading ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4" />}
                    <span>Run Monte Carlo Simulation</span>
                  </button>
                </div>
              </div>

              <div className="lg:col-span-8">
                {simulation ? (
                  <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6 space-y-6">
                    <div className="flex justify-between items-center pb-4 border-b border-slate-800">
                      <div>
                        <h4 className="text-base font-bold text-white">{simulation.scenario_name}</h4>
                        <span className="text-xs text-slate-400">Duration: {simulation.duration_days} Days Simulated</span>
                      </div>
                      <span className="px-3 py-1 text-xs font-semibold rounded bg-amber-500/20 text-amber-400 border border-amber-500/30">
                        Stress Test Completed
                      </span>
                    </div>

                    <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-xs">
                      <div className="p-3 bg-slate-800/40 rounded-lg border border-slate-800">
                        <div className="text-slate-400">Delayed Shipments</div>
                        <div className="text-xl font-bold text-white mt-1">{simulation.delayed_shipments_count}</div>
                      </div>

                      <div className="p-3 bg-slate-800/40 rounded-lg border border-slate-800">
                        <div className="text-slate-400">Critical Stockouts</div>
                        <div className="text-xl font-bold text-rose-400 mt-1">{simulation.critical_stockouts_count}</div>
                      </div>

                      <div className="p-3 bg-slate-800/40 rounded-lg border border-slate-800">
                        <div className="text-slate-400">Revenue At Risk</div>
                        <div className="text-xl font-bold text-amber-400 mt-1">
                          ${(simulation.estimated_revenue_at_risk_usd / 1e6).toFixed(2)}M
                        </div>
                      </div>

                      <div className="p-3 bg-slate-800/40 rounded-lg border border-slate-800">
                        <div className="text-slate-400">Lead Time Surge</div>
                        <div className="text-xl font-bold text-blue-400 mt-1">
                          +{simulation.mean_lead_time_increase_days} Days
                        </div>
                      </div>
                    </div>

                    <div>
                      <h5 className="text-xs font-semibold text-slate-300 mb-2">Prescriptive Mitigation Strategies:</h5>
                      <div className="space-y-1.5 text-xs text-slate-300">
                        {simulation.mitigation_strategies.map((m, i) => (
                          <div key={i} className="p-2.5 bg-slate-800/40 rounded border border-slate-800 flex items-start space-x-2">
                            <span className="text-amber-400 font-bold">•</span>
                            <span>{m}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  </div>
                ) : (
                  <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-12 text-center text-slate-400 space-y-3">
                    <Sliders className="w-12 h-12 text-slate-600 mx-auto" />
                    <h4 className="text-sm font-medium text-white">No Simulation Loaded</h4>
                    <p className="text-xs max-w-sm mx-auto">
                      Configure shock parameters and execute the Monte Carlo engine to project downstream shipment backlogs
                      and revenue at risk.
                    </p>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* Tab 7: AI Copilot & Multi-Agent Swarm */}
        {activeTab === 'copilot' && (
          <div className="p-8 flex flex-col h-full max-w-4xl mx-auto space-y-4">
            <div className="flex-1 bg-slate-900/60 border border-slate-800 rounded-xl p-6 overflow-y-auto space-y-4 min-h-[450px]">
              {chatHistory.map((msg, i) => (
                <div key={i} className={`flex ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}>
                  <div
                    className={`max-w-2xl rounded-xl p-4 text-xs leading-relaxed space-y-3 ${
                      msg.sender === 'user'
                        ? 'bg-blue-600 text-white rounded-br-none'
                        : 'bg-slate-800 border border-slate-700 text-slate-200 rounded-bl-none'
                    }`}
                  >
                    <div className="whitespace-pre-wrap">{msg.text}</div>

                    {msg.citations && msg.citations.length > 0 && (
                      <div className="pt-2 border-t border-slate-700/60 text-[11px] space-y-1">
                        <span className="text-slate-400 font-semibold block">Grounded SCM Citations:</span>
                        {msg.citations.map((c, ci) => (
                          <div key={ci} className="text-blue-300">
                            • {c.source_title} ({c.section}) - Relevance: {(c.relevance_score * 100).toFixed(0)}%
                          </div>
                        ))}
                      </div>
                    )}

                    {msg.actions && msg.actions.length > 0 && (
                      <div className="pt-2 border-t border-slate-700/60 text-[11px] space-y-1">
                        <span className="text-emerald-400 font-semibold block">Recommended SOP Actions:</span>
                        {msg.actions.map((act, ai) => (
                          <div key={ai} className="text-slate-300">
                            → {act}
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                </div>
              ))}
              {copilotLoading && (
                <div className="flex items-center space-x-2 text-xs text-blue-400">
                  <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                  <span>Multi-Agent Swarm formulating consensus brief...</span>
                </div>
              )}
            </div>

            <form onSubmit={handleSendCopilot} className="flex space-x-3">
              <input
                type="text"
                placeholder="Ask about port diversions, semiconductor safety stock, or run multi-agent evaluation..."
                value={copilotQuery}
                onChange={(e) => setCopilotQuery(e.target.value)}
                className="flex-1 bg-slate-900 border border-slate-800 rounded-xl px-4 py-3 text-xs text-white focus:outline-none focus:border-blue-500"
              />
              <button
                type="submit"
                disabled={copilotLoading}
                className="px-6 bg-blue-600 hover:bg-blue-500 text-white rounded-xl text-xs font-semibold transition"
              >
                Send
              </button>
            </form>
          </div>
        )}

        {/* Tab 8: Active Alerts */}
        {activeTab === 'alerts' && (
          <div className="p-8 space-y-6">
            <h3 className="text-sm font-semibold text-white">Active Threat Notifications & Escalations</h3>
            <div className="space-y-4">
              {alerts.map((al) => (
                <div key={al.id} className="p-5 bg-slate-900/60 border border-slate-800 rounded-xl flex items-start space-x-4">
                  <div
                    className={`p-2 rounded-lg ${
                      al.severity === 'CRITICAL' ? 'bg-rose-500/20 text-rose-400' : 'bg-amber-500/20 text-amber-400'
                    }`}
                  >
                    <AlertTriangle className="w-5 h-5" />
                  </div>
                  <div className="flex-1">
                    <div className="flex items-center space-x-2">
                      <span
                        className={`px-2 py-0.5 text-xs font-bold rounded ${
                          al.severity === 'CRITICAL' ? 'bg-rose-500/20 text-rose-400' : 'bg-amber-500/20 text-amber-400'
                        }`}
                      >
                        {al.severity}
                      </span>
                      <span className="text-xs text-slate-500">{al.alert_type}</span>
                      <h4 className="text-sm font-semibold text-white">{al.title}</h4>
                    </div>
                    <p className="mt-1 text-xs text-slate-300 leading-relaxed">{al.description}</p>
                    <div className="mt-3 flex flex-wrap gap-2">
                      {al.affected_nodes.map((n, i) => (
                        <span key={i} className="text-[11px] px-2 py-0.5 rounded bg-slate-800 text-slate-400 border border-slate-700">
                          {n}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  );
}
