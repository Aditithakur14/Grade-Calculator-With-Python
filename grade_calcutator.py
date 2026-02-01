#This is a simple python code to calculate Grades(CGPA).
#Basic Logic used:
#Main formula - Average = Total Marks ÷ Number of Subjects 
#1.Enter the total number of subjects.
#2.Then we need to enter the total credits of the perticular.
#3.And next enter the credits obtained.
#4.And then at then your final grade will be shown.def calculate_grade(avg):

#  ~~~ CODE ~~~

    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"
print("Student Grade Calculator")
n = int(input("Enter number of subjects: "))
marks = []
for i in range(n):
    m = int(input(f"Enter marks for subject {i+1}: "))
    marks.append(m)
total = sum(marks)
average = total / n
print("\nTotal Marks:", total)
print("Average Marks:", average)
print("Grade:", calculate_grade(average))