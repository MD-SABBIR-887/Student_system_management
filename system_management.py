# Student Management System using Python OOP
class Students_management_system:
    university_name = 'Ostad University'

    def __init__(self, name, student_id, department, cgpa):
        self.name = name
        self.student_id = student_id
        self.department = department
        self.__cgpa = cgpa  # Encapsulation: private variable

    def show_details(self):
        print(f'student name: {self.name}\nstudent ID: {self.student_id}\nDepartment: {self.department}\nCGPA: {self.__cgpa}\nUniversity name: {self.university_name}')

    def update_cgpa(self, new_cgpa):
        self.__cgpa = new_cgpa

     # Getter and Setter using @property
    @property
    def cgpa(self):
        return self.__cgpa

    @cgpa.setter
    def set_student_cgpa(self, newcgpa):
        if 0.0 <= newcgpa >= 4.0:
            self.__cgpa = newcgpa
            print(f'New cgpa : {self.__cgpa}')
        else:
            print("Invalid access, CGPA must be between 0.0 and 4.0")

    @classmethod
    def change_university_name(cls, new_name):
        cls.university_name = new_name

    @staticmethod
    def is_passed(cgpa):
        return cgpa >= 2.0
    def is_not__passed(cgpa):
        return cgpa <= 2.0

            
            

 # Inheritance


class GraduateStudents(Students_management_system):
    def __init__(self, name, student_id, department, cgpa, research_topic):
        super().__init__(name, student_id, department, cgpa)
        self.research_topic = research_topic
     # Overriding show_details

    def show_details(self):
        super().show_details()
        print(f"Research Topic: {self.research_topic}")


if __name__ == "__main__":
    # Create Student
    s1 = Students_management_system("robin", "A101", "BBA", 1.5)
    s1.show_details()

    print("\nUpdating CGPA...")
    s1.update_cgpa(3.8)
    s1.show_details()

    print("\nChanging University...")
    Students_management_system.change_university_name("python University")
    s1.show_details()

    print("\nGraduate Student Details:")
    g1 = GraduateStudents("jon", "A201", "CSE", 2.5, "software developer")
    g1.show_details()


    print("\nPass Status:")
    print("Alice Passed:", Students_management_system.is_not__passed(s1.cgpa))
    print("Bob Passed:", Students_management_system.is_passed(g1.cgpa))
