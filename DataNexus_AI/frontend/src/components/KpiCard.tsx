type Props = { label: string; value: string | number; note?: string; icon?: string };
export default function KpiCard({ label, value, note, icon = "✦" }: Props) {
  return <article className="kpi"><span className="kpi-icon">{icon}</span>
    <span className="muted">{label}</span><strong>{value}</strong><small>{note}</small>
  </article>;
}
