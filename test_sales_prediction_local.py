#!/usr/bin/env python3
"""Test Sales Prediction script locally"""
import subprocess
import sys
import os

project_root = os.path.dirname(os.path.abspath(__file__))
script_path = os.path.join(project_root, "scripts", "sales_prediction.py")
data_path = os.path.join(project_root, "data", "customer_sales_data.csv")
output_path = os.path.join(project_root, "results", "sales_prediction_output")

os.makedirs(output_path, exist_ok=True)

print("=" * 80)
print("Testing Sales Prediction: Linear Regression (Local Mode)")
print("=" * 80)
print(f"Script: {script_path}")
print(f"Data: {data_path}")
print(f"Output: {output_path}")
print("=" * 80)

cmd = [
    sys.executable,
    script_path,
    "--input", data_path,
    "--output", output_path,
    "--local"
]

print(f"\nRunning: {' '.join(cmd)}\n")

try:
    subprocess.run(cmd, check=True, cwd=project_root)
    print("\n✅ Local test completed successfully!")
    print(f"\nCheck outputs in: {output_path}")
except subprocess.CalledProcessError as e:
    print(f"\n❌ Test failed with exit code {e.returncode}")
    sys.exit(1)

