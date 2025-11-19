#!/usr/bin/env python3
"""
Test Housing Price Prediction MLlib Script Locally
===================================================
This script tests the housing ML pipeline in local mode.
"""

import os
import sys
import subprocess

def find_python_with_pyspark():
    """Find Python executable that has PySpark installed."""
    # Try current Python first
    python_candidates = [sys.executable]
    
    # Try venv Python if it exists
    venv_python = os.path.join(os.path.dirname(__file__), ".venv", "bin", "python")
    if os.path.exists(venv_python):
        python_candidates.insert(0, venv_python)
    
    # Try venv python3
    venv_python3 = os.path.join(os.path.dirname(__file__), ".venv", "bin", "python3")
    if os.path.exists(venv_python3):
        python_candidates.insert(0, venv_python3)
    
    # Check each candidate
    for python_exe in python_candidates:
        try:
            result = subprocess.run(
                [python_exe, "-c", "import pyspark; print(pyspark.__version__)"],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                version = result.stdout.strip()
                print(f"✅ Found PySpark {version} in: {python_exe}")
                return python_exe
        except:
            continue
    
    return None

if __name__ == "__main__":
    # Find Python with PySpark
    python_exe = find_python_with_pyspark()
    
    if not python_exe:
        print("❌ PySpark is not installed in any Python environment!")
        print(f"   Current Python: {sys.executable}")
        print("\nTo install PySpark, run one of:")
        print(f"  {sys.executable} -m pip install pyspark")
        print(f"  python3 -m pip install pyspark")
        print("\nOr activate virtual environment and install:")
        print("  source .venv/bin/activate")
        print("  pip install pyspark")
        sys.exit(1)
    
    # Paths
    script_path = os.path.join(os.path.dirname(__file__), "scripts", "housing_ml.py")
    input_path = os.path.join(os.path.dirname(__file__), "data", "housing_dataset.csv")
    output_dir = os.path.join(os.path.dirname(__file__), "results", "housing_ml_output")
    
    # Check if input file exists
    if not os.path.exists(input_path):
        print(f"❌ Input file not found: {input_path}")
        sys.exit(1)
    
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    print("=" * 80)
    print("Testing Housing Price Prediction MLlib Script (Local Mode)")
    print("=" * 80)
    print(f"Script: {script_path}")
    print(f"Input: {input_path}")
    print(f"Output: {output_dir}")
    print(f"Mode: Local")
    print("=" * 80)
    print()
    
    # Run the script using the Python that has PySpark
    cmd = [
        python_exe,
        script_path,
        "--input", input_path,
        "--output", output_dir,
        "--local"
    ]
    
    print(f"Using Python: {python_exe}")
    print()
    
    try:
        result = subprocess.run(cmd, cwd=os.path.dirname(__file__), check=False)
        
        # Check if outputs were created
        if os.path.exists(output_dir):
            output_files = os.listdir(output_dir)
            if output_files:
                print(f"\n📁 Output files created: {len(output_files)} files")
                for f in sorted(output_files)[:10]:
                    file_path = os.path.join(output_dir, f)
                    if os.path.isfile(file_path):
                        size = os.path.getsize(file_path)
                        print(f"   - {f} ({size:,} bytes)")
                    elif os.path.isdir(file_path):
                        print(f"   - {f}/ (directory)")
            else:
                print(f"\n⚠️  Output directory exists but is empty")
        
        if result.returncode == 0:
            print("\n✅ Script completed successfully!")
            print(f"Check outputs in: {output_dir}")
        else:
            print(f"\n❌ Script failed with exit code: {result.returncode}")
            # Check status file if it exists
            status_file = os.path.join(output_dir, "status.txt")
            if os.path.exists(status_file):
                print("\nLast status:")
                with open(status_file, "r") as f:
                    lines = f.readlines()
                    for line in lines[-5:]:
                        print(f"   {line.strip()}")
        
        sys.exit(result.returncode)
    except KeyboardInterrupt:
        print("\n⚠️  Script interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error running script: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

