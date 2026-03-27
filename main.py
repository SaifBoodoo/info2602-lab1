from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
def hello_world():
    return 'Hello, World!'

@app.get('/students')
async def get_students(pref=None):
    if pref:
        filtered_students = []
        for student in data:
            if student['pref'] == pref: # select only the students with a given meal preference
              filtered_students.append(student) # add match student to the result
        return filtered_students
    return data

@app.get('/students/{id}')
async def get_student(id):
  for student in data: 
    if student['id'] == id: # Only return the student if the ID matches
      return student
  return {"error": "Student not found"}

@app.get('/stats')
async def get_stats():
  stats = {}
  for student in data:
    pref = student['pref']
    if pref in stats:
      stats[pref] += 1 # Increment the count for the meal preference
    else:
      stats[pref] = 1 # Initialize the count for the meal preference
  return stats

@app.get('/add/{a}/{b}')
async def add(a, b):
    return int(a) + int(b)

@app.get('/subtract/{a}/{b}')
async def subtract(a, b):
    return int(a) - int(b)

@app.get('/multiply/{a}/{b}')
async def multiply(a, b):
    return int(a) * int(b)

@app.get('/divide/{a}/{b}')
async def divide(a, b): 
    if int(b) == 0: # Check for division by zero
        return {"error": "Cannot divide by zero"}
    return int(a) / int(b)