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
  Play
} from 'lucide-react';
import { predictShipment, getSuppliers, forecastInventory, runSimulation } from '../lib/api';
import { ShipmentPredictionResult, SupplierRecord, InventoryForecastResult, SimulationResult } from '../types';

export default function Home() {
  const [activeTab, setActiveTab] = useState<'overview' | 'predictor' | 'suppliers' | 'inventory' | 'simulation' | 'copilot'>('overview');
  
  // Prediction Form State
  const [mode, setMode] = useState('Standard Class');
  const [region, setRegion] = useState('Western Europe');
  const [category, setCategory] = useState('Consumer Electronics');
  const [congestion, setCongestion] = useState('High');
  const [distance, setDistance] = useState(7850);
  const [weather, setWeather] = useState(5.5);
  const [qty, setQty] = useState(3);
  const [price, setPrice] = useState(280.0);
  const [prediction, setPrediction] = useState<ShipmentPredictionResult | null>(null);
  const [predictLoading, setPredictLoading] = useState(false);

  // Suppliers & Inventory States
  const [suppliers, setSuppliers] = useState<SupplierRecord[]>([]);
  const [inventory, setInventory] = useState<InventoryForecastResult | null>(null);
  const [selectedSku, setSelectedSku] = useState('SKU-SEMI-5501');

  // Simulation States
  const [simDuration, setSimDuration] = useState(14);
  const [simCapacity, setSimCapacity] = useState(80);
  const [simFuel, setSimFuel] = useState(18);
  const [simulation, setSimulation] = useState<SimulationResult | null>(null);

  // Copilot States
  const [copilotQuery, setCopilotQuery] = useState('');
  const [chatHistory, setChatHistory] = useState<Array<{ sender: 'user' | 'ai'; text: string; citations?: any[] }>>([
    {
      sender: 'ai',
      text: 'Hello! I am your AI Supply Chain Copilot grounded on enterprise SOPs, carrier contracts, and predictive telemetry. How can I assist your logistics operations today?'
    }
  ]);

  useEffect(() => {
    getSuppliers().then(setSuppliers).catch(console.error);
    forecastInventory(selectedSku).then(setInventory).catch(console.error);
  }, []);

  const handlePredict = async () => {
    setPredictLoading(true);
    try {
      const res = await predictShipment({
        shipping_mode: mode,
        order_region: region,
        customer_country: 'United States',
        order_item_quantity: qty,
        product_category: category,
        product_price: price,
        order_profit_ratio: 0.15,
        distance_km: distance,
        weather_hazard_index: weather,
        port_congestion_level: congestion
      });
      setPrediction(res);
    } catch (e: any) {
      alert(e.message);
    } finally {
      setPredictLoading(false);
    }
  };

  const handleRunSim = async () => {
    try {
      const res = await runSimulation({
        scenario_name: 'Custom Interactive Scenario',
        disrupted_nodes: ['Port of Rotterdam', 'Port of Shanghai'],
        duration_days: simDuration,
        capacity_reduction_pct: simCapacity,
        fuel_price_surge_pct: simFuel,
        reroute_available: true
      });
      setSimulation(res);
    } catch (e: any) {
      alert(e.message);
    }
  };

  const handleSendCopilot = async () => {
    if (!copilotQuery.trim()) return;
    const q = copilotQuery;
    setCopilotQuery('');
    setChatHistory(prev => [...prev, { sender: 'user', text: q }]);

    try {
      const res = await fetch('http://localhost:8000/api/v1/copilot/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: q })
      });
      const data = await res.json();
      setChatHistory(prev => [...prev, { sender: 'ai', text: data.answer, citations: data.citations }]);
    } catch (err: any) {
      setChatHistory(prev => [...prev, { sender: 'ai', text: `Error: ${err.message}` }]);
    }
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#0B0F19]">
      {/* Header */}
      <header className="px-6 py-4 border-b border-gray-800 bg-gray-900/50 backdrop-blur flex justify-between items-center">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-blue-600 rounded-lg text-white shadow-lg shadow-blue-500/20">
            <ShieldAlert className="w-6 h-6" />
          </div>
          <div>
            <h1 className="text-lg font-bold text-white tracking-wide">GLOBAL SUPPLY CHAIN RISK PREDICTOR</h1>
            <p className="text-xs text-gray-400">Next.js 14 • FastAPI • XGBoost • TreeSHAP • Discrete-Event Digital Twin</p>
          </div>
        </div>
        <div className="flex items-center gap-4 text-xs">
          <span className="px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-400 border border-emerald-500/30 flex items-center gap-1.5">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            System Online
          </span>
          <a href="http://localhost:8000/docs" target="_blank" className="text-blue-400 hover:underline">
            FastAPI Docs &rarr;
          </a>
        </div>
      </header>

      {/* Nav Tabs */}
      <nav className="border-b border-gray-800 px-6 flex space-x-6 text-sm text-gray-400 bg-gray-950/40">
        {[
          { id: 'overview', label: 'Executive Dashboard', icon: Globe },
          { id: 'predictor', label: 'Disruption & SHAP', icon: Cpu },
          { id: 'suppliers', label: 'Supplier Intelligence', icon: Network },
          { id: 'inventory', label: 'Inventory Forecaster', icon: Boxes },
          { id: 'simulation', label: 'Digital Twin Simulator', icon: Sliders },
          { id: 'copilot', label: 'AI RAG Copilot', icon: Bot },
        ].map(t => {
          const Icon = t.icon;
          return (
            <button
              key={t.id}
              onClick={() => setActiveTab(t.id as any)}
              className={`py-3 flex items-center gap-2 border-b-2 transition ${
                activeTab === t.id ? 'border-blue-500 text-blue-400 font-semibold' : 'border-transparent hover:text-gray-200'
              }`}
            >
              <Icon className="w-4 h-4" />
              {t.label}
            </button>
          );
        })}
      </nav>

      {/* Main Container */}
      <main className="flex-1 p-6 max-w-7xl mx-auto w-full space-y-6">
        {/* KPI Banner */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="p-5 rounded-xl border border-gray-800 bg-gray-900/60 border-l-4 border-l-blue-500">
            <div className="flex justify-between items-start">
              <div>
                <p className="text-xs text-gray-400 uppercase tracking-wider">Active Shipments</p>
                <h3 className="text-2xl font-bold text-white mt-1">2,418</h3>
              </div>
              <Ship className="w-5 h-5 text-blue-400" />
            </div>
            <p className="text-xs text-emerald-400 mt-2 font-medium">92.4% on schedule</p>
          </div>

          <div className="p-5 rounded-xl border border-gray-800 bg-gray-900/60 border-l-4 border-l-rose-500">
            <div className="flex justify-between items-start">
              <div>
                <p className="text-xs text-gray-400 uppercase tracking-wider">At-Risk Disruptions</p>
                <h3 className="text-2xl font-bold text-rose-400 mt-1">184</h3>
              </div>
              <AlertTriangle className="w-5 h-5 text-rose-400" />
            </div>
            <p className="text-xs text-rose-300 mt-2 font-medium">+18 flagged in 24h</p>
          </div>

          <div className="p-5 rounded-xl border border-gray-800 bg-gray-900/60 border-l-4 border-l-amber-500">
            <div className="flex justify-between items-start">
              <div>
                <p className="text-xs text-gray-400 uppercase tracking-wider">Value At Risk</p>
                <h3 className="text-2xl font-bold text-white mt-1">$8,420,000</h3>
              </div>
              <DollarSign className="w-5 h-5 text-amber-400" />
            </div>
            <p className="text-xs text-amber-300 mt-2 font-medium">Critical semiconductors in transit</p>
          </div>

          <div className="p-5 rounded-xl border border-gray-800 bg-gray-900/60 border-l-4 border-l-purple-500">
            <div className="flex justify-between items-start">
              <div>
                <p className="text-xs text-gray-400 uppercase tracking-wider">Single-Source Vendors</p>
                <h3 className="text-2xl font-bold text-purple-400 mt-1">4</h3>
              </div>
              <Building2 className="w-5 h-5 text-purple-400" />
            </div>
            <p className="text-xs text-gray-400 mt-2 font-medium">Critical tier-1 dependencies</p>
          </div>
        </div>

        {/* Tab 1: Overview */}
        {activeTab === 'overview' && (
          <div className="p-8 rounded-xl border border-gray-800 bg-gray-900/60 space-y-4 text-center">
            <Globe className="w-12 h-12 text-blue-400 mx-auto" />
            <h2 className="text-xl font-bold text-white">Full-Stack Enterprise Logistics Control Center</h2>
            <p className="text-sm text-gray-400 max-w-2xl mx-auto">
              This Next.js 14 application communicates directly with the FastAPI backend. You can test prediction inference with TreeSHAP,
              view supplier AHP benchmarks, explore inventory replenishment curves, stress-test with the Digital Twin, or converse with the RAG Copilot.
            </p>
            <div className="pt-4 flex justify-center gap-4">
              <button onClick={() => setActiveTab('predictor')} className="px-5 py-2.5 bg-blue-600 hover:bg-blue-500 text-white rounded-lg text-xs font-semibold">
                Test Disruption Predictor &rarr;
              </button>
              <a href="http://localhost:8000/dashboard" target="_blank" className="px-5 py-2.5 bg-gray-800 hover:bg-gray-700 text-gray-200 rounded-lg text-xs font-semibold border border-gray-700">
                Open Leaflet Live GIS Map &rarr;
              </a>
            </div>
          </div>
        )}

        {/* Tab 2: Disruption Predictor */}
        {activeTab === 'predictor' && (
          <div className="p-6 rounded-xl border border-gray-800 bg-gray-900/60 space-y-6">
            <h2 className="text-base font-bold text-white flex items-center gap-2">
              <Cpu className="w-5 h-5 text-blue-400" /> Disruption Prediction & TreeSHAP Attribution
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4 text-xs">
              <div>
                <label className="text-gray-400 block mb-1">Shipping Mode</label>
                <select value={mode} onChange={e => setMode(e.target.value)} className="w-full bg-gray-800 border border-gray-700 rounded-lg p-2 text-white">
                  <option value="Standard Class">Standard Class</option>
                  <option value="Second Class">Second Class</option>
                  <option value="First Class">First Class</option>
                </select>
              </div>
              <div>
                <label className="text-gray-400 block mb-1">Region</label>
                <select value={region} onChange={e => setRegion(e.target.value)} className="w-full bg-gray-800 border border-gray-700 rounded-lg p-2 text-white">
                  <option value="Western Europe">Western Europe</option>
                  <option value="North America">North America</option>
                  <option value="East Asia">East Asia</option>
                </select>
              </div>
              <div>
                <label className="text-gray-400 block mb-1">Port Congestion</label>
                <select value={congestion} onChange={e => setCongestion(e.target.value)} className="w-full bg-gray-800 border border-gray-700 rounded-lg p-2 text-white">
                  <option value="Severe">Severe</option>
                  <option value="High">High</option>
                  <option value="Medium">Medium</option>
                  <option value="Low">Low</option>
                </select>
              </div>
              <div>
                <label className="text-gray-400 block mb-1">Weather Hazard (0-10)</label>
                <input type="number" step="0.5" value={weather} onChange={e => setWeather(parseFloat(e.target.value))} className="w-full bg-gray-800 border border-gray-700 rounded-lg p-2 text-white" />
              </div>
            </div>

            <button onClick={handlePredict} disabled={predictLoading} className="px-5 py-2.5 bg-blue-600 hover:bg-blue-500 text-white rounded-lg text-xs font-semibold flex items-center gap-2">
              <Play className="w-4 h-4" /> {predictLoading ? 'Computing TreeSHAP...' : 'Run Disruption Prediction'}
            </button>

            {prediction && (
              <div className="p-5 rounded-xl bg-gray-950 border border-gray-800 space-y-4">
                <div className="flex justify-between items-center">
                  <div>
                    <span className={`px-2.5 py-1 rounded text-xs font-bold ${prediction.late_delivery_risk ? 'bg-rose-500/20 text-rose-400' : 'bg-emerald-500/20 text-emerald-400'}`}>
                      {prediction.severity_tier}
                    </span>
                    <p className="text-xs text-gray-300 mt-2">{prediction.recommendation}</p>
                  </div>
                  <div className="text-right">
                    <span className="text-xs text-gray-400">Delay Probability</span>
                    <div className="text-3xl font-extrabold text-white">{(prediction.risk_probability * 100).toFixed(1)}%</div>
                  </div>
                </div>

                <div className="pt-3 border-t border-gray-800">
                  <h4 className="text-xs font-bold text-gray-300 uppercase tracking-wider mb-2">Top TreeSHAP Attribution Drivers:</h4>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
                    {prediction.top_risk_drivers.map((d, i) => (
                      <div key={i} className="p-2.5 rounded bg-gray-900 border border-gray-800 flex justify-between items-center">
                        <span className="text-gray-300">{d.feature}</span>
                        <span className={`font-mono font-bold ${d.attribution > 0 ? 'text-rose-400' : 'text-emerald-400'}`}>
                          {d.attribution > 0 ? `+${d.attribution.toFixed(4)}` : d.attribution.toFixed(4)}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        {/* Tab 3: Suppliers */}
        {activeTab === 'suppliers' && (
          <div className="p-6 rounded-xl border border-gray-800 bg-gray-900/60 space-y-4">
            <h2 className="text-base font-bold text-white flex items-center gap-2">
              <Network className="w-5 h-5 text-purple-400" /> Supplier Risk Benchmarks (AHP Multi-Criteria Model)
            </h2>
            <div className="overflow-x-auto text-xs">
              <table className="w-full text-left">
                <thead className="bg-gray-800 text-gray-300 uppercase border-b border-gray-700">
                  <tr>
                    <th className="p-3">Supplier Name</th>
                    <th className="p-3">Country</th>
                    <th className="p-3">Tier</th>
                    <th className="p-3">OTIF %</th>
                    <th className="p-3">Defect PPM</th>
                    <th className="p-3">Risk Score</th>
                    <th className="p-3">Category</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-800">
                  {suppliers.map(s => (
                    <tr key={s.id} className="hover:bg-gray-800/40">
                      <td className="p-3 font-semibold text-white">{s.name}</td>
                      <td className="p-3 text-gray-300">{s.country}</td>
                      <td className="p-3 text-gray-400">{s.tier}</td>
                      <td className="p-3 font-mono">{s.otif_compliance}%</td>
                      <td className="p-3 font-mono">{s.defect_ppm}</td>
                      <td className="p-3 font-bold font-mono text-white">{s.composite_risk_score}</td>
                      <td className="p-3">
                        <span className={`px-2 py-0.5 rounded text-[11px] font-bold ${
                          s.risk_category === 'Critical' ? 'bg-rose-500/20 text-rose-400' :
                          s.risk_category === 'High' ? 'bg-amber-500/20 text-amber-400' : 'bg-emerald-500/20 text-emerald-400'
                        }`}>
                          {s.risk_category}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* Tab 4: Inventory */}
        {activeTab === 'inventory' && (
          <div className="p-6 rounded-xl border border-gray-800 bg-gray-900/60 space-y-4">
            <h2 className="text-base font-bold text-white flex items-center gap-2">
              <Boxes className="w-5 h-5 text-emerald-400" /> Inventory Shortage Forecaster
            </h2>
            {inventory && (
              <div className="grid grid-cols-1 md:grid-cols-4 gap-4 text-xs">
                <div className="p-4 rounded-xl bg-gray-800/60 border border-gray-700">
                  <span className="text-gray-400">Current Stock</span>
                  <h4 className="text-xl font-bold text-white mt-1">{inventory.current_stock} Units</h4>
                </div>
                <div className="p-4 rounded-xl bg-gray-800/60 border border-gray-700">
                  <span className="text-gray-400">Safety Buffer</span>
                  <h4 className="text-xl font-bold text-white mt-1">{inventory.safety_stock_threshold} Units</h4>
                </div>
                <div className="p-4 rounded-xl bg-gray-800/60 border border-gray-700">
                  <span className="text-gray-400">Recommended ROP</span>
                  <h4 className="text-xl font-bold text-emerald-400 mt-1">{inventory.recommended_reorder_point} Units</h4>
                </div>
                <div className="p-4 rounded-xl bg-gray-800/60 border border-gray-700">
                  <span className="text-gray-400">Stockout Risk</span>
                  <h4 className={`text-xl font-bold mt-1 ${inventory.stockout_predicted ? 'text-rose-400' : 'text-emerald-400'}`}>
                    {inventory.stockout_predicted ? `In ${inventory.days_until_stockout} Days` : 'Safe'}
                  </h4>
                </div>
              </div>
            )}
          </div>
        )}

        {/* Tab 5: Simulation */}
        {activeTab === 'simulation' && (
          <div className="p-6 rounded-xl border border-gray-800 bg-gray-900/60 space-y-6">
            <h2 className="text-base font-bold text-white flex items-center gap-2">
              <Sliders className="w-5 h-5 text-amber-400" /> Digital Twin Stress Testing
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-xs">
              <div>
                <label className="text-gray-300 font-semibold block mb-1">Disruption Duration: {simDuration} Days</label>
                <input type="range" min="3" max="60" value={simDuration} onChange={e => setSimDuration(parseInt(e.target.value))} className="w-full accent-amber-500" />
              </div>
              <div>
                <label className="text-gray-300 font-semibold block mb-1">Capacity Drop: {simCapacity}%</label>
                <input type="range" min="20" max="100" value={simCapacity} onChange={e => setSimCapacity(parseInt(e.target.value))} className="w-full accent-amber-500" />
              </div>
              <div>
                <label className="text-gray-300 font-semibold block mb-1">Fuel Surge: +{simFuel}%</label>
                <input type="range" min="0" max="50" value={simFuel} onChange={e => setSimFuel(parseInt(e.target.value))} className="w-full accent-amber-500" />
              </div>
            </div>

            <button onClick={handleRunSim} className="px-5 py-2.5 bg-amber-600 hover:bg-amber-500 text-white rounded-lg text-xs font-semibold flex items-center gap-2">
              <Play className="w-4 h-4" /> Execute Discrete-Event Simulation
            </button>

            {simulation && (
              <div className="p-5 rounded-xl bg-gray-950 border border-gray-800 space-y-4 text-xs">
                <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                  <div className="p-3 bg-gray-900 rounded">
                    <span className="text-gray-400">Delayed Shipments</span>
                    <h4 className="text-xl font-bold text-white mt-1">{simulation.delayed_shipments_count}</h4>
                  </div>
                  <div className="p-3 bg-gray-900 rounded">
                    <span className="text-gray-400">Revenue At Risk</span>
                    <h4 className="text-xl font-bold text-rose-400 mt-1">${(simulation.estimated_revenue_at_risk_usd / 1000000).toFixed(2)}M USD</h4>
                  </div>
                  <div className="p-3 bg-gray-900 rounded">
                    <span className="text-gray-400">Extra Surcharge</span>
                    <h4 className="text-xl font-bold text-amber-400 mt-1">+${(simulation.additional_freight_cost_usd / 1000).toFixed(0)}k USD</h4>
                  </div>
                  <div className="p-3 bg-gray-900 rounded">
                    <span className="text-gray-400">Lead-Time Increase</span>
                    <h4 className="text-xl font-bold text-white mt-1">+{simulation.mean_lead_time_increase_days} Days</h4>
                  </div>
                </div>

                <div className="pt-2">
                  <h4 className="font-bold text-white mb-2">Automated Prescriptive Action Plan:</h4>
                  <ul className="list-disc pl-5 space-y-1 text-gray-300">
                    {simulation.mitigation_strategies.map((m, i) => (
                      <li key={i}>{m}</li>
                    ))}
                  </ul>
                </div>
              </div>
            )}
          </div>
        )}

        {/* Tab 6: Copilot */}
        {activeTab === 'copilot' && (
          <div className="p-6 rounded-xl border border-gray-800 bg-gray-900/60 space-y-4">
            <h2 className="text-base font-bold text-white flex items-center gap-2">
              <Bot className="w-5 h-5 text-blue-400" /> AI Supply Chain Copilot (RAG-Grounded Assistant)
            </h2>
            <div className="h-80 overflow-y-auto space-y-3 p-4 rounded-xl bg-gray-950 border border-gray-800 text-xs">
              {chatHistory.map((m, i) => (
                <div key={i} className={`flex ${m.sender === 'user' ? 'justify-end' : 'justify-start'}`}>
                  <div className={`p-3 rounded-xl max-w-xl ${m.sender === 'user' ? 'bg-blue-600 text-white' : 'bg-gray-800 text-gray-200 border border-gray-700'}`}>
                    <p>{m.text}</p>
                    {m.citations && (
                      <div className="mt-2 pt-2 border-t border-gray-700/60 flex flex-wrap gap-1">
                        {m.citations.map((c, j) => (
                          <span key={j} className="px-2 py-0.5 rounded bg-blue-500/20 text-blue-300 text-[10px]">
                            {c.source_title} ({c.section})
                          </span>
                        ))}
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>

            <div className="flex gap-2">
              <input
                type="text"
                value={copilotQuery}
                onChange={e => setCopilotQuery(e.target.value)}
                onKeyDown={e => e.key === 'Enter' && handleSendCopilot()}
                placeholder="Ask a question about SLA penalties or container dwell times..."
                className="flex-1 bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 text-xs text-white focus:outline-none"
              />
              <button onClick={handleSendCopilot} className="px-5 py-2 bg-blue-600 hover:bg-blue-500 text-white font-semibold rounded-lg text-xs">
                Send
              </button>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

