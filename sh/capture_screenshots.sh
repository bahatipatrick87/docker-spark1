#!/bin/bash
# Script to help capture screenshots for the presentation

echo "=========================================="
echo "Capturing Screenshots for Presentation"
echo "=========================================="
echo ""

# Create screenshots directory
mkdir -p presentation_screenshots
cd presentation_screenshots

echo "1. Capturing dataset sample..."
head -10 ../data/customer_sales_data.csv > dataset_sample.txt
echo "   ✅ Saved to: presentation_screenshots/dataset_sample.txt"
echo "   📸 Take a screenshot of this file or open in Excel"
echo ""

echo "2. Capturing evaluation summary..."
cat ../results/sales_prediction_output/evaluation_summary.txt > evaluation_summary.txt
echo "   ✅ Saved to: presentation_screenshots/evaluation_summary.txt"
echo "   📸 Take a screenshot of this file"
echo ""

echo "3. Capturing predictions sample..."
head -20 ../results/sales_prediction_output/predictions_all_csv/part-*.csv 2>/dev/null > predictions_sample.txt
echo "   ✅ Saved to: presentation_screenshots/predictions_sample.txt"
echo "   📸 Take a screenshot of this file or open in Excel"
echo ""

echo "4. Capturing output files structure..."
ls -lah ../results/sales_prediction_output/ > output_structure.txt
echo "   ✅ Saved to: presentation_screenshots/output_structure.txt"
echo "   📸 Take a screenshot of: ls -lah results/sales_prediction_output/"
echo ""

echo "5. Docker containers status..."
docker ps 2>/dev/null > docker_containers.txt || echo "Docker not running or containers not started" > docker_containers.txt
echo "   ✅ Saved to: presentation_screenshots/docker_containers.txt"
echo "   📸 Take a screenshot of: docker ps"
echo ""

echo "6. Code sample (key sections)..."
echo "   📸 Take screenshots of:"
echo "      - scripts/sales_prediction.py (feature engineering section)"
echo "      - scripts/sales_prediction.py (model training section)"
echo "      - scripts/sales_prediction.py (evaluation section)"
echo ""

echo "=========================================="
echo "Screenshot Guide:"
echo "=========================================="
echo ""
echo "Slide 7 - Dataset Sample:"
echo "  • Screenshot: presentation_screenshots/dataset_sample.txt"
echo "  • Or: Open data/customer_sales_data.csv in Excel"
echo ""
echo "Slide 11 - Code Execution:"
echo "  • Screenshot: Terminal running test_sales_prediction_local.py"
echo "  • Or: Screenshot of scripts/sales_prediction.py in IDE"
echo ""
echo "Slide 12 - Results:"
echo "  • Screenshot: presentation_screenshots/evaluation_summary.txt"
echo "  • Or: Create a chart of the metrics"
echo ""
echo "Slide 13 - Predictions:"
echo "  • Screenshot: presentation_screenshots/predictions_sample.txt"
echo "  • Or: Open predictions CSV in Excel"
echo ""
echo "Slide 15 - Architecture:"
echo "  • Create diagram using PowerPoint shapes or draw.io"
echo "  • Show: Data → Spark Cluster → ML Pipeline → Output"
echo ""
echo "Slide 16 - Deployment:"
echo "  • Screenshot: docker ps output"
echo "  • Or: Screenshot of docker-compose up"
echo ""
echo "Slide 17 - Output Files:"
echo "  • Screenshot: ls -lah results/sales_prediction_output/"
echo "  • Or: presentation_screenshots/output_structure.txt"
echo ""
echo "=========================================="
echo "✅ Ready! Now take screenshots and add them to the PowerPoint"
echo "=========================================="

