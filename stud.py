stud = {}

def add_student():

    n = int(input("Enter number of students : "))

    for i in range(n):

        print("\nStudent", i + 1)

        name = input("Enter Student Name : ")

        attendance = int(input("Enter Attendance : "))
        assignment = int(input("Enter Assignment Marks : "))
        test = int(input("Enter Test Marks : "))

        average = (attendance + assignment + test) / 3

        if attendance < 75:
            status = "Needs Support"
            suggestion = "Attend classes regularly"

        else:

            if average >= 80:
                status = "Excellent"
                suggestion = "Keep it up"

            elif average >= 60:
                status = "Good"
                suggestion = "Practice more"

            else:
                status = "Needs Support"
                suggestion = "Study regularly"

        stud[name] = {
            "Attendance": attendance,
            "Assignment": assignment,
            "Test": test,
            "Average": average,
            "Status": status,
            "Suggestion": suggestion
        }

    print("\nStudent Added Successfully")

def display_student():

    if len(stud) == 0:
        print("\nNo Student Data")
        return

    for name in stud:

        print("\n-------------------------")
        print("Student Name :", name)
        print("Attendance :", stud[name]["Attendance"])
        print("Assignment :", stud[name]["Assignment"])
        print("Test :", stud[name]["Test"])
        print("Average :", stud[name]["Average"])
        print("Status :", stud[name]["Status"])
        print("Suggestion :", stud[name]["Suggestion"])

def search_student():

    if len(stud) == 0:
        print("\nNo Student Data")
        return

    name = input("\nEnter Student Name to search : ")

    if name in stud:

        print("\nStudent Found")

        print("Attendance :", stud[name]["Attendance"])
        print("Assignment :", stud[name]["Assignment"])
        print("Test :", stud[name]["Test"])
        print("Average :", stud[name]["Average"])
        print("Status :", stud[name]["Status"])
        print("Suggestion :", stud[name]["Suggestion"])

    else:

        print("Student Not Found")

def rank_student():

    if len(stud) == 0:
        print("\nNo Student Data")
        return

    mark = 0
    top = ""

    for name in stud:

        if stud[name]["Average"] > mark:

            mark = stud[name]["Average"]
            top = name

    print("\n------ Top Rank Student ------")
    print("Name :", top)
    print("Average :", mark)

add_student()

display_student()

search_student()

rank_student()

print("\nThank You")