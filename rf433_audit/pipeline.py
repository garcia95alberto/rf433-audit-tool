import os
from .html_report import generate_html_report

def run_pipeline(csv_path, sample_rate, outdir):
    os.makedirs(outdir, exist_ok=True)

    # Mock simple report for demo
    report = type("R", (), {
        "total_samples": 10000,
        "total_duration_s": 0.01,
        "sample_rate": sample_rate,
        "pulse_count": 200,
        "frame_count": 5,
        "estimated_symbol_us": 350,
        "classification": "likely_fixed_code",
        "replay_risk": "high",
        "notes": ["Demo pipeline"]
    })()

    frames = [
        type("F", (), {"decoded": {"protocol":"EV1527","bits":"101010101010101010101010","sync_found":True,"preamble_pairs":4}})()
        for _ in range(5)
    ]

    generate_html_report(report, frames, outdir)
    print("Pipeline ejecutado")
