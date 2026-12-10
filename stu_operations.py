from database import get_connection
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
create_student(
    "pooja",
    "singh", 
    "pooja.singh@example.com", 
    "1234567890", 
    20, 
    "Delhi", 
    "Female", 
    "Computer Science", 
    85
)
