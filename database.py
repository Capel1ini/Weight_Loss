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