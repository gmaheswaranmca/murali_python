import matplotlib.pyplot as plt

def visualize_tdee_data(tdee_calories):
    # Setup the figure and split it into two subplots (1 row, 2 columns)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle(f'TDEE & Nutrition Visualizer (Base: {tdee_calories} kcal)', fontsize=16)

    # --- 1. Bar Chart: Calorie Targets by Goal ---
    goals = ['Weight Loss\n(1 lb/wk)', 'Mild Loss\n(0.5 lb/wk)', 'Maintenance', 'Mild Gain\n(0.5 lb/wk)']
    calories = [tdee_calories - 500, tdee_calories - 250, tdee_calories, tdee_calories + 250]
    bar_colors = ['#ff9999', '#ffcc99', '#99ff99', '#66b3ff']

    ax1.bar(goals, calories, color=bar_colors)
    ax1.set_ylabel('Daily Calories')
    ax1.set_title('Caloric Targets')
    ax1.axhline(y=tdee_calories, color='gray', linestyle='--', alpha=0.7, label='Maintenance Line')
    ax1.legend()
    
    # Add numerical labels on top of the bars
    for i, v in enumerate(calories):
        ax1.text(i, v + 50, str(v), ha='center', fontweight='bold')

    # --- 2. Pie Chart: Standard Macronutrient Split ---
    # Assuming a standard split: 30% Protein, 40% Carbs, 30% Fat
    protein_g = int((tdee_calories * 0.30) / 4) # 4 calories per gram
    carbs_g = int((tdee_calories * 0.40) / 4)   # 4 calories per gram
    fat_g = int((tdee_calories * 0.30) / 9)     # 9 calories per gram
    
    macro_labels = [f'Protein ({protein_g}g)', f'Carbs ({carbs_g}g)', f'Fats ({fat_g}g)']
    macro_sizes = [30, 40, 30]
    pie_colors = ['#ff9999', '#66b3ff', '#99ff99']
    
    # Detach the slices slightly for a modern look
    explode = (0.05, 0.05, 0.05) 

    ax2.pie(macro_sizes, explode=explode, labels=macro_labels, colors=pie_colors, 
            autopct='%1.1f%%', startangle=90)
    ax2.axis('equal') # Ensures the pie chart is drawn as a perfect circle
    ax2.set_title('Macronutrient Split')

    # Render the window to the screen
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Test the visualizer with a 2,500 calorie maintenance
    visualize_tdee_data(2500)
    # Replaces fig.show()
    fig.write_html("tdee_visualization.html")
    