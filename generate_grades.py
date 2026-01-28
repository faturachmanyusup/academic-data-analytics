import csv
import random
from datetime import datetime, timedelta

def load_enrollments():
  enrollments = []
  with open('data/enrollments.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
      enrollments.append({
        'id': int(row['id']),
        'student_id': int(row['student_id']),
        'status': row['status']
      })
  return enrollments

def generate_grades():
  enrollments = load_enrollments()
  grades = []
  grade_id = 1
  
  for enrollment in enrollments:
    if enrollment['status'] != 'completed':
      continue
    
    # Generate 3-6 assessments per enrollment
    num_assessments = random.randint(3, 6)
    base_performance = random.uniform(60, 95)
    
    for i in range(num_assessments):
      # Score varies around base performance
      score_variance = random.uniform(-20, 20)
      score = max(0, min(100, base_performance + score_variance))
      
      # Generate random graded_at date
      base_date = datetime(2024, 1, 15)
      days_offset = random.randint(0, 300)
      graded_at = (base_date + timedelta(days=days_offset)).strftime('%Y-%m-%d')
      
      grades.append([
        grade_id,
        enrollment['id'],
        round(score, 1),
        graded_at
      ])
      grade_id += 1
  
  return grades

def save_grades(grades):
  with open('data/grades.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['id', 'enrollment_id', 'score', 'graded_at'])
    writer.writerows(grades)

if __name__ == "__main__":
  print("Generating grades...")
  grades = generate_grades()
  save_grades(grades)
  print(f"Generated {len(grades)} grades in data/grades.csv")