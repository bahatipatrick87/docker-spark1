# PowerPoint Presentation - Image & Screenshot Guide

## 📊 Presentation: Sales_Prediction_Presentation_v2.pptx (15 Slides)

This guide provides detailed instructions for adding images and screenshots to make your presentation impressive for your professor.

---

## 🖼️ Required Images & Screenshots

### Slide 3: Dataset Overview
**What to Add:**
- Screenshot of the dataset CSV file showing sample data
- Or screenshot of data in Excel/text editor

**How to Capture:**
```bash
# Option 1: View dataset
head -10 data/customer_sales_data.csv

# Option 2: Open in Excel and take screenshot
# Option 3: Use the sample file
cat presentation_screenshots/dataset_sample.txt
```

**File Location:** `data/customer_sales_data.csv`

**Screenshot Tips:**
- Show first 10-15 rows
- Include column headers
- Make sure data is clearly visible
- Use a clean, professional appearance

---

### Slide 9: Implementation - Code
**What to Add:**
- Screenshot of code execution in terminal
- Or screenshot of code in your IDE/editor
- Show the script running with output

**How to Capture:**
```bash
# Run the script and capture output
python3 test_sales_prediction_local.py

# Or take screenshot of the script file
# File: scripts/sales_prediction.py
```

**Screenshot Tips:**
- Show code with syntax highlighting
- Include terminal output showing execution
- Highlight key sections (feature selection, model training)
- Make code readable (zoom in if needed)

---

### Slide 10: Results - Model Performance
**What to Add:**
- Screenshot of evaluation summary
- Or create a visualization/chart of the metrics
- Bar chart or visualization showing R², RMSE, MAE

**How to Capture:**
```bash
# View evaluation summary
cat results/sales_prediction_output/evaluation_summary.txt

# Or create a chart in Excel/Python
```

**Visualization Ideas:**
- Bar chart comparing metrics
- R² score highlighted
- Pie chart showing model performance
- Metric comparison table

**File Location:** `results/sales_prediction_output/evaluation_summary.txt`

---

### Slide 11: Sample Predictions
**What to Add:**
- Screenshot of predictions CSV file
- Or screenshot of predictions displayed in terminal/Excel
- Show actual vs predicted values

**How to Capture:**
```bash
# View predictions
head -20 results/sales_prediction_output/predictions_all_csv/part-*.csv

# Or open in Excel and take screenshot
```

**Screenshot Tips:**
- Show 10-15 prediction examples
- Include customer_id, actual revenue, predicted revenue
- Highlight accurate predictions
- Show error percentages

**File Location:** `results/sales_prediction_output/predictions_all_csv/`

---

### Slide 12: System Architecture
**What to Add:**
- Architecture diagram showing data flow
- Can be created using:
  - PowerPoint shapes and connectors
  - draw.io (https://app.diagrams.net/)
  - Lucidchart
  - Excalidraw

**Diagram Should Show:**
```
Data Source (CSV)
    ↓
Spark Cluster (Master + 2 Workers)
    ↓
Data Exploration (Filter, GroupBy, Aggregation)
    ↓
Feature Selection (Correlation Analysis)
    ↓
Feature Engineering (Encoding, Assembly)
    ↓
Model Training (Linear Regression)
    ↓
Model Evaluation & Predictions
    ↓
Output Files (Model, Predictions, Metrics)
```

**Creation Tools:**
1. **PowerPoint Shapes:**
   - Use rectangles for components
   - Use arrows for flow
   - Use different colors for different stages

2. **draw.io:**
   - Free online tool
   - Professional diagrams
   - Export as PNG/JPG

3. **Lucidchart:**
   - Professional diagrams
   - Many templates available

**Tips:**
- Use consistent colors
- Make arrows clear
- Add labels to each component
- Keep it simple and clear

---

### Slide 13: Deployment & Output
**What to Add:**
- Screenshot of Docker containers running
- Screenshot of output directory structure
- Screenshot of terminal showing deployment

**How to Capture:**
```bash
# Docker containers
docker ps

# Output files structure
ls -lah results/sales_prediction_output/
tree results/sales_prediction_output/

# Or use the capture script
./capture_screenshots.sh
```

**Screenshot Tips:**
- Show all running containers
- Show output directory with all files
- Highlight key outputs (model, predictions, summary)
- Make it clear and organized

---

## 📸 Quick Capture Script

Run this script to generate all screenshot materials:

```bash
./capture_screenshots.sh
```

This will create files in `presentation_screenshots/` directory that you can screenshot or use directly.

---

## 🎨 Creating Visualizations

### Evaluation Metrics Chart

**Option 1: Excel/Google Sheets**
1. Create a bar chart with metrics
2. Highlight R² score in a different color
3. Add data labels
4. Export as PNG

**Option 2: Python (matplotlib)**
```python
import matplotlib.pyplot as plt
import pandas as pd

metrics = {
    'RMSE': 421.28,
    'MAE': 339.75,
    'R²': 0.9513,
    'MPE': 21.22
}

df = pd.DataFrame(list(metrics.items()), columns=['Metric', 'Value'])
plt.bar(df['Metric'], df['Value'])
plt.title('Model Performance Metrics')
plt.ylabel('Value')
plt.savefig('metrics_chart.png', dpi=300)
```

### Predictions Scatter Plot

```python
import matplotlib.pyplot as plt
import pandas as pd

# Load predictions
df = pd.read_csv('results/sales_prediction_output/predictions_all_csv/part-*.csv')

# Create scatter plot
plt.scatter(df['predicted_revenue'], df['prediction'], alpha=0.6)
plt.plot([0, 10000], [0, 10000], 'r--', label='Perfect Prediction')
plt.xlabel('Actual Revenue')
plt.ylabel('Predicted Revenue')
plt.title('Actual vs Predicted Revenue')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('predictions_scatter.png', dpi=300)
```

---

## 📝 Step-by-Step: Adding Images to PowerPoint

### Method 1: Direct Insertion

1. **Open PowerPoint:**
   - Open `Sales_Prediction_Presentation_v2.pptx`

2. **Navigate to Slide:**
   - Go to the slide where you want to add an image
   - Example: Slide 3 for dataset screenshot

3. **Insert Image:**
   - Click `Insert` → `Pictures` → `This Device`
   - Select your screenshot/image
   - Resize and position as needed

4. **Adjust Image:**
   - Right-click image → `Format Picture`
   - Adjust brightness, contrast if needed
   - Add border if desired
   - Use `Picture Tools` → `Format` for more options

5. **Remove Placeholder Text:**
   - Delete the gray placeholder text (📸 Add screenshot...)
   - Or move it to a less prominent position

### Method 2: Replace Placeholder

1. **Find Placeholder:**
   - Look for gray italic text indicating image placement
   - Example: "📸 Add dataset sample screenshot here"

2. **Delete Placeholder:**
   - Select the text box
   - Press Delete

3. **Insert Image:**
   - Insert your image in that location
   - Resize to fit the space

---

## 🎯 Image Requirements

### General Guidelines:
- **Resolution:** At least 1920x1080 for clear display
- **Format:** PNG or JPG
- **Size:** Optimize for file size (keep under 2MB per image)
- **Quality:** High quality, clear and readable
- **Consistency:** Use similar styling across all images

### Specific Requirements:

**Screenshots:**
- Clear and readable text
- Good contrast
- Professional appearance
- Relevant content visible

**Diagrams:**
- Clean and simple
- Consistent colors
- Clear labels
- Professional appearance

**Charts:**
- Clear axis labels
- Good color contrast
- Data labels if needed
- Professional styling

---

## ✅ Checklist

Before presenting, ensure:

- [ ] Slide 3: Dataset screenshot added
- [ ] Slide 9: Code execution screenshot added
- [ ] Slide 10: Results visualization added
- [ ] Slide 11: Predictions table screenshot added
- [ ] Slide 12: Architecture diagram added
- [ ] Slide 13: Docker containers & output files screenshots added
- [ ] All images are clear and readable
- [ ] Placeholder text removed or replaced
- [ ] Images are properly sized and positioned
- [ ] Presentation tested on presentation computer

---

## 🚀 Quick Tips

1. **Use High-Quality Screenshots:**
   - Take screenshots at full resolution
   - Use tools like Snagit or built-in screenshot tools
   - Ensure text is readable

2. **Create Professional Diagrams:**
   - Use consistent colors
   - Keep it simple
   - Use arrows to show flow
   - Add labels clearly

3. **Optimize Images:**
   - Compress images if file size is large
   - Use PNG for screenshots
   - Use JPG for photos
   - Keep presentation file size reasonable

4. **Test Presentation:**
   - Test on the actual presentation computer
   - Ensure images display correctly
   - Check resolution and clarity
   - Verify all images are visible

---

## 📞 Need Help?

If you need help:
- Check the capture script: `./capture_screenshots.sh`
- Review sample files in `presentation_screenshots/`
- Use online tools for diagrams (draw.io, Lucidchart)
- Test images before the presentation

---

**Good luck with your presentation!** 🎉

---

**Last Updated:** November 2024  
**Version:** 2.0  
**Status:** ✅ Ready for image addition

