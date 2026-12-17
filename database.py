import mysql.connector
import os

def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="WeightLoss",
        password="weightloss9218",
        database="weight_loss"
    )

def insert_meal(meal):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("show columns from meals")
    columns = {row[0] for row in cursor.fetchall()}

    safe_dict = {key: val for key, val in meal.items() if key in columns}

    # generate a parameterised query for the keys in our dict
    query = "INSERT INTO meals ({columns}) VALUES ({value_placeholders})".format(
        columns=", ".join(safe_dict.keys()),
        value_placeholders=", ".join(["%s"] * len(safe_dict)),
    )

    cursor.execute(query, list(safe_dict.values()))

    connection.commit()
    cursor.close()
    connection.close()

def get_meals(meal_id=None):
    with get_connection() as connection, connection.cursor(dictionary=True) as cursor:
        if meal_id is not None:
            cursor.execute("SELECT * FROM meals WHERE meal_id = %s", (meal_id,))
        else:
            cursor.execute("SELECT * FROM meals")
        return cursor.fetchall()

def get_meals_by_date(date):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM meals WHERE date(logged_at) = %s ORDER BY logged_at", (date,))
    meals = cursor.fetchall()
    cursor.close()
    connection.close()
    return meals

def update_meal(meal_id, mealtoupdate):

    allowed_columns = {"meal_name", "calories", "protein", "carbs", "fat"}

    if not mealtoupdate.keys() <= allowed_columns:
        raise ValueError("Invalid column names in mealtoupdate dictionary.")
    
    if not mealtoupdate:
        raise ValueError("mealtoupdate dictionary is empty.")
    
    set_clause = ", ".join(f"{key} = %s" for key in mealtoupdate.keys())
    values = list(mealtoupdate.values())

    query = f"UPDATE meals SET {set_clause} WHERE meal_id = %s"
    values.append(meal_id)

    with get_connection() as connection, connection.cursor() as cursor:
        cursor.execute(query, values)
        rows_updated = cursor.rowcount
        connection.commit()
        return rows_updated

 

def delete_meal(meal_id):

    if not isinstance(meal_id, int) or meal_id < 0:
        raise ValueError("meal_id must be a non-negative integer.")
    
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM meals WHERE meal_id = %s", (meal_id,))
    connection.commit()
    rows_deleted = cursor.rowcount  # Get the number of rows deleted

    cursor.close()
    connection.close()
    return rows_deleted  # Return the number of rows deleted

def mealsoftheday():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM meals WHERE date(logged_at) = CURDATE() ORDER BY logged_at")
    meals = cursor.fetchall()
    cursor.close()
    connection.close()
    return meals
