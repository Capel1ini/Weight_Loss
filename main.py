import math
from database import insert_meal

def get_valid_input(prompt, type_func):
    while True:
        try:
            if type_func == str:
                value = input(prompt).strip()
                if not value:
                    raise ValueError("Input cannot be empty.")
                return value
            elif type_func == int:
                value = int(input(prompt))
                if value < 0 or math.isnan(value) or math.isinf(value):
                    raise ValueError("Input must be a non-negative integer.")
                return value
            elif type_func == float:
                value = float(input(prompt))
                if value < 0 or math.isnan(value) or math.isinf(value):
                    raise ValueError("Input must be a non-negative number.")
                return value
        except ValueError:
            print(f"Error: Please enter a valid {type_func.__name__}.")

def create_meal(meal, calories, protein, carbs, fat):
    return {
        "meal_name": meal,
        "calories": calories,
        "protein": protein,
        "carbs": carbs,
        "fat": fat
    }

def display_meals(meals):
    print(f"--------------------------")
    for meal in meals:
        print(f"Meal: {meal['meal_name']}")
        print(f"Calories: {meal['calories']} kcal")
        print(f"Protein: {meal['protein']} g")
        print(f"Carbs: {meal['carbs']} g")
        print(f"Fat: {meal['fat']} g")
        print(f"--------------------------")

def calculate_total_nutrition(meals):
    total_calories = sum(meal['calories'] for meal in meals)
    total_protein = sum(meal['protein'] for meal in meals)
    total_carbs = sum(meal['carbs'] for meal in meals)
    total_fat = sum(meal['fat'] for meal in meals)
    return total_calories, total_protein, total_carbs, total_fat

def display_total_nutrition(total_calories, total_protein, total_carbs, total_fat):
    print(f"---------Total Nutrition---------")
    print(f"Calories: {total_calories} kcal")
    print(f"Protein: {total_protein} g")
    print(f"Carbs: {total_carbs} g")
    print(f"Fat: {total_fat} g")
    print(f"---------------------------------")

def main():
    print("Welcome to the Meal Tracker!")
    meals = []

    while True:    
        try:
            meal = get_valid_input("Meal: ", str)
            calories = get_valid_input("Calories: ", int)
            protein = get_valid_input("Protein (g): ", float)
            carbs = get_valid_input("Carbs (g): ", float)
            fat = get_valid_input("Fat (g): ", float)
            dict_meal = create_meal(meal, calories, protein, carbs, fat)
            meals.append(dict_meal)
            insert_meal(dict_meal)  # Insert meal into the database
            Exit = input("Do you want to exit? (yes/no): ").strip().lower()
            if Exit == "yes":
                break

        except ValueError:
            print("Error: Please enter valid numerical values.")

    display_meals(meals)

    display_total_nutrition(*calculate_total_nutrition(meals))

if __name__ == "__main__":
    main()