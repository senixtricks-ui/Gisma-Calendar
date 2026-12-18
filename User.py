class User:
    def __init__(self, name, student_id, university, course):
        self.name = name
        self.student_id = student_id
        self.university = university
        self.course = course

    def display_profile(self):
        print("User Profile:")
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("University:", self.university)
        print("Course:", self.course)

    def update_profile(self, name):
        self.name = name
    def update_course(self, new_course):
     self.course = new_course

    def get_student_details(self):
        return {
            "name": self.name,
            "student_id": self.student_id,
            "university": self.university,
            "course": self.course
        }

