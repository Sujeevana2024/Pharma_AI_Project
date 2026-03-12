import React, { useState, useEffect, useRef } from 'react'
import {
  Activity, AlertTriangle, ShieldCheck, ShoppingCart,
  UserCheck, RefreshCw, Layers, Database, Cpu,
  Zap, CheckCircle, ChevronRight, Info, Thermometer,
  Users, Bug, Pill, MessageCircle, Send, X, Clock
} from 'lucide-react'

const API = 'http://localhost:5001'

// ─── Alert Badge ──────────────────────────────────────────────
const AlertBadge = ({ count, color = 'red' }) => (
  <div className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black uppercase tracking-wider
    ${color === 'red' ? 'bg-red-500/20 text-red-400 border border-red-500/30' :
      color === 'amber' ? 'bg-amber-500/20 text-amber-400 border border-amber-500/30' :
        'bg-sky-500/20 text-sky-400 border border-sky-500/30'}`}>
    <div className={`w-1.5 h-1.5 rounded-full animate-pulse
      ${color === 'red' ? 'bg-red-500' : color === 'amber' ? 'bg-amber-500' : 'bg-sky-500'}`} />
    {count} {count === 1 ? 'Alert' : 'Alerts'}
  </div>
)

// ─── Refrigerator Alerts Panel ────────────────────────────────
const FridgeAlerts = ({ data }) => {
  if (!data || data.count === 0) return (
    <div className="glass-card rounded-3xl p-6 relative overflow-hidden group">
      <div className="absolute -right-4 -top-4 text-emerald-500/10 group-hover:scale-125 transition-transform">
        <Thermometer size={100} />
      </div>
      <h4 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">🌡️ Refrigerator Status</h4>
      <div className="text-3xl font-black text-emerald-400 mb-1">All Normal</div>
      <p className="text-xs text-slate-400">All units below {data?.threshold || 8}°C</p>
    </div>
  )

  return (
    <div className="alert-panel-red glass-card rounded-3xl p-6 relative overflow-hidden">
      <div className="flex items-center justify-between mb-4">
        <h4 className="text-sm font-bold text-red-400 uppercase tracking-widest flex items-center gap-2">
          <Thermometer size={16} className="animate-pulse" /> Refrigerator Alerts
        </h4>
        <AlertBadge count={data.count} color="red" />
      </div>
      <div className="space-y-3 max-h-48 overflow-y-auto pr-2">
        {data.data.map((f, i) => (
          <div key={i} className="alert-slide-in flex items-center justify-between p-3 bg-red-950/40 rounded-xl border border-red-500/20"
            style={{ animationDelay: `${i * 0.1}s` }}>
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 rounded-lg bg-red-500/20 flex items-center justify-center">
                <Thermometer size={16} className="text-red-400" />
              </div>
              <div>
                <p className="text-sm font-bold text-white">{f.fridge_id}</p>
                <p className="text-[10px] text-slate-500">{f.batch_id} • {f.timestamp}</p>
              </div>
            </div>
            <div className="text-right">
              <p className="text-xl font-black text-red-400">{f.temperature_celsius}°C</p>
              <p className="text-[10px] text-red-400/60">Above {data.threshold}°C</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

// ─── Shift Gap Alerts Panel ───────────────────────────────────
const ShiftGapAlerts = ({ data }) => {
  if (!data || data.count === 0) return (
    <div className="glass-card rounded-3xl p-6 relative overflow-hidden group">
      <div className="absolute -right-4 -top-4 text-emerald-500/10 group-hover:scale-125 transition-transform">
        <Users size={100} />
      </div>
      <h4 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">👥 Staff Coverage</h4>
      <div className="text-3xl font-black text-emerald-400 mb-1">Fully Staffed</div>
      <p className="text-xs text-slate-400">All shifts assigned</p>
    </div>
  )

  return (
    <div className="alert-panel-amber glass-card rounded-3xl p-6 relative overflow-hidden">
      <div className="flex items-center justify-between mb-4">
        <h4 className="text-sm font-bold text-amber-400 uppercase tracking-widest flex items-center gap-2">
          <Users size={16} className="animate-pulse" /> Shift Gaps Detected
        </h4>
        <AlertBadge count={data.count} color="amber" />
      </div>
      <div className="space-y-3 max-h-48 overflow-y-auto pr-2">
        {data.data.map((g, i) => (
          <div key={i} className="alert-slide-in flex items-center justify-between p-3 bg-amber-950/40 rounded-xl border border-amber-500/20"
            style={{ animationDelay: `${i * 0.1}s` }}>
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 rounded-lg bg-amber-500/20 flex items-center justify-center">
                <Clock size={16} className="text-amber-400" />
              </div>
              <div>
                <p className="text-sm font-bold text-white">{g.store_id}</p>
                <p className="text-[10px] text-slate-500">{g.shift_date}</p>
              </div>
            </div>
            <div className="text-right">
              <p className="text-sm font-bold text-amber-400">{g.missing_shift} Shift</p>
              <p className="text-[10px] text-amber-400/60">No Staff Assigned</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

// ─── Epidemiological Spike Alerts ─────────────────────────────
const EpiAlerts = ({ data }) => {
  if (!data || data.count === 0) return (
    <div className="glass-card rounded-3xl p-6 relative overflow-hidden group col-span-1 md:col-span-2">
      <div className="absolute -right-4 -top-4 text-emerald-500/10 group-hover:scale-125 transition-transform">
        <Bug size={100} />
      </div>
      <h4 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">🦠 Disease Surveillance</h4>
      <div className="text-3xl font-black text-emerald-400 mb-1">No Spikes</div>
      <p className="text-xs text-slate-400">All disease case counts below threshold</p>
    </div>
  )

  return (
    <div className="alert-panel-red glass-card rounded-3xl p-6 relative overflow-hidden col-span-1 md:col-span-2">
      <div className="flex items-center justify-between mb-4">
        <h4 className="text-sm font-bold text-red-400 uppercase tracking-widest flex items-center gap-2">
          <Bug size={16} className="text-red-400 animate-pulse" /> Disease Outbreak Alert
        </h4>
        <div className="flex gap-2">
          <AlertBadge count={data.count} color="red" />
          {data.low_stock_count > 0 && (
            <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-black uppercase tracking-wider bg-orange-500/20 text-orange-400 border border-orange-500/30">
              <ShoppingCart size={12} /> {data.low_stock_count} Low Stock
            </div>
          )}
        </div>
      </div>
      <div className="space-y-3 max-h-64 overflow-y-auto pr-2">
        {data.data.map((d, i) => (
          <div key={i} className="alert-slide-in p-4 bg-red-950/30 rounded-xl border border-red-500/20"
            style={{ animationDelay: `${i * 0.15}s` }}>
            <div className="flex items-center justify-between mb-2">
              <div>
                <p className="text-lg font-black text-red-400">{d.disease_name}</p>
                <p className="text-xs text-slate-500">{d.district_id} • Reported {d.report_date}</p>
              </div>
              <div className="text-right">
                <p className="text-2xl font-black text-white">{d.cases_reported}</p>
                <p className="text-[10px] text-red-400/60">cases (threshold: {data.threshold})</p>
              </div>
            </div>
            {d.action_required && (
              <div className="mt-2 p-2 bg-orange-500/10 rounded-lg border border-orange-500/20 text-xs text-orange-300">
                ⚠️ <strong>Action Required:</strong> Cases increasing in {d.district_id}. Ensure medicine stock is sufficient!
                <div className="mt-1 flex flex-wrap gap-1">
                  {d.low_stock_medicines?.slice(0, 3).map((m, j) => (
                    <span key={j} className="px-2 py-0.5 bg-orange-500/20 rounded-full text-[10px]">
                      {m.sku}: {m.units_in_stock}/{m.reorder_level} units
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}

// ─── Expiring Medicines Panel ─────────────────────────────────
const ExpiringMedicines = ({ data }) => {
  if (!data || data.count === 0) return null

  return (
    <div className="glass-card rounded-3xl p-6 relative overflow-hidden col-span-1 md:col-span-2">
      <div className="flex items-center justify-between mb-4">
        <h4 className="text-sm font-bold text-orange-400 uppercase tracking-widest flex items-center gap-2">
          <Pill size={16} /> Medicines Expiring Soon
        </h4>
        <AlertBadge count={data.count} color="amber" />
      </div>
      <div className="overflow-x-auto">
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b border-white/10 text-slate-500 text-xs uppercase tracking-wider">
              <th className="text-left pb-3">SKU</th>
              <th className="text-left pb-3">Store</th>
              <th className="text-left pb-3">Expiry Date</th>
              <th className="text-right pb-3">Stock</th>
              <th className="text-right pb-3">Price</th>
            </tr>
          </thead>
          <tbody>
            {data.data.map((m, i) => {
              const daysLeft = Math.ceil((new Date(m.expiry_date) - new Date()) / (1000 * 60 * 60 * 24))
              return (
                <tr key={i} className="border-b border-white/5 hover:bg-white/5 transition-colors alert-slide-in"
                  style={{ animationDelay: `${i * 0.08}s` }}>
                  <td className="py-3 font-bold text-white">{m.sku}</td>
                  <td className="py-3 text-slate-400">{m.store_id}</td>
                  <td className="py-3">
                    <span className={`px-2 py-0.5 rounded-full text-xs font-bold
                      ${daysLeft <= 30 ? 'bg-red-500/20 text-red-400' : 'bg-amber-500/20 text-amber-400'}`}>
                      {m.expiry_date} ({daysLeft}d)
                    </span>
                  </td>
                  <td className="py-3 text-right font-bold text-slate-300">{m.units_in_stock}</td>
                  <td className="py-3 text-right text-slate-400">₹{m.price_per_unit}</td>
                </tr>
              )
            })}
          </tbody>
        </table>
      </div>
    </div>
  )
}

// ─── Chatbot Component ────────────────────────────────────────
const Chatbot = () => {
  const [messages, setMessages] = useState([
    { role: 'assistant', text: 'Hello! I\'m PharmaIQ Assistant. Ask me about medicines, inventory, refrigerators, staff scheduling, or disease data.' }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const messagesEnd = useRef(null)

  const scrollToBottom = () => messagesEnd.current?.scrollIntoView({ behavior: 'smooth' })
  useEffect(scrollToBottom, [messages])

  const sendMessage = async () => {
    if (!input.trim() || loading) return
    const userMsg = input.trim()
    setInput('')
    setMessages(prev => [...prev, { role: 'user', text: userMsg }])
    setLoading(true)

    try {
      const resp = await fetch(`${API}/api/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: userMsg })
      })
      const data = await resp.json()
      setMessages(prev => [...prev, { role: 'assistant', text: data.reply }])
    } catch (err) {
      setMessages(prev => [...prev, { role: 'assistant', text: 'Sorry, I couldn\'t connect to the server.' }])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex flex-col h-[calc(100vh-8rem)]">
      <div className="flex items-center gap-4 mb-6">
        <div className="w-12 h-12 rounded-2xl bg-pharma-gradient flex items-center justify-center">
          <MessageCircle size={24} className="text-white" />
        </div>
        <div>
          <h2 className="text-2xl font-black tracking-tight text-white">PharmaIQ Assistant</h2>
          <p className="text-xs text-slate-500">RAG-powered • Ask anything about your data</p>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto pr-4 space-y-4 mb-4 scroll-smooth">
        {messages.map((msg, i) => (
          <div key={i} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`max-w-[80%] px-5 py-3 rounded-2xl text-sm leading-relaxed whitespace-pre-wrap
              ${msg.role === 'user'
                ? 'bg-pharma-gradient text-white rounded-br-sm'
                : 'glass-panel text-slate-200 rounded-bl-sm border border-white/10'}`}>
              {msg.text}
            </div>
          </div>
        ))}
        {loading && (
          <div className="flex justify-start">
            <div className="glass-panel px-5 py-3 rounded-2xl rounded-bl-sm border border-white/10">
              <div className="flex gap-1.5">
                <div className="w-2 h-2 bg-pharma-blue rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                <div className="w-2 h-2 bg-pharma-blue rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                <div className="w-2 h-2 bg-pharma-blue rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEnd} />
      </div>

      <div className="flex gap-3">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && sendMessage()}
          placeholder="Ask about medicines, expiry dates, stock levels..."
          className="flex-1 bg-slate-900/80 border border-white/10 rounded-2xl px-6 py-4 text-sm text-white
            placeholder:text-slate-600 focus:outline-none focus:border-pharma-blue/50 focus:ring-2 focus:ring-pharma-blue/20 transition-all"
        />
        <button
          onClick={sendMessage}
          disabled={loading || !input.trim()}
          className="px-6 rounded-2xl bg-pharma-gradient text-white font-bold hover:opacity-90 active:scale-95 transition-all disabled:opacity-30"
        >
          <Send size={20} />
        </button>
      </div>
    </div>
  )
}

// ─── Main App ─────────────────────────────────────────────────
const App = () => {
  const [activeLayer, setActiveLayer] = useState('Overview')
  const [loading, setLoading] = useState(false)
  const [analysis, setAnalysis] = useState(null)

  // Alert states
  const [fridgeAlerts, setFridgeAlerts] = useState(null)
  const [shiftGaps, setShiftGaps] = useState(null)
  const [epiAlerts, setEpiAlerts] = useState(null)
  const [expiringMeds, setExpiringMeds] = useState(null)

  const fetchAlerts = async () => {
    try {
      const [f, s, e, m] = await Promise.all([
        fetch(`${API}/api/alerts/refrigerators`).then(r => r.json()),
        fetch(`${API}/api/alerts/shift-gaps`).then(r => r.json()),
        fetch(`${API}/api/alerts/epidemiological`).then(r => r.json()),
        fetch(`${API}/api/alerts/expiring-medicines`).then(r => r.json()),
      ])
      setFridgeAlerts(f)
      setShiftGaps(s)
      setEpiAlerts(e)
      setExpiringMeds(m)
    } catch (err) {
      console.error("Failed to fetch alerts:", err)
    }
  }

  const runAnalysis = async () => {
    setLoading(true)
    try {
      const resp = await fetch(`${API}/api/run-analysis`, { method: 'POST' })
      const json = await resp.json()
      setAnalysis(json)
      fetchAlerts()
    } catch (err) {
      console.error("Analysis failed:", err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchAlerts()
    const interval = setInterval(fetchAlerts, 30000)
    return () => clearInterval(interval)
  }, [])

  const totalAlerts = (fridgeAlerts?.count || 0) + (shiftGaps?.count || 0) + (epiAlerts?.count || 0)

  const navItems = [
    { label: 'Overview', icon: Activity },
    { label: 'AI Assistant', icon: MessageCircle },
    { label: 'Layer 1: Data', icon: Database },
    { label: 'Layer 2: Brain', icon: Cpu },
    { label: 'Layer 3: Agents', icon: Zap },
    { label: 'Layer 7: HITL', icon: UserCheck },
  ]

  return (
    <div className="flex h-screen bg-slate-950 text-slate-200 overflow-hidden">
      {/* Sidebar */}
      <aside className="w-72 border-r border-white/5 glass-panel flex flex-col p-6 gap-8 z-50">
        <div className="flex items-center gap-4 mb-4">
          <div className="w-12 h-12 rounded-xl bg-pharma-gradient flex items-center justify-center animate-glow">
            <Pill size={24} className="text-white" />
          </div>
          <h2 className="text-2xl font-black tracking-tighter text-gradient">PharmaIQ</h2>
        </div>

        <nav className="flex flex-col gap-2">
          {navItems.map(({ label, icon: Icon }) => (
            <button
              key={label}
              onClick={() => setActiveLayer(label)}
              className={`flex items-center gap-3 px-4 py-3 rounded-xl transition-all ${activeLayer === label ? 'bg-pharma-gradient text-white shadow-lg' : 'hover:bg-white/5 text-slate-400'}`}
            >
              <Icon size={18} />
              <span className="text-sm font-semibold">{label}</span>
              {label === 'Overview' && totalAlerts > 0 && (
                <span className="ml-auto w-5 h-5 rounded-full bg-red-500 text-white text-[10px] font-bold flex items-center justify-center animate-pulse">
                  {totalAlerts}
                </span>
              )}
            </button>
          ))}
        </nav>

        <div className="mt-auto p-4 rounded-2xl bg-slate-900/50 border border-white/5">
          <div className="flex items-center gap-2 mb-2">
            <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
            <span className="text-xs font-bold text-slate-400 uppercase tracking-widest">System Live</span>
          </div>
          <p className="text-[10px] text-slate-500 font-mono italic">8-Layer Framework v1.0.4</p>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto p-12 relative">

        {/* ──── CHATBOT TAB ──── */}
        {activeLayer === 'AI Assistant' && <Chatbot />}

        {/* ──── OVERVIEW TAB ──── */}
        {activeLayer === 'Overview' && (
          <>
            <header className="flex justify-between items-start mb-10">
              <div>
                <h1 className="text-5xl font-extrabold tracking-tight mb-2">
                  <span className="text-slate-500">Global</span> <span className="text-white">Pulse</span>
                </h1>
                <div className="flex items-center gap-6 mt-4">
                  <div className="flex flex-col">
                    <span className="text-[10px] font-bold text-slate-500 uppercase">Active Alerts</span>
                    <span className={`text-xl font-bold ${totalAlerts > 0 ? 'text-red-400' : 'text-emerald-400'}`}>
                      {totalAlerts > 0 ? `${totalAlerts} Critical` : 'All Clear'}
                    </span>
                  </div>
                  <div className="w-[1px] h-8 bg-white/10" />
                  <div className="flex flex-col">
                    <span className="text-[10px] font-bold text-slate-500 uppercase">Expiring Medicines</span>
                    <span className={`text-xl font-bold ${(expiringMeds?.count || 0) > 0 ? 'text-amber-400' : 'text-emerald-400'}`}>
                      {expiringMeds?.count || 0} Items
                    </span>
                  </div>
                </div>
              </div>

              <button
                onClick={runAnalysis}
                disabled={loading}
                className="group relative bg-slate-900 border border-white/10 px-8 py-4 rounded-2xl overflow-hidden hover:border-pharma-blue/50 transition-all active:scale-95 shadow-2xl"
              >
                <div className="absolute inset-0 bg-pharma-gradient opacity-0 group-hover:opacity-10 transition-opacity" />
                <div className="flex items-center gap-3">
                  <RefreshCw className={`${loading ? "animate-spin" : "group-hover:rotate-180"} transition-all duration-700 text-pharma-blue`} size={22} />
                  <span className="text-lg font-bold">Refresh Alerts</span>
                </div>
              </button>
            </header>

            {/* Alert Panels Grid */}
            <section className="grid grid-cols-1 xl:grid-cols-2 gap-6 mb-8">
              <FridgeAlerts data={fridgeAlerts} />
              <ShiftGapAlerts data={shiftGaps} />
              <EpiAlerts data={epiAlerts} />
              <ExpiringMedicines data={expiringMeds} />
            </section>

            {/* Reasoning Chain (kept from original) */}
            <section className="grid grid-cols-1 xl:grid-cols-2 gap-8">
              <div className="glass-panel rounded-3xl p-8 border-rainbow">
                <h3 className="text-xl font-bold mb-8 flex items-center gap-3">
                  <Layers className="text-pharma-indigo" size={20} />
                  Inferred Reasoning Chain
                </h3>
                <div className="relative flex flex-col gap-12">
                  {[
                    { label: 'Planner', description: 'Cross-Domain Synthesis', active: !!analysis, sub: 'Layer 2' },
                    { label: 'Critic', description: 'Safety & Risk Scrutiny', active: analysis && analysis.critiques?.length > 0, sub: 'Layer 2' },
                    { label: 'Quality Gateway', description: 'Triaging Tier 1-3', active: analysis && analysis.status, sub: 'Layer 4' }
                  ].map((node, i) => (
                    <div key={i} className="flex items-start gap-6 relative">
                      {i < 2 && (
                        <div className={`absolute left-5 top-10 w-[2px] h-12 ${node.active ? 'bg-pharma-blue' : 'bg-white/5'}`} />
                      )}
                      <div className={`w-10 h-10 rounded-full flex items-center justify-center shrink-0 border-2 transition-all ${node.active ? 'bg-pharma-blue/20 border-pharma-blue scale-110 shadow-[0_0_20px_rgba(56,189,248,0.3)]' : 'bg-slate-900 border-white/5'}`}>
                        {node.active ? <CheckCircle size={20} className="text-pharma-blue" /> : <ChevronRight size={20} className="text-slate-700" />}
                      </div>
                      <div>
                        <div className="flex items-center gap-2">
                          <span className="text-slate-500 font-mono text-[10px] font-bold">{node.sub}</span>
                          <h4 className={`text-lg font-bold ${node.active ? 'text-white' : 'text-slate-600'}`}>{node.label}</h4>
                        </div>
                        <p className="text-sm text-slate-500">{node.description}</p>
                        {node.label === 'Planner' && analysis?.plans?.length > 0 && (
                          <div className="mt-4 p-4 bg-slate-900/80 rounded-2xl border border-white/5 text-xs italic text-slate-400">
                            "{analysis.plans[0].substring(0, 100)}..."
                          </div>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Quick Stats */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div className="glass-card rounded-3xl p-6 relative overflow-hidden group">
                  <div className="absolute -right-4 -top-4 text-emerald-500/10 group-hover:scale-125 transition-transform">
                    <Activity size={120} />
                  </div>
                  <h4 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">Cold Chain</h4>
                  <div className="text-4xl font-black mb-2">
                    {fridgeAlerts?.count || 0}<span className="text-red-500/50"> HOT</span>
                  </div>
                  <p className="text-xs text-slate-400">Fridges above threshold</p>
                </div>

                <div className="glass-card rounded-3xl p-6 relative overflow-hidden group">
                  <div className="absolute -right-4 -top-4 text-amber-500/10 group-hover:scale-125 transition-transform">
                    <ShoppingCart size={120} />
                  </div>
                  <h4 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">Shift Gaps</h4>
                  <div className="text-4xl font-black mb-2">
                    {shiftGaps?.count || 0}<span className="text-amber-500/50"> GAPS</span>
                  </div>
                  <p className="text-xs text-slate-400">Unassigned shifts detected</p>
                </div>

                <div className="glass-card rounded-3xl p-6 relative overflow-hidden group col-span-1 md:col-span-2">
                  <div className="absolute right-4 top-4">
                    <Info size={16} className="text-slate-600 hover:text-white cursor-help" />
                  </div>
                  <h4 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">Epidemiological Spikes</h4>
                  <div className="flex items-end gap-6">
                    <div>
                      <div className="text-3xl font-black text-red-400">
                        {epiAlerts?.data?.[0]?.disease_name || 'No Spikes'}
                      </div>
                      <p className="text-xs text-slate-500">
                        {epiAlerts?.data?.[0]?.district_id || 'All clear'} • {epiAlerts?.count || 0} total alerts
                      </p>
                    </div>
                    <div className="flex-1 h-12 flex items-end gap-1">
                      {(epiAlerts?.data || []).slice(0, 7).map((d, i) => (
                        <div key={i} className="flex-1 bg-red-400/20 rounded-t-sm"
                          style={{ height: `${Math.min(100, (d.cases_reported / 150) * 100)}%` }} />
                      ))}
                    </div>
                  </div>
                </div>
              </div>
            </section>

            {/* Escalation Section */}
            {analysis && (
              <section className="mt-12 glass-panel rounded-[40px] p-12 animate-float border-t-2 border-amber-500/20 shadow-[0_0_100px_rgba(245,158,11,0.05)]">
                <div className="flex items-center gap-6 mb-12">
                  <div className="p-5 bg-amber-400/10 rounded-3xl border border-amber-400/20">
                    <AlertTriangle size={40} className="text-amber-400" />
                  </div>
                  <div>
                    <h2 className="text-4xl font-black text-white">Layer 7: Escalation</h2>
                    <p className="text-slate-400 text-lg">High-Risk Decision Matrix requires Human Confirmation</p>
                  </div>
                  <div className="ml-auto flex items-center gap-2 px-6 py-2 bg-amber-400/10 rounded-full border border-amber-400/30">
                    <div className="w-2 h-2 rounded-full bg-amber-400 animate-pulse" />
                    <span className="text-xs font-black text-amber-400 uppercase tracking-tighter">Awaiting Approval</span>
                  </div>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-5 gap-12">
                  <div className="lg:col-span-3 space-y-8">
                    <div className="p-8 bg-slate-900/80 rounded-[32px] border border-white/5 relative">
                      <div className="absolute -left-3 top-8 w-1 h-12 bg-pharma-blue rounded-full" />
                      <h3 className="text-sm font-black text-pharma-blue uppercase tracking-widest mb-4">AI Reasoning Summary</h3>
                      <p className="text-xl leading-relaxed text-slate-200">
                        {analysis.plans?.length > 0 ? analysis.plans[0] : "Synthesizing deep-domain findings..."}
                      </p>
                    </div>
                    <div className="p-8 bg-slate-950 rounded-[32px] border border-white/5 font-mono text-sm">
                      <h3 className="text-sm font-black text-indigo-400 uppercase tracking-widest mb-6 flex justify-between">
                        <span>Raw Trace Data</span>
                        <span className="text-indigo-400/50 font-normal underline decoration-dashed">Layer 8 Log Storage</span>
                      </h3>
                      <div className="max-h-48 overflow-y-auto pr-4 scroll-smooth text-indigo-300/80">
                        <pre className="whitespace-pre-wrap">{JSON.stringify(analysis, null, 2)}</pre>
                      </div>
                    </div>
                  </div>
                  <div className="lg:col-span-2 flex flex-col gap-6">
                    <div className="p-8 bg-white/5 rounded-[32px] border border-white/5 flex flex-col items-center text-center">
                      <div className="w-20 h-20 rounded-full bg-pharma-gradient p-1 mb-6">
                        <div className="w-full h-full rounded-full bg-slate-900 flex items-center justify-center font-black text-2xl">IQ</div>
                      </div>
                      <p className="text-sm font-medium text-slate-400 mb-8 italic">"My internal confidence threshold for this reorder is high, but regulatory compliance requires your authorization."</p>
                      <div className="w-full grid grid-cols-1 gap-4">
                        <button className="w-full bg-emerald-600 hover:bg-emerald-500 text-white font-black py-5 rounded-2xl transition-all hover:scale-105 active:scale-95 shadow-[0_10px_40px_rgba(16,185,129,0.3)]">
                          AUTHORIZE ACTION
                        </button>
                        <button className="w-full bg-slate-800 hover:bg-red-900/50 text-slate-400 hover:text-red-400 border border-white/5 py-5 rounded-2xl transition-all">
                          DENY & RETRAIN
                        </button>
                      </div>
                    </div>
                  </div>
                </div>
              </section>
            )}
          </>
        )}

        {/* Other tabs placeholder */}
        {!['Overview', 'AI Assistant'].includes(activeLayer) && (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <div className="w-20 h-20 rounded-3xl bg-slate-900 border border-white/5 flex items-center justify-center mx-auto mb-6">
                <Layers size={32} className="text-slate-600" />
              </div>
              <h2 className="text-2xl font-bold text-slate-400 mb-2">{activeLayer}</h2>
              <p className="text-sm text-slate-600">Layer view coming soon</p>
            </div>
          </div>
        )}
      </main>
    </div>
  )
}

export default App
