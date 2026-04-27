import json
import os

# -------------------- Student Class --------------------
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


# -------------------- Manager Class --------------------
class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self.load_students()

    def load_students(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self, student):
        for s in self.students:
            if s["id"] == student.student_id:
                print("❌ Error: Student ID must be unique!")
                return
        self.students.append(student.to_dict())
        self.save_students()
        print("✅ Student added successfully!")

    def update_student(self, student_id, name, grade):
        for s in self.students:
            if s["id"] == student_id:
                s["name"] = name
                s["grade"] = grade
                self.save_students()
                print("✅ Student updated successfully!")
                return
        print("❌ Student not found!")

    def delete_student(self, student_id):
        for s in self.students:
            if s["id"] == student_id:
                self.students.remove(s)
                self.save_students()
                print("✅ Student deleted successfully!")
                return
        print("❌ Student not found!")

    def list_students(self):
        if not self.students:
            print("📂 No records found.")
            return

        print("\n📋 Student Records")
        print("-" * 40)
        print(f"{'ID':<10}{'Name':<15}{'Grade':<10}")
        print("-" * 40)

        for s in self.students:
            print(f"{s['id']:<10}{s['name']:<15}{s['grade']:<10}")

        print("-" * 40)


# -------------------- CLI Interface --------------------
def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_id = input("Enter ID: ")
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            student = Student(student_id, name, grade)
            manager.add_student(student)

        elif choice == "2":
            student_id = input("Enter ID to update: ")
            name = input("Enter new Name: ")
            grade = input("Enter new Grade: ")
            manager.update_student(student_id, name, grade)

        elif choice == "3":
            student_id = input("Enter ID to delete: ")
            manager.delete_student(student_id)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("👋 Exiting program...")
            break

        else:
            print("❌ Invalid choice! Try again.")


# -------------------- Run Program --------------------
if __name__ == "__main__":
    main()