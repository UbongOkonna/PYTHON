import json

# simulated relational database
class StudentDatabase:
    def __init__(self):
        self.Students = []
        self.next_id = 1

    def insert(self, name, email, age):
        Student = {
            "id": self.next_id,
            "name": name,
            "email": email,
            "age": age
        }

        self.Students. append(Student)
        self.next_id += 1

        return Student

    def get_all(self):
        return self.Students

# API layer
class StudentAPI:
    def __init__(self, database):
        self.database = database

    # POST request: Register a student
    def post(self, json_data):

        # convert json string to python dictionary
        data = json.loads(json_data)

        # insert student into database
        student = self.database.insert(
            data["name"],
            data["email"],
            data["age"]
        )

        # convert python dictionary to json string
        return json.dumps({
            "status": 201,
            "message": "student registered successfully",
            "data": student
        })

        # GET requset: Retrieve all students
    def get(self):

        students = self.database.get_all()

        return json.dumps({
            "status": 200,
            "data": students
            })

# create database and API objects
database = StudentDatabase()
api = StudentAPI(database)

# simulate a client sending json data
students_data = json.dumps({
    "name": "john",
    "email": "john@gmail.com",
    "age": 20
})

# Register student (POST)
response = api.post(students_data)

print("POST RESPONSE:")
print(json.dumps(json.loads(response), indent=4))

# Retrieve student (GET)
response  = api.get()

print("\nGET RESPONSE:")
print(json.dumps(json.loads(response),indent=4))

    
