import { useState } from "react";
import { BarChart3, BrainCircuit, FileText, LayoutDashboard, Settings, Database } from "lucide-react";
import Overview from "./pages/Overview";
import { uploadDataset } from "./services/api";

const nav = [
  { label:"Overview", icon:LayoutDashboard },
  { label:"Data Workspace", icon:Database },
  { label:"AI Insights", icon:BrainCircuit },
  { label:"Reports & Exports", icon:FileText },
  { label:"Settings", icon:Settings }
];
export default function App() {
  const [data,setData] = useState<any>(null);
  const [loading,setLoading] = useState(false);
  const [error,setError] = useState("");
  const [active,setActive] = useState("Overview");
  async function handleFile(file:File) {
    if(file.size>25*1024*1024){setError("File is larger than 25 MB.");return;}
    setLoading(true);setError("");
    try { setData(await uploadDataset(file)); setActive("Overview"); }
    catch(e){setError(e instanceof Error?e.message:"Upload failed.");}
    finally{setLoading(false);}
  }
  return <div className="app-shell">
    <aside className="sidebar"><div className="brand"><span className="brand-icon">N</span><span>DataNexus <b>AI</b></span></div>
      <div className="nav-label">WORKSPACE</div>
      {nav.map(item=>{const Icon=item.icon;return <button key={item.label} className={`nav-item ${active===item.label?"active":""}`} onClick={()=>setActive(item.label)}><Icon size={18}/>{item.label}</button>})}
      <div className="sidebar-bottom"><span className="status-dot"/> Local analysis workspace</div>
    </aside>
    <main className="main-area"><div className="topbar"><span>Intelligent data workspace</span><span className="local-badge">● LOCAL MODE</span></div>
      {error&&<div className="error">{error}</div>}
      {active==="Overview" ? <Overview data={data} onFile={handleFile} loading={loading}/> :
       active==="Data Workspace" ? <div className="panel"><h2>Data Workspace</h2><p>Upload a CSV or Excel file to begin. Your latest dataset appears in Overview.</p><label className="file-button">Choose dataset<input type="file" accept=".csv,.xlsx,.xls" onChange={e=>{const f=e.target.files?.[0];if(f)handleFile(f)}}/></label></div> :
       active==="AI Insights" ? <div className="panel"><h2>AI Insights</h2>{data?data.insights.map((s:string,i:number)=><p className="insight" key={i}>✦ {s}</p>):"Upload a dataset to generate insights."}</div> :
       active==="Reports & Exports" ? <div className="panel"><h2>Reports & Exports</h2><p>Upload a dataset to enable summary and report exports.</p>{data&&<button onClick={()=>{const blob=new Blob([JSON.stringify(data,null,2)],{type:"application/json"});const url=URL.createObjectURL(blob);const a=document.createElement("a");a.href=url;a.download="datanexus-report.json";a.click();URL.revokeObjectURL(url)}}>Download report summary</button>}</div> :
       <div className="panel"><h2>Settings</h2><p>DataNexus AI currently runs in local development mode. API endpoint: <code>http://127.0.0.1:8000</code></p></div>}
    </main>
  </div>;
}
