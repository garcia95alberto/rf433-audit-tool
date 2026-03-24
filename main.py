from rf433_audit.pipeline import run_pipeline
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("input_csv")
parser.add_argument("--sample-rate", type=float, required=True)
parser.add_argument("--outdir", default="resultados")
args = parser.parse_args()

run_pipeline(args.input_csv, args.sample_rate, args.outdir)
