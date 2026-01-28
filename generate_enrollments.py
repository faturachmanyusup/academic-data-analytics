import csv
import random
from datetime import datetime, timedelta

def load_data():
  # Load course offerings
  offerings = []
  with open('data/course_offerings.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
      offerings.append({
        'id': int(row['id']),
        'course_id': int(row['course_id']),
        'department_id': int(row['department_id']),
        'semester_id': int(row['semester_id']),
        'capacity': int(row['capacity'])
      })

  # Load students
  students = []
  with open('data/students.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
      students.append({
        'id': int(row['id']),
        'department_id': int(row['department_id'])
      })
  
  return offerings, students

def generate_enrollments():
  offerings, students = load_data()
  enrollments = []
  enrollment_id = 1
  status_choices = ['completed', 'active', 'dropped']
  status_weights = [0.4, 0.4, 0.2]
  
  # Each student enrolls in 2-5 courses
  for student in students:
    num_courses = random.randint(2, 5)
    enrolled_offerings = set()
    
    for _ in range(num_courses):
      # Prefer same department (70% chance)
      if random.random() < 0.7:
        dept_offerings = [o for o in offerings if o['department_id'] == student['department_id'] and o['id'] not in enrolled_offerings]
      else:
        dept_offerings = [o for o in offerings if o['id'] not in enrolled_offerings]
      
      if not dept_offerings:
        continue
        
      offering = random.choice(dept_offerings)
      enrolled_offerings.add(offering['id'])
      
      # Generate enrollment date
      base_year = 2020 + (offering['semester_id'] - 1) // 2
      is_fall = offering['semester_id'] % 2 == 1
      
      if is_fall:
        start_date = datetime(base_year, 8, 15)
        end_date = datetime(base_year, 9, 15)
      else:
        start_date = datetime(base_year, 1, 15)
        end_date = datetime(base_year, 2, 15)
      
      enrolled_at = start_date + timedelta(days=random.randint(0, 30))
      status = random.choices(status_choices, weights=status_weights)[0]
      
      enrollments.append([
        enrollment_id,
        student['id'],
        offering['id'],
        enrolled_at.strftime('%Y-%m-%d'),
        status
      ])
      enrollment_id += 1
  
  return enrollments

def save_enrollments(enrollments):
  with open('data/enrollments.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['id', 'student_id', 'course_offering_id', 'enrolled_at', 'status'])
    writer.writerows(enrollments)

if __name__ == "__main__":
  print("Generating enrollments...")
  enrollments = generate_enrollments()
  save_enrollments(enrollments)
  print(f"Generated {len(enrollments)} enrollments in data/enrollments.csv")