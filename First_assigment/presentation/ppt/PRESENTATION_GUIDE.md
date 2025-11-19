# PowerPoint Presentation Guide

## 📊 Presentation Created Successfully!

Your PowerPoint presentation has been generated: **`Sales_Prediction_Presentation.pptx`**

---

## 🖼️ Adding Screenshots and Images

This guide will help you add screenshots and images to enhance your presentation.

### Required Screenshots

#### **Slide 7: Dataset Sample**
**What to capture:**
- Screenshot of the CSV file showing sample data
- Or screenshot of the data file opened in Excel/Text Editor

**How to capture:**
```bash
# View the dataset
head -10 data/customer_sales_data.csv

# Or open in a text editor and take screenshot
```

**File location:** `data/customer_sales_data.csv`

---

#### **Slide 11: Implementation - Code**
**What to capture:**
- Screenshot of the code execution in terminal
- Or screenshot of the code in your IDE/editor

**How to capture:**
```bash
# Run the script and capture the output
python3 test_sales_prediction_local.py

# Or take screenshot of scripts/sales_prediction.py in your IDE
```

**File location:** `scripts/sales_prediction.py`

---

#### **Slide 12: Results - Model Performance**
**What to capture:**
- Screenshot of the evaluation summary
- Or create a visualization/chart of the metrics

**How to capture:**
```bash
# View evaluation summary
cat results/sales_prediction_output/evaluation_summary.txt

# Or take screenshot of the file content
```

**File location:** `results/sales_prediction_output/evaluation_summary.txt`

---

#### **Slide 13: Results - Sample Predictions**
**What to capture:**
- Screenshot of predictions CSV file
- Or screenshot of predictions displayed in terminal

**How to capture:**
```bash
# View predictions
head -20 results/sales_prediction_output/predictions_all_csv/part-*.csv

# Or open the CSV file and take screenshot
```

**File location:** `results/sales_prediction_output/predictions_all_csv/`

---

#### **Slide 15: System Architecture**
**What to capture:**
- Architecture diagram (can be created using tools like draw.io, Lucidchart, or PowerPoint's shapes)
- Or screenshot of Docker containers running

**How to capture:**
```bash
# Check running containers
docker ps

# Or create a diagram showing:
# - Data Source → Spark Cluster → ML Pipeline → Output Files
```

**Diagram tools:**
- PowerPoint shapes and connectors
- draw.io (https://app.diagrams.net/)
- Lucidchart
- Excalidraw

---

#### **Slide 16: Deployment Options**
**What to capture:**
- Screenshot of Docker containers running
- Or screenshot of terminal showing docker-compose up

**How to capture:**
```bash
# Start containers
docker-compose up -d

# Check status
docker ps

# Take screenshot of the terminal output
```

---

#### **Slide 17: Output Files**
**What to capture:**
- Screenshot of the output directory structure
- Or screenshot showing all generated files

**How to capture:**
```bash
# List output files
ls -lah results/sales_prediction_output/

# Or use tree command
tree results/sales_prediction_output/
```

**File location:** `results/sales_prediction_output/`

---

## 📝 Step-by-Step Instructions

### Method 1: Adding Images in PowerPoint

1. **Open the presentation:**
   - Open `Sales_Prediction_Presentation.pptx` in Microsoft PowerPoint

2. **Navigate to the slide:**
   - Go to the slide where you want to add an image

3. **Insert image:**
   - Click `Insert` → `Pictures` → `This Device`
   - Select your screenshot/image
   - Resize and position as needed

4. **Adjust image:**
   - Right-click image → `Format Picture`
   - Adjust brightness, contrast, or add borders
   - Use `Picture Tools` → `Format` for more options

### Method 2: Using Python Script (Advanced)

You can modify the `create_presentation.py` script to automatically add images:

```python
# Add this to the script where you want to insert an image
from pptx.util import Inches

# Insert image
slide.shapes.add_picture(
    'path/to/image.png',
    Inches(1),  # Left position
    Inches(2),  # Top position
    width=Inches(8),  # Width
    height=Inches(4)  # Height
)
```

---

## 🎨 Recommended Screenshots

### 1. Dataset Sample Screenshot
- **What:** First 10-15 rows of the CSV file
- **Where:** Slide 7
- **Tool:** Text editor, Excel, or terminal

### 2. Code Execution Screenshot
- **What:** Terminal showing script execution
- **Where:** Slide 11
- **Tool:** Terminal/Command Prompt

### 3. Results Visualization
- **What:** Evaluation metrics or charts
- **Where:** Slide 12
- **Tool:** Can create charts in Excel or Python

### 4. Predictions Table
- **What:** Sample predictions from CSV
- **Where:** Slide 13
- **Tool:** Excel, CSV viewer, or terminal

### 5. Architecture Diagram
- **What:** Visual diagram of the system
- **Where:** Slide 15
- **Tool:** PowerPoint shapes, draw.io, or Lucidchart

### 6. Docker Containers
- **What:** Docker containers running
- **Where:** Slide 16
- **Tool:** Terminal showing `docker ps` output

### 7. Output Files Structure
- **What:** Directory tree of output files
- **Where:** Slide 17
- **Tool:** Terminal showing `ls -lah` or `tree` output

---

## 📊 Creating Visualizations

### Evaluation Metrics Chart

You can create a bar chart or visualization of the metrics:

**Data:**
- RMSE: 421.28
- MAE: 339.75
- R²: 0.9513
- MPE: 21.22%

**Tools:**
- Excel/Google Sheets
- Python (matplotlib)
- PowerPoint charts

### Predictions Scatter Plot

Create a scatter plot showing:
- X-axis: Actual Revenue
- Y-axis: Predicted Revenue
- Ideal line: y = x (perfect predictions)

**Python code:**
```python
import matplotlib.pyplot as plt
import pandas as pd

# Load predictions
df = pd.read_csv('results/sales_prediction_output/predictions_all_csv/part-*.csv')

# Create scatter plot
plt.scatter(df['predicted_revenue'], df['prediction'])
plt.plot([0, 10000], [0, 10000], 'r--', label='Perfect Prediction')
plt.xlabel('Actual Revenue')
plt.ylabel('Predicted Revenue')
plt.title('Actual vs Predicted Revenue')
plt.legend()
plt.savefig('predictions_scatter.png')
```

---

## 🎯 Quick Capture Script

Create a script to help capture screenshots:

```bash
#!/bin/bash
# capture_screenshots.sh

echo "Capturing screenshots for presentation..."

# 1. Dataset sample
head -10 data/customer_sales_data.csv > dataset_sample.txt
echo "✅ Dataset sample saved to dataset_sample.txt"

# 2. Evaluation summary
cat results/sales_prediction_output/evaluation_summary.txt > evaluation_summary.txt
echo "✅ Evaluation summary saved to evaluation_summary.txt"

# 3. Predictions sample
head -20 results/sales_prediction_output/predictions_all_csv/part-*.csv > predictions_sample.txt
echo "✅ Predictions sample saved to predictions_sample.txt"

# 4. Output files structure
tree results/sales_prediction_output/ > output_structure.txt
echo "✅ Output structure saved to output_structure.txt"

echo "📸 Now take screenshots of these files or terminal outputs"
```

---

## ✅ Checklist

Before presenting, make sure you have:

- [ ] Added dataset sample screenshot (Slide 7)
- [ ] Added code execution screenshot (Slide 11)
- [ ] Added results visualization (Slide 12)
- [ ] Added predictions table screenshot (Slide 13)
- [ ] Added architecture diagram (Slide 15)
- [ ] Added Docker containers screenshot (Slide 16)
- [ ] Added output files screenshot (Slide 17)
- [ ] Reviewed all slides for accuracy
- [ ] Tested the presentation
- [ ] Prepared for Q&A

---

## 🎓 Presentation Tips

1. **Keep it simple:** Don't overcrowd slides with too much information
2. **Use visuals:** Images and diagrams help explain concepts
3. **Practice:** Rehearse your presentation multiple times
4. **Be prepared:** Know your code and results well
5. **Engage audience:** Ask questions and encourage discussion

---

## 📞 Need Help?

If you need help adding images or modifying the presentation:
- Check PowerPoint documentation
- Use online tutorials for PowerPoint image insertion
- Refer to the python-pptx documentation for programmatic changes

---

## 🚀 Final Steps

1. **Open the presentation:**
   ```bash
   open Sales_Prediction_Presentation.pptx
   # Or on Windows:
   # start Sales_Prediction_Presentation.pptx
   ```

2. **Add screenshots:** Follow the instructions above

3. **Review slides:** Make sure all information is accurate

4. **Practice presentation:** Rehearse your talk

5. **Present:** Good luck! 🎉

---

**Good luck with your presentation!** 🎯

