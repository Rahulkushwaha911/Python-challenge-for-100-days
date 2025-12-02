# Define a class to represent students in the Computer Engineering department
class Computer_Engineering:
    # Static list of student names
    students = [
        "Aarav Sharma", "Anaya Verma", "Vivaan Mehta", "Diya Kapoor", "Aditya Nair",
        "Isha Reddy", "Krishna Patel", "Saanvi Joshi", "Arjun Gupta", "Meera Das",
        "Rohan Malhotra", "Avni Rao", "Yash Thakur", "Nisha Jain", "Karan Sinha",
        "Pooja Bhatia", "Nikhil Dey", "Sneha Pillai", "Rahul Khanna", "Tanya Choudhary",
        "Amit Sengupta", "Ritika Yadav", "Siddharth Mishra", "Priya Iyer", "Dev Bhatt",
        "Anjali Saxena", "Harsh Vora", "Neha Menon", "Varun Desai", "Khushi Agarwal",
        "Manav Jha", "Simran Kaur", "Gaurav Tiwari", "Lakshmi Krishnan", "Omkar Rane",
        "Rekha Mohan", "Ayush Bansal", "Sofia Khan", "Jayant Solanki", "Preeti Arora",
        "Vikram Rathi", "Shruti Dubey", "Rajeev Borkar", "Ira Kulkarni", "Ritesh Goel"
    ]

    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    def show_student_details(self):
        print(f"Name: {self.name}, Roll No: {self.roll_no}")


# Create a list to store student objects
student_objects = []

# Automatically assign roll numbers starting from 1
for index, name in enumerate(Computer_Engineering.students, start=1):
    student = Computer_Engineering(name, index)
    student_objects.append(student)

# Show details of all students
for student in student_objects:
    student.show_student_details()
