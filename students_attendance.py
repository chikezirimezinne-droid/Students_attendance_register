# project 4
# store students in a list
# teacher should be able to add student, remove student, search student, display attendance, count total students
# concepts to be checked in this task include lists, loops, list methods


names_of_students = ["Ademola Ismaila", "Makinde Grace", "Usman Salami", "Damilola Jewel", "Eze Munachi", "Eberechi Eze", "Winner Ibrahim", "Mahmud Mohammed", "Ayodeji Ayomide", "Oluwatosin David", "Ismail Musa", "Oluwatemilehin Davison", "Chisom Christain", "Roland Wilson", "Onuoha Nmesoma"]
for name in names_of_students:
    print(name)
names_of_students.sort()
print(names_of_students)

names_of_students.append(input("enter your name"))
print(names_of_students)
names_of_students.pop(5)

print(names_of_students)
print(len(names_of_students))
class_attendance = print(len(names_of_students)) 