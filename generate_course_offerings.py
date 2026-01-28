import csv
import random

def load_courses():
	courses = {}
	with open('data/courses.csv', 'r') as file:
		reader = csv.DictReader(file)
		for row in reader:
			dept_id = int(row['department_id'])
			if dept_id not in courses:
				courses[dept_id] = []
			courses[dept_id].append(int(row['id']))
	return courses

def generate_course_offerings():
	courses_by_dept = load_courses()
	offerings = []
	offering_id = 1
	
	# 8 semesters (4 years * 2 semesters)
	semesters = list(range(1, 9))
	
	for dept_id, course_ids in courses_by_dept.items():
		for course_id in course_ids:
			# Each course offered in 1-3 random semesters
			num_offerings = random.randint(1, 3)
			selected_semesters = random.sample(semesters, num_offerings)
			
			for semester_id in selected_semesters:
				# Capacity varies by department type
				if dept_id in [13, 14]:  # Medical departments - smaller classes
					capacity = random.choice([20, 25, 30])
				elif dept_id in [1, 2, 17, 18]:  # Tech/Math departments - medium classes
					capacity = random.choice([30, 35, 40])
				else:  # Other departments - varied capacity
					capacity = random.choice([25, 30, 35, 40, 45])
				
				offerings.append([offering_id, course_id, dept_id, semester_id, capacity])
				offering_id += 1
	
	return offerings

def save_course_offerings(offerings):
	with open('data/course_offerings.csv', 'w', newline='') as file:
		writer = csv.writer(file)
		writer.writerow(['id', 'course_id', 'department_id', 'semester_id', 'capacity'])
		writer.writerows(offerings)

if __name__ == "__main__":
	print("Generating course offerings...")
	offerings = generate_course_offerings()
	save_course_offerings(offerings)
	print(f"Generated {len(offerings)} course offerings in data/course_offerings.csv")