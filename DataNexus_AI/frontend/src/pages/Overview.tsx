import { useState } from "react";
import { Sparkles, Download, Database, WandSparkles } from "lucide-react";
import UploadPanel from "../components/UploadPanel";
import KpiCard from "../components/KpiCard";
import ChartPanel from "../components/ChartPanel";
import { askDataset, downloadText } from "../services/api";

type Analysis = any;
export default function Overview({ data, onFile, loading }: { data: Analysis | null; onFile:(f:File)=>void; loading:boolean }) {
  const [question,setQuestion] = useState("");
  const [answer,setAnswer] = useState("");
  const [asking,setAsking] = useState(false);
  async function ask() {
    if (!question.trim() || !data) return;
    setAsking(true); setAnswer("");
    try { const result = await askDataset(question, data.dataset_id); setAnswer(result.answer); }
    catch { setAnswer("I could not process that question. Try asking about rows, columns, missing values, averages or totals."); }
    finally { setAsking(false); }
  }
  return <div>
    <header className="hero"><div><span className="eyebrow">YOUR DATA, UNDERSTOOD</span>
      <h1>Turn raw data into<br/><em>clear decisions.</em></h1>
      <p>Upload a spreadsheet and let DataNexus AI profile, clean and explain your dataset.</p></div>
      <div className="hero-mark"><Database size={72}/></div></header>
    {!data ? <UploadPanel onFile={onFile} loading={loading}/> : <>
      <div className="section-heading"><div><span className="eyebrow">OVERVIEW</span><h2>{data.file_name}</h2>
        <p className="muted">{data.domain} dataset · {data.rows} rows · {data.columns} columns</p></div>
        <button className="secondary" onClick={()=>downloadText("datanexus-summary.json",JSON.stringify(data,null,2),"application/json")}><Download size={16}/> Export summary</button>
      </div>
      <div className="kpi-grid">
        <KpiCard label="Total records" value={data.rows.toLocaleString()} icon="▤"/>
        <KpiCard label="Columns" value={data.columns} icon="▦"/>
        <KpiCard label="Completeness" value={`${data.quality.completeness}%`} note="Non-empty cells" icon="◈"/>
        <KpiCard label="Duplicate rows" value={data.quality.duplicate_rows} note="Repeated records" icon="⧉"/>
      </div>
      <div className="two-col">
        <ChartPanel title="Column overview (unique values)" data={data.profile.map((c:any)=>({name:c.name.length>14?c.name.slice(0,14)+"…":c.name,value:c.unique_values}))}/>
        <section className="panel"><h3><Sparkles size={18}/> AI insights</h3>
          {data.insights.map((x:string,i:number)=><div className="insight" key={i}><span>✦</span>{x}</div>)}
          {!data.insights.length && <p className="muted">No notable patterns found yet.</p>}
        </section>
      </div>
      <section className="panel"><h3>Dataset intelligence</h3><p>{data.domain_note}</p>
        <div className="table-wrap"><table><thead><tr><th>Column</th><th>Detected type</th><th>Missing</th><th>Unique values</th></tr></thead>
        <tbody>{data.profile.map((c:any)=><tr key={c.name}><td>{c.name}</td><td><span className="type-pill">{c.type}</span></td><td>{c.missing}</td><td>{c.unique_values}</td></tr>)}</tbody></table></div>
      </section>
      <section className="panel analyst"><h3><WandSparkles size={18}/> Ask your dataset</h3>
        <div className="ask-row"><input value={question} onChange={e=>setQuestion(e.target.value)} placeholder="e.g. What is the average value in the Sales column?" onKeyDown={e=>e.key==="Enter"&&ask()}/>
          <button onClick={ask} disabled={asking||!question.trim()}>{asking?"Thinking…":"Ask AI"}</button></div>
        {answer && <div className="answer">{answer}</div>}
      </section>
    </>}
  </div>;
}
