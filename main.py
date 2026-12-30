class StudentDatabase:
    student_list: list["Student"] = []

    @classmethod
    def add_student(cls, student:"Student"):
        cls.student_list.append(student)


class Student:
    def __init__(self, student_id, name, department, is_enrolled):
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = is_enrolled
        StudentDatabase.add_student(self)

    @property
    def student_id(self):
        return self.__student_id

    def enroll_student(sellf):
        if (sellf.__is_enrolled == False):
            sellf.__is_enrolled = True
            print(f"{sellf.__name} has been successfully enrolled.")
        else:
            print(f"{sellf.__name} is already enrolled")

    def drop_student(self):
        if self.__is_enrolled:
            self.__is_enrolled = False
            print(f"{self.__name} has been dropped.")
        else:
            print(f"{self.__name} is not currently enrolled.")

    def view_student_info(self):
        print(f"Studnet ID: {self.__student_id} | Student Name: {self.__name} | Department: {self.__department} | Enrolled Status: {self.__is_enrolled}")


# -------------------------

student1 = Student(101, "Bob", "CSE", False)
student2 = Student(102, "Alex", "BBA", True)
student3 = Student(103, "Carol", "BMD", False)
student4 = Student(104,"Max", "CSE", True)

while True:
    print("-----------------Welcome------------------------")
    print("1. View All Students")
    print("2. Enroll Student")
    print("3. Drop Studnet")
    print("4. Exit")
    print("------------------------------------------------")

    choice = int(input("Enter your choice: "))

    if(choice == 1):
        if(len(StudentDatabase.student_list) == 0):
            print("No students found")
        else:
            for student in StudentDatabase.student_list:
                student.view_student_info()

    elif(choice == 2):
        id = int(input("Enter student id to enroll: "))
        found = False
        for student in StudentDatabase.student_list:
            if(student.student_id == id):
                found = True
                student.enroll_student()
                break
        if (found == False):
            print("Invalild student id")

    elif(choice == 3):
        id = int(input("Enter student id to drop: "))
        found = False
        for student in StudentDatabase.student_list:
            if(student.student_id == id):
                found = True
                student.drop_student()
                break
        if not found:
            print("Invalild student id")

    elif(choice == 4):
        print("Thank You...")
        break
    
        
