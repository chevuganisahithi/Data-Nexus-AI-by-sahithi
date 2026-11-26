import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from "recharts";
type Point = { name: string; value: number };
export default function ChartPanel({ title, data }: { title: string; data: Point[] }) {
  return <section className="panel chart-panel"><h3>{title}</h3>
    {data.length ? <ResponsiveContainer width="100%" height={250}>
      <BarChart data={data}><CartesianGrid strokeDasharray="3 3" vertical={false}/>
        <XAxis dataKey="name" tick={{fontSize:11}}/><YAxis tick={{fontSize:11}}/>
        <Tooltip/><Bar dataKey="value" fill="#7857e8" radius={[7,7,0,0]}/>
      </BarChart></ResponsiveContainer> : <p className="muted">No chart data available.</p>}
  </section>;
}
