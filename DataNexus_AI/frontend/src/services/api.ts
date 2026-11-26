const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export async function uploadDataset(file: File) {
  const body = new FormData();
  body.append("file", file);
  const response = await fetch(`${API}/api/analyze`, { method: "POST", body });
  if (!response.ok) {
    const detail = await response.json().catch(() => ({ detail: "Upload failed" }));
    throw new Error(detail.detail || "Upload failed");
  }
  return response.json();
}

export async function askDataset(question: string, datasetId: string) {
  const response = await fetch(`${API}/api/ask`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question, dataset_id: datasetId })
  });
  if (!response.ok) throw new Error("Could not answer that question.");
  return response.json();
}

export function downloadText(name: string, content: string, type = "text/plain") {
  const blob = new Blob([content], { type });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = name; a.click();
  URL.revokeObjectURL(url);
}
