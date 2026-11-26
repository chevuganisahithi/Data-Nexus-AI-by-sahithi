from __future__ import annotations
import html
from datetime import datetime

def build_html_report(summary: dict) -> str:
    rows = "".join(
        f"<tr><td>{html.escape(c['name'])}</td><td>{html.escape(c['type'])}</td>"
        f"<td>{c['missing']}</td><td>{c['unique_values']}</td></tr>"
        for c in summary.get("profile", [])
    )
    insights = "".join(f"<li>{html.escape(x)}</li>" for x in summary.get("insights", []))
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>DataNexus AI Report</title>
    <style>body{{font:15px Arial;margin:40px;color:#211b45}}h1{{color:#7151dc}}table{{border-collapse:collapse;width:100%}}
    td,th{{padding:10px;border-bottom:1px solid #ddd;text-align:left}}th{{background:#f3f0fc}}</style></head>
    <body><h1>DataNexus AI — Dataset Report</h1><p>Generated: {datetime.now().isoformat(timespec="minutes")}</p>
    <h2>{html.escape(summary.get('file_name','Dataset'))}</h2>
    <p>{summary.get('rows',0)} rows · {summary.get('columns',0)} columns · Domain: {html.escape(summary.get('domain','General'))}</p>
    <h2>Data quality</h2><p>Completeness: {summary.get('quality',{}).get('completeness',0)}% ·
    Duplicates: {summary.get('quality',{}).get('duplicate_rows',0)}</p>
    <h2>Column profile</h2><table><tr><th>Column</th><th>Type</th><th>Missing</th><th>Unique</th></tr>{rows}</table>
    <h2>Insights</h2><ul>{insights}</ul></body></html>'''
