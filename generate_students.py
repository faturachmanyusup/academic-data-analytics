import csv
import random
from datetime import datetime
from faker import Faker

fake = Faker()

# Department IDs from departments.csv
department_ids = list(range(1, 21))

def generate_student_data(num_students=1000):
  students = []
  
  for i in range(1, num_students + 1):
    # Generate random data
    student_number = f'STU{2020 + random.randint(0, 4)}{str(i).zfill(6)}'
    name = fake.name()
    email = f'{name.lower().replace(' ', '.')}@university.edu'
    gender = random.randint(0, 1)
    department_id = random.choices(department_ids)[0]

    # Random creation date in the last 4 years
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2024, 12, 31)
    created_at = fake.date_time_between(start_date=start_date, end_date=end_date)
    
    students.append([i, student_number, name, email, gender, department_id, created_at])
  
  return students

def save_to_csv(students, filename='data/students.csv'):
  with open(filename, 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['id', 'student_number', 'name', 'email', 'gender', 'department_id', 'created_at'])
    writer.writerows(students)

if __name__ == '__main__':
  num_students = 1000
  
  print(f'Generating {num_students} students...')
  students = generate_student_data(num_students)
  
  save_to_csv(students)
  print(f'Successfully generated {num_students} students in data/students.csv')