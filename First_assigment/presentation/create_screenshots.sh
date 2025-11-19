#!/bin/bash
# Create screenshots for Housing Price Prediction presentation

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Go up from presentation/ to project root
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SCREENSHOT_DIR="$SCRIPT_DIR/presentation_images"

mkdir -p "$SCREENSHOT_DIR"

echo "============================================================"
echo "Creating Screenshots for Presentation"
echo "============================================================"

# 1. Dataset sample screenshot
echo "[1] Creating dataset sample screenshot..."
head -10 "$PROJECT_ROOT/data/housing_dataset.csv" > "$SCREENSHOT_DIR/dataset_sample.txt"
echo "✅ Dataset sample saved"

# 2. Docker containers screenshot
echo "[2] Creating Docker containers screenshot..."
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}" > "$SCREENSHOT_DIR/docker_containers.txt"
echo "✅ Docker containers info saved"

# 3. Evaluation summary screenshot
echo "[3] Creating evaluation summary screenshot..."
if [ -f "$PROJECT_ROOT/results/housing_ml_output/evaluation_summary.txt" ]; then
    cat "$PROJECT_ROOT/results/housing_ml_output/evaluation_summary.txt" > "$SCREENSHOT_DIR/evaluation_summary.txt"
    echo "✅ Evaluation summary saved"
else
    echo "⚠️  Evaluation summary not found"
fi

# 4. Predictions sample screenshot
echo "[4] Creating predictions sample screenshot..."
if ls "$PROJECT_ROOT/results/housing_ml_output/predictions_csv/part-00000"* 1> /dev/null 2>&1; then
    head -20 "$PROJECT_ROOT/results/housing_ml_output/predictions_csv/part-00000"* > "$SCREENSHOT_DIR/predictions_sample.txt" 2>/dev/null || true
    echo "✅ Predictions sample saved"
else
    echo "⚠️  Predictions file not found"
fi

# 5. Output structure screenshot
echo "[5] Creating output structure screenshot..."
ls -lah "$PROJECT_ROOT/results/housing_ml_output/" > "$SCREENSHOT_DIR/output_structure.txt" 2>/dev/null || true
echo "✅ Output structure saved"

echo ""
echo "============================================================"
echo "Screenshots Created Successfully!"
echo "============================================================"
echo "📁 Location: $SCREENSHOT_DIR"
echo ""
echo "Note: These are text files. For actual images:"
echo "  1. Open each .txt file"
echo "  2. Take a screenshot"
echo "  3. Save as .png in the same directory"
echo "  4. Run the presentation script again to auto-add images"
echo "============================================================"

