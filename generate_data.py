from database import get_connection
from faker import Faker
from datetime import date , timedelta
import random
fake = Faker('en_IN')

courses = ["Python", "Java", "C++", "JavaScript", "Data Science", "Machine Learning", "Web Development", "Mobile App Development"]

cities = ["Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune", "Ahmedabad"]

genders = ["Male", "Female", "Other"]

def fake_generate_student_records(total_records = 100000):
    conn = get_connection()
    if not conn:
        print("Failed to establish connection.")
        return
    cursor = conn.cursor()
    batch_size = 5000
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
    marks,
    enrollment_date
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    inserted = 0
    try:
        for start in range(1, total_records, batch_size):
            current_batch_size = min(batch_size, total_records - start)
            data = []
            for i in range(current_batch_size):
                first_name = fake.first_name()
                last_name = fake.last_name()
                email = f"student_{start+i+1}@example.com"
                phone = fake.numerify(text="##########")
                age = random.randint(18, 60)
                city = random.choice(cities)
                gender = random.choice(genders)
                course = random.choice(courses)
                marks = random.randint(30, 100)
                enrollment_date = date.today() - timedelta(days=random.randint(0, 1500))
                data.append((
                    first_name, 
                    last_name, 
                    email, 
                    phone, 
                    age, 
                    city, 
                    gender, 
                    course, 
                    marks, 
                    enrollment_date))
            cursor.executemany(query, data)
            conn.commit()
            inserted += current_batch_size
            print(f"Inserted :  {inserted}/{total_records}..")
    except Exception as err:
        conn.rollback()
        conn.close()
        print(f"Error: {err}")
if __name__ == "__main__":
    fake_generate_student_records()