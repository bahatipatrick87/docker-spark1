#!/usr/bin/env python3
"""
Create model comparison chart for presentation
"""

import matplotlib.pyplot as plt
import numpy as np
import os

def create_comparison_chart():
    """Create model comparison bar charts."""
    
    # Model comparison data from actual results
    models = ['Linear\nRegression', 'Random\nForest']
    rmse = [51233.80, 31099.17]
    r2 = [0.8621, 0.9507]
    mae = [41011.01, 21021.53]
    
    # Create figure with 3 subplots
    fig, axes = plt.subplots(1, 3, figsize=(16, 6))
    fig.suptitle('Model Performance Comparison', fontsize=18, fontweight='bold', y=1.02)
    
    # Color scheme
    colors = ['#4A90E2', '#50C878']  # Blue and Green
    
    # RMSE comparison
    bars1 = axes[0].bar(models, rmse, color=colors, width=0.6, edgecolor='black', linewidth=1.5)
    axes[0].set_title('Test RMSE', fontweight='bold', fontsize=14)
    axes[0].set_ylabel('RMSE ($)', fontweight='bold', fontsize=12)
    axes[0].grid(axis='y', alpha=0.3, linestyle='--')
    axes[0].set_ylim([0, max(rmse) * 1.2])
    for i, (bar, v) in enumerate(zip(bars1, rmse)):
        height = bar.get_height()
        axes[0].text(bar.get_x() + bar.get_width()/2., height,
                    f'${v:,.0f}',
                    ha='center', va='bottom', fontweight='bold', fontsize=11)
        # Add improvement percentage
        if i == 1:
            improvement = ((rmse[0] - rmse[1]) / rmse[0]) * 100
            axes[0].text(bar.get_x() + bar.get_width()/2., height * 1.1,
                        f'({improvement:.1f}% better)',
                        ha='center', va='bottom', fontsize=10, color='green', fontweight='bold')
    
    # R² comparison
    bars2 = axes[1].bar(models, r2, color=colors, width=0.6, edgecolor='black', linewidth=1.5)
    axes[1].set_title('Test R²', fontweight='bold', fontsize=14)
    axes[1].set_ylabel('R² Score', fontweight='bold', fontsize=12)
    axes[1].set_ylim([0, 1.1])
    axes[1].grid(axis='y', alpha=0.3, linestyle='--')
    for i, (bar, v) in enumerate(zip(bars2, r2)):
        height = bar.get_height()
        axes[1].text(bar.get_x() + bar.get_width()/2., height,
                    f'{v:.4f}',
                    ha='center', va='bottom', fontweight='bold', fontsize=11)
        # Add percentage
        axes[1].text(bar.get_x() + bar.get_width()/2., height * 1.05,
                    f'({v*100:.2f}%)',
                    ha='center', va='bottom', fontsize=10, fontweight='bold')
        # Add improvement percentage
        if i == 1:
            improvement = ((r2[1] - r2[0]) / r2[0]) * 100
            axes[1].text(bar.get_x() + bar.get_width()/2., height * 1.12,
                        f'({improvement:.1f}% better)',
                        ha='center', va='bottom', fontsize=10, color='green', fontweight='bold')
    
    # MAE comparison
    bars3 = axes[2].bar(models, mae, color=colors, width=0.6, edgecolor='black', linewidth=1.5)
    axes[2].set_title('Test MAE', fontweight='bold', fontsize=14)
    axes[2].set_ylabel('MAE ($)', fontweight='bold', fontsize=12)
    axes[2].grid(axis='y', alpha=0.3, linestyle='--')
    axes[2].set_ylim([0, max(mae) * 1.2])
    for i, (bar, v) in enumerate(zip(bars3, mae)):
        height = bar.get_height()
        axes[2].text(bar.get_x() + bar.get_width()/2., height,
                    f'${v:,.0f}',
                    ha='center', va='bottom', fontweight='bold', fontsize=11)
        # Add improvement percentage
        if i == 1:
            improvement = ((mae[0] - mae[1]) / mae[0]) * 100
            axes[2].text(bar.get_x() + bar.get_width()/2., height * 1.1,
                        f'({improvement:.1f}% better)',
                        ha='center', va='bottom', fontsize=10, color='green', fontweight='bold')
    
    plt.tight_layout()
    
    # Save the chart
    output_dir = os.path.join(os.path.dirname(__file__), 'presentation_images')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'model_comparison_chart.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f'✅ Chart saved to: {output_path}')
    
    return output_path

if __name__ == "__main__":
    try:
        import matplotlib
        matplotlib.use('Agg')  # Use non-interactive backend
        output_path = create_comparison_chart()
        print(f'\n🎉 Comparison chart created successfully!')
        print(f'📊 Ready to add to Slide 12 of the presentation')
    except ImportError:
        print("❌ matplotlib not installed. Installing...")
        import subprocess
        subprocess.check_call(['pip', 'install', 'matplotlib'])
        import matplotlib
        matplotlib.use('Agg')
        output_path = create_comparison_chart()
        print(f'\n🎉 Comparison chart created successfully!')
    except Exception as e:
        print(f"❌ Error creating chart: {str(e)}")
        import traceback
        traceback.print_exc()




