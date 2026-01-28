#!/usr/bin/env python3
import os
import subprocess
import sys

def run_script(script_name, description):
  """Run a Python script and handle errors"""
  print(f"\n{description}...")
  try:
    result = subprocess.run([sys.executable, script_name], check=True, capture_output=True, text=True)
    print(f"✓ {description} completed successfully")
    if result.stdout:
      print(result.stdout.strip())
  except subprocess.CalledProcessError as e:
    print(f"✗ Error in {script_name}: {e}")
    if e.stdout:
      print(f"Output: {e.stdout}")
    if e.stderr:
      print(f"Error: {e.stderr}")
    sys.exit(1)

def main():
  print("=== Data Generation Pipeline ===")
  
  # Create data directory if it doesn't exist
  os.makedirs('data', exist_ok=True)
  
  # Generation order based on dependencies
  scripts = [
    ('generate_faculties.py', 'Generating faculties'),
    ('generate_departments.py', 'Generating departments'),
    ('generate_courses.py', 'Generating courses'),
    ('generate_students.py', 'Generating students'),
    ('generate_course_offerings.py', 'Generating course offerings'),
    ('generate_enrollments.py', 'Generating enrollments'),
    ('generate_grades.py', 'Generating grades')
  ]
  
  for script, description in scripts:
    if os.path.exists(script):
      run_script(script, description)
    else:
      print(f"⚠ Warning: {script} not found, skipping...")

  print("\n=== Data Generation Complete ===")
  print("All data files have been generated successfully!")
  print("You can now run your analysis scripts.")

if __name__ == "__main__":
  main()