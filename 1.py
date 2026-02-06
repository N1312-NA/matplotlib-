import matplotlib.pyplot as plt

students_names= ["sanjay", "rahul","karan","wasim","ramesh","ajay","sartaj","priya"]

students_marks=[35,50,20,45,25,40,25,40]

marks_perc= []
for x in students_marks:
    res= (x/50)*100
    marks_perc.append(res)

print(marks_perc)

def marks_line_chart():
    plt.plot(students_names, students_marks)
    plt.title("students mark graphs")
    plt.xlabel("students names")
    plt.ylabel("students marks")
    plt.show()

marks_line_chart()

def percentage_bar_chart():
    plt.bar(students_names, marks_perc)
    plt.title("students' percentage graphs")
    plt.xlabel(" student names")
    plt.ylabel(" student percentage")
    plt.show()

percentage_bar_chart()