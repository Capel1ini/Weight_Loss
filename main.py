from datetime import datetime
import math
from database import *

def get_valid_input(prompt, type_func, allow_blank=False):
    while True:
        try:
            raw = input(prompt).strip()
            if allow_blank and not raw:
                return None
            if type_func == str:
                value = raw
                if not value:
                    raise ValueError("Input cannot be empty.")
                return value
            elif type_func == int:
                value = int(raw)
                if value < 0:
                    raise ValueError("Input must be a non-negative integer.")
                return value
            elif type_func == float:
                value = float(raw)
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
        print(f"Meal ID: {meal['meal_id']}")
        print(f"Meal: {meal['meal_name']}")
        print(f"Calories: {meal['calories']} kcal")
        print(f"Protein: {meal['protein']} g")
        print(f"Carbs: {meal['carbs']} g")
        print(f"Fat: {meal['fat']} g")
        print(f"--------------------------")
    if not meals:
        print("No meals found for the specified criteria.")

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

def display_menu():
        print("Welcome to the Meal Tracker!")  
        print("\n\n1. Log a meal")
        print("2. View today's meals")
        print("3. view meal history")
        print("4. Edit a meal")
        print("5. Delete a meal")
        print("6. View daily nutrition summary")
        print("7. Exit")
        print("\n\nPlease select an option (1-7): ")

def log_meal():
    meal = get_valid_input("Meal: ", str)
    calories = get_valid_input("Calories: ", int)
    protein = get_valid_input("Protein (g): ", float)
    carbs = get_valid_input("Carbs (g): ", float)
    fat = get_valid_input("Fat (g): ", float)
    dict_meal = create_meal(meal, calories, protein, carbs, fat)
    insert_meal(dict_meal)  # Insert meal into the database



def edit_meal():
    meal_id = get_valid_input("Enter the meal ID to edit: ", int)
    matches = get_meals(meal_id)
    if not matches:
        print(f"No meal found with ID {meal_id}.")
        return

    display_meals(matches)
    print("Enter new values or press Enter to keep the current value.")
    fields = [
        ("meal_name", "Meal", str),
        ("calories", "Calories", int),
        ("protein", "Protein (g)", float),
        ("carbs", "Carbs (g)", float),
        ("fat", "Fat (g)", float),
    ]
    changes = {}
    for key, label, type_func in fields:
        value = get_valid_input(f"{label}: ", type_func, allow_blank=True)
        if value is not None:
            changes[key] = value

    if not changes:
        print("No changes entered.")
    elif update_meal(meal_id, changes):
        print(f"Meal with ID {meal_id} updated successfully.")
    else:
        print("No changes were saved.")


def main():

    while True:
        display_menu()
        choice = get_valid_input("", int)

        if choice == 1:
            log_meal()
        elif choice == 2:
            meals = get_meals_by_date(datetime.now().date())  # Retrieve today's meals from the database
            display_meals(meals)

        elif choice == 3:
            try:
                date = get_valid_input("Enter the date (YYYY-MM-DD) or press Enter to view today's meals: ", str, allow_blank=True)
                if not date:
                    meals = get_meals(meal_id=None)  # Retrieve all meals if no date is provided
                else:
                    datetime.strptime(date, "%Y-%m-%d")  # Validate date format
                    meals = get_meals_by_date(date)
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")
                continue

            display_meals(meals)

        elif choice == 4:


            edit_meal()
        elif choice == 5:
            meal_id = get_valid_input("Enter the meal ID to delete: ", int)
            print(f"Are you sure you want to delete meal with ID {meal_id}? (yes/no)")
            confirmation = input().strip().lower()
            if confirmation != 'yes':
                print("Deletion cancelled.")
                continue
            rows_deleted = delete_meal(meal_id)
            if rows_deleted > 0:
                print(f"Meal with ID {meal_id} deleted successfully.")
            else:
                print(f"No meal found with ID {meal_id}.")
        elif choice == 6:
            meals = mealsoftheday()  # Retrieve today's meals from the database
            display_total_nutrition(*calculate_total_nutrition(meals))
        elif choice == 7:
            print("Exiting the Meal Tracker. Goodbye!")
            exit()
        else:
            print("Invalid option. Please select a number between 1 and 7.")

if __name__ == "__main__":
    main()
