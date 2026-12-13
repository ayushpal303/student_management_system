from tabulate import tabulate
from database import get_connection

# create student records function
def create_student(
        first_name,
        last_name, 
        email, 
        phone, 
        age, 
        city, 
        gender, 
        course, 
        marks,
        ):

    connection = get_connection()
    if not connection:
        print("Failed to establish connection.")
        return
    cursor = connection.cursor()
    query = """
    INSERT INTO students (
    first_name,
    last_name, 
    email, 
    phone, 
    age, 
    city, 
    gender, 
    course, 
    marks
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s )
    """
    values = (first_name, last_name, email, phone, age, city, gender, course, marks)
    try:
        cursor.execute(query, values)
        connection.commit()
        print("Student record created successfully.") 
        print(f"Student ID: {cursor.lastrowid}")
    except Exception as err:
        print(err)
        connection.rollback()
    finally:
        cursor.close()
        connection.close()
# create_student(
#     "pooja",
#     "singh", 
#     "pooja.singh@example.com", 
#     "1234567890", 
#     20, 
#     "Delhi", 
#     "Female", 
#     "Computer Science", 
#     85
# )

# read student records function

def get_all_student_records():
        connection = get_connection()
        if not connection:
            print("Failed to establish connection.")
            return
        cursor = connection.cursor()
        query = "SELECT * FROM students"
        try:
            cursor.execute(query)
            records = cursor.fetchall()
            # print(type[records])
            print(tabulate(records[1:5]))
            # for i in records [ :5]:
            #     print(i)
            print(f"Total records: {len(records)}")
        except Exception as err:
             connection.rollback()
             print(err)
        finally:
            cursor.close()
            connection.close()
# get_all_student_records()

# update student records function

def update_student_records(id, marks):
        connection = get_connection()
        if not connection:
            print("Failed to establish connection.")
            return
        cursor = connection.cursor()
        query = """UPDATE students set

        marks = %s WHERE id = %s"""
        try:
             cursor.execute(query, (marks, id))
             connection.commit()
             if cursor.rowcount > 0:
                  print(f"Student record with ID {id} updated successfully.")
        except Exception as err:
            print(err)
            connection.rollback()
        finally:
            cursor.close()
            connection.close()

update_student_records(2, 90)