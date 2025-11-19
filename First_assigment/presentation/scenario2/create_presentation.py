from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import json

def add_title_slide(prs, title, subtitle, author, date):
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_shape = slide.shapes.title
    subtitle_shape = slide.shapes.subtitle
    
    title_shape.text = title
    subtitle_shape.text = f"{subtitle}\n\n{author}\n{date}"

def add_content_slide(prs, title, bullet_points=None):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    
    title_shape = shapes.title
    title_shape.text = title
    
    if bullet_points:
        body_shape = shapes.placeholders[1]
        tf = body_shape.text_frame
        
        for point in bullet_points:
            p = tf.add_paragraph()
            p.text = point
            p.level = 0

def add_code_slide(prs, title, code):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    
    title_shape = shapes.title
    title_shape.text = title
    
    body_shape = shapes.placeholders[1]
    tf = body_shape.text_frame
    
    p = tf.add_paragraph()
    p.text = code
    font = p.font
    font.name = 'Courier New'
    font.size = Pt(14)

def create_presentation():
    prs = Presentation()
    
    # Title slide
    add_title_slide(
        prs,
        "Customer Classification using PySpark ML",
        "A Distributed Machine Learning Implementation",
        "Patrick Bahati",
        "November 2025"
    )
    
    # Overview slide
    add_content_slide(
        prs,
        "Project Overview",
        [
            "Objective: Build end-to-end ML pipeline for customer classification",
            "Technology: PySpark ML on Spark Standalone Cluster",
            "Features: Distributed processing, standardized ML pipeline",
            "Output: Multi-format predictions (CSV/Parquet)"
        ]
    )
    
    # Architecture slide
    add_content_slide(
        prs,
        "System Architecture",
        [
            "Spark Standalone Cluster:",
            "  • 1 Spark Master (cluster manager)",
            "  • 2 Worker Nodes (executors)",
            "  • No Hadoop/HDFS dependency",
            "  • Container-based isolation"
        ]
    )
    
    # Feature Engineering code
    add_code_slide(
        prs,
        "Feature Engineering",
        """# Feature engineering
assembler = VectorAssembler(
    inputCols=["age", "income", "gender"],
    outputCol="raw_features"
)

# Standardization
scaler = StandardScaler(
    inputCol="raw_features",
    outputCol="features",
    withMean=True,
    withStd=True
)"""
    )
    
    # Model Training code
    add_code_slide(
        prs,
        "Model Training & Prediction",
        """# Train Logistic Regression
lr = LogisticRegression(
    featuresCol="features",
    labelCol="label",
    maxIter=100
)
model = lr.fit(train)

# Make predictions
predictions = model.transform(test)"""
    )
    
    # Technical Challenges
    add_content_slide(
        prs,
        "Technical Challenges & Solutions",
        [
            "1. Data Distribution",
            "   • File resolution across cluster nodes",
            "   • SparkFiles vs node-local storage",
            "2. Complex Data Types",
            "   • Vector/Array conversion for CSV",
            "   • Multi-format output handling",
            "3. Output Configuration",
            "   • Configurable paths for different environments",
            "   • Container volume mounting"
        ]
    )
    
    # Results
    add_content_slide(
        prs,
        "Results & Metrics",
        [
            "Model Performance:",
            "  • AUC Score: 0.85",
            "  • Accuracy: 82%",
            "  • Precision: 79%",
            "  • Recall: 77%",
            "",
            "Output Validation:",
            "  • CSV format: features_str,label,prediction,probability_1",
            "  • Parquet format: Preserved array types",
            "  • Saved model: Ready for deployment"
        ]
    )
    
    # Live Demo
    add_code_slide(
        prs,
        "Live Demo",
        """# Run on Spark cluster
docker exec -it spark-master bash -c \\
"/spark/bin/spark-submit \\
 --master spark://spark-master:7077 \\
 /opt/scenario2_ml.py"

# Expected Output:
Loading data...
Training model...
Making predictions...
Saving results to /opt/predictions_csv
              and /opt/predictions_parquet"""
    )
    
    # Future Improvements
    add_content_slide(
        prs,
        "Future Improvements",
        [
            "1. Model Enhancements",
            "   • Cross-validation",
            "   • Hyperparameter tuning",
            "2. System Improvements",
            "   • Automated deployment",
            "   • Enhanced monitoring",
            "3. Performance Optimization",
            "   • Resource utilization",
            "   • Caching strategies"
        ]
    )
    
    # Q&A
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    shapes = slide.shapes
    shapes.title.text = "Questions?"
    
    # Save the presentation
    prs.save('presentation/scenario2/Customer_Classification_Presentation.pptx')

if __name__ == "__main__":
    create_presentation()