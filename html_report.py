import os
from datetime import datetime

def generate_html_report(report, frames, outdir):
    path = os.path.join(outdir, "report.html")

    rows = ""
    for i,f in enumerate(frames,1):
        d=f.decoded
        rows += f"<tr><td>{i}</td><td>{d['protocol']}</td><td>{d['bits']}</td></tr>"

    html=f"""
    <html><body>
    <h1>RF433 Report</h1>
    <p>{datetime.now()}</p>
    <p>Clasificación: {report.classification}</p>
    <p>Riesgo: {report.replay_risk}</p>
    <table border=1>
    <tr><th>#</th><th>Protocolo</th><th>Bits</th></tr>
    {rows}
    </table>
    </body></html>
    """

    with open(path,"w") as f:
        f.write(html)
    return path
