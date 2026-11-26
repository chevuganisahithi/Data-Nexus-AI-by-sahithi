import { UploadCloud, FileSpreadsheet } from "lucide-react";
type Props = { onFile: (file: File) => void; loading: boolean };
export default function UploadPanel({ onFile, loading }: Props) {
  return <label className="upload">
    <input type="file" accept=".csv,.xlsx,.xls" disabled={loading}
      onChange={e => { const f = e.target.files?.[0]; if (f) onFile(f); e.currentTarget.value = ""; }} />
    <UploadCloud size={34} />
    <strong>{loading ? "Analysing your dataset…" : "Drop a file here or click to upload"}</strong>
    <span>CSV, XLSX or XLS · Maximum 25 MB</span>
    <small><FileSpreadsheet size={14} /> Your file is analysed by the local API</small>
  </label>;
}
