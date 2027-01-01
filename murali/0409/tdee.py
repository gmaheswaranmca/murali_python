def calculate_bmr(weight_kg, height_cm, age_years, gender):
    """Calculates BMR using the Mifflin-St Jeor equation."""
    # Base formula used for both genders
    bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age_years)
    
    if gender.lower() == 'm':
        return bmr + 5
    elif gender.lower() == 'f':
        return bmr - 161
    else:
        raise ValueError("Invalid gender. Please use 'M' or 'F'.")

def get_activity_multiplier(activity_level):
    """Returns the multiplier based on lifestyle."""
    multipliers = {
        '1': 1.2,    # Sedentary (office job, little/no exercise)
        '2': 1.375,  # Lightly active (light exercise 1-3 days/week)
        '3': 1.55,   # Moderately active (moderate exercise 3-5 days/week)
        '4': 1.725,  # Very active (hard exercise 6-7 days/week)
        '5': 1.9     # Super active (physical job, training twice a day)
    }
    return multipliers.get(activity_level, 1.2) # Default to sedentary if invalid

def main():
    print("--- TDEE Calculator ---")
    
    try:
        gender = input("Gender (M/F): ").strip().lower()
        age = int(input("Age (years): "))
        weight = float(input("Weight (kg): "))
        height = float(input("Height (cm): "))
        
        print("\nActivity Levels:")
        print("1. Sedentary (desk job, no exercise)")
        print("2. Lightly active (exercise 1-3 days/week)")
        print("3. Moderately active (exercise 3-5 days/week)")
        print("4. Very active (hard exercise 6-7 days/week)")
        print("5. Super active (physical job or training 2x/day)")
        activity_choice = input("Select your activity level (1-5): ").strip()

        # Calculate metrics
        bmr = calculate_bmr(weight, height, age, gender)
        multiplier = get_activity_multiplier(activity_choice)
        tdee = bmr * multiplier
        
        print("\n--- Your Results ---")
        print(f"BMR (Basal Metabolic Rate): {bmr:,.0f} calories/day")
        print(f"TDEE (Maintenance Calories): {tdee:,.0f} calories/day")
        
        print("\n--- Goals ---")
        print(f"Mild Weight Loss (0.5 lb/week): {tdee - 250:,.0f} calories/day")
        print(f"Weight Loss (1 lb/week): {tdee - 500:,.0f} calories/day")
        print(f"Mild Weight Gain (0.5 lb/week): {tdee + 250:,.0f} calories/day")
        
    except ValueError as e:
        print(f"\nError: Invalid input. Please enter numbers where expected. ({e})")

if __name__ == "__main__":
    main()