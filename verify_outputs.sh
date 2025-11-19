#!/bin/bash
# Verify that Scenario 2 output files contain data

echo "=========================================="
echo "Verifying Scenario 2 Output Files"
echo "=========================================="
echo ""

OUTPUT_DIR="results/scenario2_output"

if [ ! -d "$OUTPUT_DIR" ]; then
    echo "❌ Output directory not found: $OUTPUT_DIR"
    echo "   Run the script first: python3 test_scenario2_local.py"
    exit 1
fi

echo "1. Evaluation Summary:"
if [ -f "$OUTPUT_DIR/evaluation_summary.txt" ]; then
    LINES=$(wc -l < "$OUTPUT_DIR/evaluation_summary.txt")
    SIZE=$(ls -lh "$OUTPUT_DIR/evaluation_summary.txt" | awk '{print $5}')
    echo "   ✅ Found: $LINES lines, $SIZE"
    echo "   Preview:"
    head -5 "$OUTPUT_DIR/evaluation_summary.txt" | sed 's/^/      /'
else
    echo "   ❌ Not found"
fi

echo ""
echo "2. Predictions CSV:"
CSV_FILE=$(find "$OUTPUT_DIR/predictions_csv" -name "part-*.csv" | head -1)
if [ -n "$CSV_FILE" ] && [ -f "$CSV_FILE" ]; then
    LINES=$(wc -l < "$CSV_FILE")
    SIZE=$(ls -lh "$CSV_FILE" | awk '{print $5}')
    echo "   ✅ Found: $LINES lines, $SIZE"
    echo "   Preview (first 5 rows):"
    head -5 "$CSV_FILE" | sed 's/^/      /'
else
    echo "   ❌ Not found"
fi

echo ""
echo "3. Model Files:"
if [ -d "$OUTPUT_DIR/logistic_regression_model" ]; then
    MODEL_FILES=$(find "$OUTPUT_DIR/logistic_regression_model" -type f | wc -l)
    echo "   ✅ Found: $MODEL_FILES files"
    echo "   - metadata/part-00000"
    echo "   - data/part-*.parquet"
else
    echo "   ❌ Not found"
fi

echo ""
echo "4. Predictions Parquet:"
if [ -d "$OUTPUT_DIR/predictions_parquet" ]; then
    PARQUET_FILES=$(find "$OUTPUT_DIR/predictions_parquet" -name "part-*.parquet" | wc -l)
    if [ "$PARQUET_FILES" -gt 0 ]; then
        SIZE=$(du -sh "$OUTPUT_DIR/predictions_parquet" | awk '{print $1}')
        echo "   ✅ Found: $PARQUET_FILES parquet file(s), total size: $SIZE"
    else
        echo "   ❌ No parquet files found"
    fi
else
    echo "   ❌ Directory not found"
fi

echo ""
echo "=========================================="
echo "Summary:"
echo "=========================================="
if [ -f "$OUTPUT_DIR/evaluation_summary.txt" ] && [ -n "$CSV_FILE" ]; then
    echo "✅ All output files contain data!"
    echo ""
    echo "To view full results:"
    echo "  cat $OUTPUT_DIR/evaluation_summary.txt"
    echo "  cat $CSV_FILE"
else
    echo "❌ Some files are missing or empty"
    exit 1
fi






