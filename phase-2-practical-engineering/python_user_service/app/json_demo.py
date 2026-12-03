
import json

student = {
    "name": "Richard",
    "age": 26,
    "course": "Python for AI Engineering",
    "completed": True
}

# 1. Serialization
student_json = json.dumps(student)

# 2. Deserialization
student_dic = json.loads(student_json)

# 3. Write dictionary into JSON file
with open("data/student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

# 4. Read JSON file
try:
    with open("data/student.json", "r", encoding="utf-8") as file:
        student_data = json.load(file)

    print(student_data["name"])

except FileNotFoundError:
    print("Student file does not exist.")

except json.JSONDecodeError:
    print("Student file contains invalid JSON.")

print(type(student_json), student_json)
print(type(student_dic), student_dic)
