class Student:
    college = "IMCC"

    @classmethod
    def display_college(cls):
        print("College:", cls.college)

Student.display_college()