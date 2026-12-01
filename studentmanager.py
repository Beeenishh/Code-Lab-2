# IMPORT MODULES
from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image

# main window
root = Tk()
root.title("Student Manager")
root.geometry("1000x600")
root.resizable(0, 0)
root.iconbitmap("stdicon.ico")

# colours
purple = "#321B58"
lightpurple = "#EDE5F7"
white = "#FFFFFF"

# loading student records
def loadStudents():
    file = open("studentMarks.txt", "r")
    number = int(file.readline())
    students = []

    for i in range(number):
        line = file.readline().strip()
        student = line.split(",")
        students.append(student)

    file.close()
    return students

students = loadStudents()

# saving student records
def saveStudents():
    file = open("studentMarks.txt", "w")
    file.write(str(len(students)) + "\n")

    for student in students:
        file.write(",".join(student) + "\n")

    file.close()

# switch between frames
def switch_to_frame(frame):
    frame.tkraise()

# calculate coursework marks
def courseworkTotal(student):
    return int(student[2]) + int(student[3]) + int(student[4])

# calculate total marks
def totalMarks(student):
    return courseworkTotal(student) + int(student[5])

# calculate percentage
def percentage(student):
    return totalMarks(student) / 160 * 100

# calculate grade
def grade(student):
    mark = percentage(student)

    if mark >= 70:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "F"

# clear the main page
def clearPage():
    for widget in content_frame.winfo_children():
        widget.destroy()

# page heading
def pageHeading(title):
    heading = Label(content_frame, text=title,
                    font=("Arial", 22, "bold"),
                    bg=white, fg=purple)
    heading.pack(pady=15)

# display student records
def displayRecords(records, summary=False):
    output = Text(content_frame, width=82, height=18,
                  font=("Courier New", 11),
                  bg=lightpurple, fg=purple)

    output.pack(padx=10, pady=10)

    output.insert(END, "Name                 ID     Course   Exam    %      Grade\n")
    output.insert(END, "-" * 65 + "\n")

    for student in records:
        output.insert(END,
            f"{student[1]:<21}"
            f"{student[0]:<7}"
            f"{courseworkTotal(student):<9}"
            f"{student[5]:<8}"
            f"{percentage(student):<8.2f}"
            f"{grade(student)}\n")

    if summary:
        total = 0

        for student in records:
            total += percentage(student)

        if len(records) > 0:
            average = total / len(records)
        else:
            average = 0

        output.insert(END, "\n" + "-" * 65)
        output.insert(END, "\nNumber of students: " + str(len(records)))
        output.insert(END, f"\nClass average: {average:.2f}%")

    output.config(state=DISABLED)

# 1. view all student records
def viewAll():
    clearPage()
    pageHeading("All Student Records")
    displayRecords(students, True)

# 2. view individual student record
def viewIndividual():
    clearPage()
    pageHeading("Individual Student Record")

    Label(content_frame, text="Enter student name or number:",
          bg=white, fg=purple,
          font=("Arial", 12)).pack(pady=5)

    search_entry = Entry(content_frame, font=("Arial", 12))
    search_entry.pack(pady=5)

    def searchStudent():
        search = search_entry.get().strip().lower()

        for student in students:
            if search == student[0] or search == student[1].lower():
                clearPage()
                pageHeading("Student Record")
                displayRecords([student])
                return

        messagebox.showerror("Error", "Student not found.")

    Button(content_frame, text="Search",
           bg=purple, fg=white,
           command=searchStudent).pack(pady=10)

# 3. highest scoring student
def highestScore():
    clearPage()
    pageHeading("Highest Scoring Student")

    if len(students) == 0:
        messagebox.showinfo("Information", "No student records.")
        return

    highest = students[0]

    for student in students:
        if totalMarks(student) > totalMarks(highest):
            highest = student

    displayRecords([highest])

# 4. lowest scoring student
def lowestScore():
    clearPage()
    pageHeading("Lowest Scoring Student")

    if len(students) == 0:
        messagebox.showinfo("Information", "No student records.")
        return

    lowest = students[0]

    for student in students:
        if totalMarks(student) < totalMarks(lowest):
            lowest = student

    displayRecords([lowest])

# 5. sort student records
def sortRecords():
    clearPage()
    pageHeading("Sort Student Records")

    def ascending():
        records = sorted(students, key=totalMarks)
        clearPage()
        pageHeading("Ascending Order")
        displayRecords(records, True)

    def descending():
        records = sorted(students, key=totalMarks, reverse=True)
        clearPage()
        pageHeading("Descending Order")
        displayRecords(records, True)

    Button(content_frame, text="Ascending Order",
           bg=purple, fg=white,
           width=25, command=ascending).pack(pady=15)

    Button(content_frame, text="Descending Order",
           bg=purple, fg=white,
           width=25, command=descending).pack(pady=15)

# check student information
def validRecord(record):
    if record[1].strip() == "" or "," in record[1]:
        messagebox.showerror("Error", "Enter a valid student name.")
        return False

    for value in [record[0], record[2], record[3],
                  record[4], record[5]]:
        if not value.isdigit():
            messagebox.showerror("Error", "Enter valid numbers.")
            return False

    if int(record[0]) < 1000 or int(record[0]) > 9999:
        messagebox.showerror("Error", "Student number must be 1000-9999.")
        return False

    for i in range(2, 5):
        if int(record[i]) > 20:
            messagebox.showerror("Error", "Coursework marks must be 0-20.")
            return False

    if int(record[5]) > 100:
        messagebox.showerror("Error", "Exam mark must be 0-100.")
        return False

    return True

# student entry form
def studentForm(values):
    fields = ["Student Number", "Student Name",
              "Coursework 1", "Coursework 2",
              "Coursework 3", "Exam Mark"]

    entries = []

    for i in range(6):
        Label(content_frame, text=fields[i],
              bg=white, fg=purple,
              font=("Arial", 11)).pack()

        entry = Entry(content_frame, width=30,
                      font=("Arial", 11))
        entry.pack(pady=3)
        entry.insert(0, values[i])
        entries.append(entry)

    return entries

# 6. add student record
def addStudent():
    clearPage()
    pageHeading("Add Student Record")

    entries = studentForm(["", "", "", "", "", ""])

    def addRecord():
        record = []

        for entry in entries:
            record.append(entry.get().strip())

        if not validRecord(record):
            return

        for student in students:
            if int(student[0]) == int(record[0]):
                messagebox.showerror("Error", "Student number already exists.")
                return

        students.append(record)
        saveStudents()
        messagebox.showinfo("Success", "Student added successfully.")
        viewAll()

    Button(content_frame, text="Add Student",
           bg=purple, fg=white,
           width=20, command=addRecord).pack(pady=10)

# 7. delete student record
def deleteStudent():
    clearPage()
    pageHeading("Delete Student Record")

    Label(content_frame, text="Enter student name or number:",
          bg=white, fg=purple,
          font=("Arial", 12)).pack(pady=5)

    delete_entry = Entry(content_frame, font=("Arial", 12))
    delete_entry.pack(pady=5)

    def deleteRecord():
        search = delete_entry.get().strip().lower()

        for student in students:
            if search == student[0] or search == student[1].lower():

                confirm = messagebox.askyesno(
                    "Confirm Delete",
                    "Delete " + student[1] + "?")

                if confirm:
                    students.remove(student)
                    saveStudents()
                    messagebox.showinfo("Success", "Student deleted.")
                    viewAll()

                return

        messagebox.showerror("Error", "Student not found.")

    Button(content_frame, text="Delete Student",
           bg="#B44264", fg=white,
           command=deleteRecord).pack(pady=10)

# 8. update student record
def updateStudent():
    clearPage()
    pageHeading("Update Student Record")

    Label(content_frame, text="Enter student name or number:",
          bg=white, fg=purple,
          font=("Arial", 12)).pack(pady=5)

    update_entry = Entry(content_frame, font=("Arial", 12))
    update_entry.pack(pady=5)

    def findStudent():
        search = update_entry.get().strip().lower()

        for student in students:
            if search == student[0] or search == student[1].lower():
                editRecord(student)
                return

        messagebox.showerror("Error", "Student not found.")

    Button(content_frame, text="Find Student",
           bg=purple, fg=white,
           command=findStudent).pack(pady=10)

# edit selected student
def editRecord(student):
    clearPage()
    pageHeading("Edit Student Information")

    entries = studentForm(student)

    def updateRecord():
        record = []

        for entry in entries:
            record.append(entry.get().strip())

        if not validRecord(record):
            return

        for other in students:
            if other is not student and int(other[0]) == int(record[0]):
                messagebox.showerror("Error", "Student number already exists.")
                return

        for i in range(6):
            student[i] = record[i]

        saveStudents()
        messagebox.showinfo("Success", "Student record updated.")
        viewAll()

    Button(content_frame, text="Save Changes",
           bg=purple, fg=white,
           width=20, command=updateRecord).pack(pady=10)

# close application
def quitApp():
    root.destroy()


# FRAME CREATION
welcome_frame = Frame(root)
main_frame = Frame(root)

welcome_frame.place(x=0, y=0, width=1000, height=600)
main_frame.place(x=0, y=0, width=1000, height=600)


# welcome screen background
welcome_image = Image.open("stdwelcome.png")
welcome_image = welcome_image.resize((1000, 600))
welcome_photo = ImageTk.PhotoImage(welcome_image)

welcome_bg = Label(welcome_frame, image=welcome_photo)
welcome_bg.place(x=0, y=0, width=1000, height=600)


# main screen background
bg_image = Image.open("stdbg.webp")
bg_image = bg_image.resize((1000, 600))
bg_photo = ImageTk.PhotoImage(bg_image)

main_bg = Label(main_frame, image=bg_photo)
main_bg.place(x=0, y=0, width=1000, height=600)


# WELCOME SCREEN
title_label = Label(welcome_frame,
                    text="STUDENT\nMANAGER",
                    font=("Arial", 36, "bold"),
                    bg=white, fg=purple)
title_label.place(x=70, y=150)

subtitle = Label(welcome_frame,
                 text="Manage. Track. Achieve.",
                 font=("Arial", 16),
                 bg=white, fg="#692C74")
subtitle.place(x=75, y=290)

def startApp():
    switch_to_frame(main_frame)
    viewAll()

start_button = Button(welcome_frame,
                      text="Get Started",
                      font=("Arial", 14, "bold"),
                      bg=purple, fg=white,
                      command=startApp)
start_button.place(x=100, y=350, width=220, height=45)

quit_button = Button(welcome_frame,
                     text="Quit",
                     font=("Arial", 12),
                     bg="#B44264", fg=white,
                     command=quitApp)
quit_button.place(x=100, y=410, width=220, height=40)


# MAIN SCREEN

# navigation frame
options_frame = Frame(main_frame, bg=purple)
options_frame.place(x=0, y=0, width=220, height=600)

# content frame
content_frame = Frame(main_frame, bg=white)
content_frame.place(x=235, y=45, width=750, height=510)

menu_title = Label(options_frame,
                   text="STUDENT\nMANAGER",
                   font=("Arial", 19, "bold"),
                   bg=purple, fg=white)
menu_title.pack(pady=20)

# navigation buttons
def menuButton(text, function):
    button = Button(options_frame,
                    text=text,
                    font=("Arial", 11),
                    bg="#692C74", fg=white,
                    width=22, height=1,
                    bd=0, command=function)
    button.pack(pady=5)

menuButton("View All Students", viewAll)
menuButton("Individual Record", viewIndividual)
menuButton("Highest Score", highestScore)
menuButton("Lowest Score", lowestScore)
menuButton("Sort Records", sortRecords)
menuButton("Add Student", addStudent)
menuButton("Delete Student", deleteStudent)
menuButton("Update Student", updateStudent)

def goBack():
    switch_to_frame(welcome_frame)

menuButton("Back", goBack)
menuButton("Quit", quitApp)

# display welcome screen
switch_to_frame(welcome_frame)

root.mainloop()