#!/usr/bin/env python3
"""
Generate PowerPoint presentation for Sales Prediction Project
Requires: pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
import os

def create_presentation():
    """Create PowerPoint presentation for Sales Prediction project."""
    
    # Create presentation object
    prs = Presentation()
    
    # Set slide dimensions (16:9 aspect ratio)
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define colors
    title_color = RGBColor(31, 78, 121)  # Dark blue
    subtitle_color = RGBColor(68, 114, 196)  # Blue
    text_color = RGBColor(0, 0, 0)  # Black
    accent_color = RGBColor(237, 125, 49)  # Orange
    
    # Slide 1: Title Slide
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(240, 240, 240)
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "Sales Prediction using Linear Regression"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    title_para.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(8), Inches(0.8))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Apache Spark MLlib & PySpark"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(28)
    subtitle_para.font.color.rgb = subtitle_color
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    # Project info
    info_box = slide.shapes.add_textbox(Inches(1), Inches(4.8), Inches(8), Inches(2))
    info_frame = info_box.text_frame
    info_frame.text = "Machine Learning Project\n\nCourse: [Your Course Name]\nStudent: [Your Name]\nDate: November 2024"
    info_para = info_frame.paragraphs[0]
    info_para.font.size = Pt(18)
    info_para.font.color.rgb = text_color
    info_para.alignment = PP_ALIGN.CENTER
    
    # Slide 2: Agenda
    slide = prs.slides.add_slide(prs.slide_layouts[1])  # Title and Content
    title = slide.shapes.title
    title.text = "Agenda"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "1. Introduction & Problem Statement"
    p = tf.add_paragraph()
    p.text = "2. Dataset Overview"
    p = tf.add_paragraph()
    p.text = "3. Methodology & Architecture"
    p = tf.add_paragraph()
    p.text = "4. Implementation Details"
    p = tf.add_paragraph()
    p.text = "5. Results & Evaluation"
    p = tf.add_paragraph()
    p.text = "6. Conclusion & Future Work"
    
    for para in tf.paragraphs:
        para.font.size = Pt(24)
        para.space_after = Pt(12)
    
    # Slide 3: Introduction
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Introduction"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Problem Statement"
    p = tf.add_paragraph()
    p.text = "Business Challenge:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Predict customer revenue to optimize marketing strategies"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "• Forecast sales for better inventory management"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "• Identify high-value customers"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "Solution:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Machine Learning model using Linear Regression"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "• Distributed computing with Apache Spark"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "• Scalable ML pipeline with PySpark MLlib"
    p.level = 2
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # Slide 4: Why Linear Regression?
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Why Linear Regression?"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "✅ Suitable for Continuous Prediction"
    p = tf.add_paragraph()
    p.text = "  • Predicts revenue (continuous value)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Interpretable Results"
    p = tf.add_paragraph()
    p.text = "  • Easy to understand relationships"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Fast Training"
    p = tf.add_paragraph()
    p.text = "  • Efficient algorithm"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Baseline Model"
    p = tf.add_paragraph()
    p.text = "  • Good starting point"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(22)
        para.space_after = Pt(10)
    
    # Slide 5: Technology Stack
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Technology Stack"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Core Technologies:"
    p = tf.add_paragraph()
    p.text = "• Apache Spark 3.x: Distributed computing framework"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• PySpark: Python API for Spark"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• MLlib: Machine learning library"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Linear Regression: Regression algorithm"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Infrastructure:"
    p = tf.add_paragraph()
    p.text = "• Docker: Containerization"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Spark Cluster: Master-Worker architecture"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• HDFS: Distributed file system (optional)"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # Slide 6: Dataset Overview
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Dataset Overview"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Dataset Characteristics:"
    p = tf.add_paragraph()
    p.text = "• Size: 100 customer records"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Features: 12 features + 1 target variable"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Target: predicted_revenue (continuous)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Feature Categories:"
    p = tf.add_paragraph()
    p.text = "• Demographic: Age, Annual Income, Region"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Behavioral: Spending Score, Purchase Frequency, Website Visits"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Product: Product Category, Average Order Value"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Engagement: Membership Years, Promotion Usage"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # Slide 7: Dataset Sample
    slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Dataset Sample"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Table with sample data
    table_data = [
        ["Customer ID", "Age", "Income", "Spending Score", "Category", "Revenue"],
        ["1", "25", "15000", "39", "Electronics", "$1,252.50"],
        ["2", "35", "35000", "81", "Clothing", "$2,169.00"],
        ["3", "45", "86000", "6", "Home", "$900.00"],
    ]
    
    # Create table
    rows = len(table_data)
    cols = len(table_data[0])
    table = slide.shapes.add_table(rows, cols, Inches(0.5), Inches(1.5), Inches(9), Inches(2.5)).table
    
    for i, row_data in enumerate(table_data):
        for j, cell_data in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = cell_data
            cell.fill.solid()
            if i == 0:  # Header row
                cell.fill.fore_color.rgb = title_color
                for para in cell.text_frame.paragraphs:
                    para.font.color.rgb = RGBColor(255, 255, 255)
                    para.font.bold = True
                    para.font.size = Pt(14)
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(12)
    
    # Statistics
    stats_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(2))
    stats_frame = stats_box.text_frame
    stats_frame.text = "Key Statistics:"
    p = stats_frame.add_paragraph()
    p.text = "• Revenue Range: $650 - $8,336"
    p = stats_frame.add_paragraph()
    p.text = "• Mean Revenue: ~$3,200"
    p = stats_frame.add_paragraph()
    p.text = "• Standard Deviation: ~$2,100"
    
    for para in stats_frame.paragraphs:
        para.font.size = Pt(18)
        para.space_after = Pt(8)
    
    # Slide 8: Methodology
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Methodology"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "ML Pipeline Stages:"
    p = tf.add_paragraph()
    p.text = "1. Data Exploration (EDA)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Statistical analysis, Missing value detection"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "2. Data Preprocessing"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Type casting, Null handling, Data cleaning"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "3. Feature Engineering"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Categorical encoding, Feature assembly"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "4. Model Training"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Linear Regression, Hyperparameter tuning, Train/Test split (80/20)"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "5. Model Evaluation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Multiple metrics, Performance analysis"
    p.level = 2
    
    for para in tf.paragraphs:
        para.font.size = Pt(18)
        para.space_after = Pt(6)
    
    # Slide 9: Feature Engineering
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Feature Engineering"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Categorical Encoding:"
    p = tf.add_paragraph()
    p.text = "String Indexing:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Convert categorical to numeric indices"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "  • Examples: 'Electronics' → 0, 'Clothing' → 1"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "One-Hot Encoding:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Create binary columns for each category"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "  • Prevents ordinal bias, Improves model performance"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "Feature Assembly:"
    p = tf.add_paragraph()
    p.text = "  • Combine all features into a single vector"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • 9 numeric features + 2 encoded categorical features"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Total: 11 features in feature vector"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(18)
        para.space_after = Pt(6)
    
    # Slide 10: Model Architecture
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Model Architecture"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Linear Regression Model:"
    p = tf.add_paragraph()
    p.text = "Formula: Revenue = β₀ + β₁×Age + β₂×Income + ... + βₙ×Featureₙ + ε"
    p.level = 1
    p.font.name = "Courier New"
    p.font.size = Pt(16)
    p = tf.add_paragraph()
    p.text = "Hyperparameters:"
    p = tf.add_paragraph()
    p.text = "  • Max Iterations: 100"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Regularization (L2): 0.3"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Elastic Net: 0.8"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Solver: Normal equation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Train/Test Split:"
    p = tf.add_paragraph()
    p.text = "  • Training: 80% (83 records)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Testing: 20% (17 records)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "  • Random Seed: 42"
    p.level = 1
    
    for para in tf.paragraphs:
        if para.font.name != "Courier New":
            para.font.size = Pt(18)
        para.space_after = Pt(6)
    
    # Slide 11: Implementation - Code
    slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Implementation - Code Structure"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Code box
    code_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5))
    code_frame = code_box.text_frame
    code_frame.word_wrap = True
    code_text = """# 1. Load Data
data = spark.read.csv("customer_sales_data.csv", header=True, inferSchema=True)

# 2. Explore & Preprocess
data = explore_data(spark, data)
data = preprocess_data(data)

# 3. Feature Engineering
final_data, feature_names = create_features(data)

# 4. Split Data
train_data, test_data = final_data.randomSplit([0.8, 0.2], seed=42)

# 5. Train Model
lr = LinearRegression(
    featuresCol="features",
    labelCol="predicted_revenue",
    maxIter=100,
    regParam=0.3,
    elasticNetParam=0.8
)
model = lr.fit(train_data)

# 6. Evaluate
predictions = model.transform(test_data)
metrics = evaluate_model(predictions)"""
    
    code_frame.text = code_text
    for para in code_frame.paragraphs:
        para.font.name = "Courier New"
        para.font.size = Pt(14)
        para.space_after = Pt(4)
    
    # Add background color to code box
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = RGBColor(245, 245, 245)
    code_box.line.color.rgb = RGBColor(200, 200, 200)
    code_box.line.width = Pt(1)
    
    # Slide 12: Results - Model Performance
    slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Results: Model Performance"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Results table
    results_data = [
        ["Metric", "Value", "Interpretation"],
        ["RMSE", "421.28", "Average prediction error"],
        ["MAE", "339.75", "Mean absolute error"],
        ["R²", "0.9513", "95.13% variance explained"],
        ["MPE", "21.22%", "Mean percentage error"],
    ]
    
    table = slide.shapes.add_table(len(results_data), len(results_data[0]), 
                                   Inches(1), Inches(1.5), Inches(8), Inches(2.5)).table
    
    for i, row_data in enumerate(results_data):
        for j, cell_data in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = cell_data
            cell.fill.solid()
            if i == 0:  # Header
                cell.fill.fore_color.rgb = title_color
                for para in cell.text_frame.paragraphs:
                    para.font.color.rgb = RGBColor(255, 255, 255)
                    para.font.bold = True
                    para.font.size = Pt(16)
            elif i == 3:  # R² row - highlight
                cell.fill.fore_color.rgb = RGBColor(255, 242, 204)
                for para in cell.text_frame.paragraphs:
                    para.font.bold = True
                    para.font.size = Pt(16)
                    if j == 1:
                        para.font.color.rgb = RGBColor(0, 128, 0)
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(14)
    
    # Interpretation
    interp_box = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(2))
    interp_frame = interp_box.text_frame
    interp_frame.text = "Model Interpretation:"
    p = interp_frame.add_paragraph()
    p.text = "✅ Excellent Model Fit"
    p.font.bold = True
    p.font.size = Pt(20)
    p = interp_frame.add_paragraph()
    p.text = "• R² = 0.9513 (> 0.7 threshold)"
    p = interp_frame.add_paragraph()
    p.text = "• Model explains 95.13% of revenue variance"
    p = interp_frame.add_paragraph()
    p.text = "• Highly accurate predictions"
    
    for para in interp_frame.paragraphs[1:]:
        para.font.size = Pt(16)
        para.space_after = Pt(6)
    
    # Slide 13: Results - Sample Predictions
    slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "Results: Sample Predictions"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Predictions table
    pred_data = [
        ["Customer ID", "Actual Revenue", "Predicted Revenue", "Error", "Error %"],
        ["4", "$4,803.75", "$4,607.40", "$196.35", "4.1%"],
        ["37", "$3,255.00", "$4,029.86", "$774.86", "23.8%"],
        ["80", "$1,930.50", "$2,147.77", "$217.27", "11.3%"],
        ["41", "$1,380.00", "$1,387.09", "$7.09", "0.5%"],
        ["13", "$4,412.25", "$4,602.24", "$189.99", "4.3%"],
    ]
    
    table = slide.shapes.add_table(len(pred_data), len(pred_data[0]), 
                                   Inches(0.5), Inches(1.3), Inches(9), Inches(3)).table
    
    for i, row_data in enumerate(pred_data):
        for j, cell_data in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = cell_data
            cell.fill.solid()
            if i == 0:  # Header
                cell.fill.fore_color.rgb = title_color
                for para in cell.text_frame.paragraphs:
                    para.font.color.rgb = RGBColor(255, 255, 255)
                    para.font.bold = True
                    para.font.size = Pt(12)
            else:
                cell.fill.fore_color.rgb = RGBColor(255, 255, 255)
                for para in cell.text_frame.paragraphs:
                    para.font.size = Pt(11)
    
    # Summary
    summary_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.8), Inches(9), Inches(1.5))
    summary_frame = summary_box.text_frame
    summary_frame.text = "Summary:"
    p = summary_frame.add_paragraph()
    p.text = "• Average Error: 21.22%"
    p = summary_frame.add_paragraph()
    p.text = "• Most Predictions: Within 20% of actual values"
    
    for para in summary_frame.paragraphs:
        para.font.size = Pt(18)
        para.space_after = Pt(8)
    
    # Slide 14: Key Insights
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Key Insights"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Business Value:"
    p = tf.add_paragraph()
    p.text = "1. Revenue Prediction"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Accurate forecasting (95% R²)"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "2. Customer Segmentation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Identify high-value customers"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "3. Resource Optimization"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Optimize inventory, Allocate marketing budget"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "Technical Achievements:"
    p = tf.add_paragraph()
    p.text = "• Distributed ML pipeline"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Scalable architecture"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Production-ready model"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # Slide 15: Architecture Diagram (Text representation)
    slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = "System Architecture"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    
    # Architecture text
    arch_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(5))
    arch_frame = arch_box.text_frame
    arch_frame.text = """Data Source (CSV File)
         ↓
Spark Cluster
  • Master Node
  • Worker Nodes (x2)
         ↓
ML Pipeline
  • Data Exploration (EDA)
  • Preprocessing
  • Feature Engineering
  • Model Training
  • Evaluation
         ↓
Output Files
  • Trained Model
  • Predictions (CSV/Parquet)
  • Evaluation Metrics"""
    
    for para in arch_frame.paragraphs:
        para.font.name = "Courier New"
        para.font.size = Pt(16)
        para.space_after = Pt(4)
    
    # Note about adding diagram image
    note_box = slide.shapes.add_textbox(Inches(1), Inches(6), Inches(8), Inches(1))
    note_frame = note_box.text_frame
    note_frame.text = "💡 Tip: Add architecture diagram image here for better visualization"
    note_para = note_frame.paragraphs[0]
    note_para.font.size = Pt(14)
    note_para.font.italic = True
    note_para.font.color.rgb = RGBColor(128, 128, 128)
    
    # Slide 16: Deployment
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Deployment Options"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Local Execution:"
    p = tf.add_paragraph()
    p.text = "python3 test_sales_prediction_local.py"
    p.level = 1
    p.font.name = "Courier New"
    p.font.size = Pt(14)
    p = tf.add_paragraph()
    p.text = "Container Execution:"
    p = tf.add_paragraph()
    p.text = "docker-compose up -d"
    p.level = 1
    p.font.name = "Courier New"
    p.font.size = Pt(14)
    p = tf.add_paragraph()
    p.text = "./test_sales_prediction_container.sh"
    p.level = 1
    p.font.name = "Courier New"
    p.font.size = Pt(14)
    p = tf.add_paragraph()
    p.text = "Benefits:"
    p = tf.add_paragraph()
    p.text = "• Portability: Works in any environment"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Scalability: Distributed processing"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Reproducibility: Consistent results"
    p.level = 1
    
    for para in tf.paragraphs:
        if para.font.name != "Courier New":
            para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # Slide 17: Output Files
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Output Files"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Generated Artifacts:"
    p = tf.add_paragraph()
    p.text = "1. Trained Model"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Location: linear_regression_model/"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "   • Format: MLlib model (Parquet)"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "2. Predictions"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • CSV format: Human-readable (100 records)"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "   • Parquet format: Efficient storage"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "3. Evaluation Report"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   • Text file with all metrics"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "   • Model interpretation"
    p.level = 2
    
    for para in tf.paragraphs:
        para.font.size = Pt(18)
        para.space_after = Pt(6)
    
    # Slide 18: Challenges & Solutions
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Challenges & Solutions"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Challenges Faced:"
    p = tf.add_paragraph()
    p.text = "1. Data Quality"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   Solution: Comprehensive data cleaning"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "2. Feature Engineering"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   Solution: Categorical encoding"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "3. Model Tuning"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   Solution: Hyperparameter optimization"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "   Result: R² = 0.95"
    p.level = 2
    p = tf.add_paragraph()
    p.text = "4. Deployment"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "   Solution: Docker containerization"
    p.level = 2
    
    for para in tf.paragraphs:
        para.font.size = Pt(18)
        para.space_after = Pt(6)
    
    # Slide 19: Future Improvements
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Future Improvements"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Model Enhancements:"
    p = tf.add_paragraph()
    p.text = "• Advanced Algorithms: Random Forest, Gradient Boosting"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Feature Engineering: Feature selection, Polynomial features"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Hyperparameter Tuning: Grid search, Cross-validation"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Infrastructure:"
    p = tf.add_paragraph()
    p.text = "• Real-time Prediction: Streaming data processing"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Model Monitoring: Performance tracking, Drift detection"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # Slide 20: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Conclusion"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = title_color
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Project Summary:"
    p = tf.add_paragraph()
    p.text = "✅ Successfully implemented Linear Regression model"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Achieved excellent performance with R² = 0.95"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Built scalable system using Apache Spark"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "✅ Production-ready with model persistence"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Key Takeaways:"
    p = tf.add_paragraph()
    p.text = "• Linear Regression is effective for revenue prediction"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Feature engineering significantly improves performance"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "• Distributed computing enables scalability"
    p.level = 1
    
    for para in tf.paragraphs:
        para.font.size = Pt(20)
        para.space_after = Pt(8)
    
    # Slide 21: Questions & Discussion
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(240, 240, 240)
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "Questions & Discussion"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.font.color.rgb = title_color
    title_para.alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(1))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Thank You!"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(36)
    subtitle_para.font.color.rgb = subtitle_color
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    info_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(1.5))
    info_frame = info_box.text_frame
    info_frame.text = "Contact: [Your Email]\nRepository: [GitHub Link]\nDocumentation: See README.md"
    info_para = info_frame.paragraphs[0]
    info_para.font.size = Pt(18)
    info_para.font.color.rgb = text_color
    info_para.alignment = PP_ALIGN.CENTER
    
    return prs


def main():
    """Generate PowerPoint presentation."""
    print("Creating PowerPoint presentation...")
    
    try:
        prs = create_presentation()
        output_file = "Sales_Prediction_Presentation.pptx"
        prs.save(output_file)
        print(f"✅ Presentation created successfully: {output_file}")
        print(f"\n📝 Note: You can add screenshots and images to enhance the presentation:")
        print("   - Slide 7: Dataset sample screenshot")
        print("   - Slide 11: Code execution screenshot")
        print("   - Slide 12: Results visualization")
        print("   - Slide 13: Predictions table screenshot")
        print("   - Slide 15: Architecture diagram")
        print("   - Slide 16: Docker containers screenshot")
        print("   - Slide 17: Output files screenshot")
    except ImportError:
        print("❌ Error: python-pptx not installed")
        print("   Please install it using: pip install python-pptx")
    except Exception as e:
        print(f"❌ Error creating presentation: {e}")


if __name__ == "__main__":
    main()

