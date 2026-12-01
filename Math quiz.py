# IMPORT MODULES
from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
import random

# Main window creation
root = Tk()
root.title("Arithmetic Quiz")
root.geometry("800x450")
root.resizable(0, 0)
root.iconbitmap("mathlogo.ico")

# Background image
bg_image = Image.open("mathbg.png")
bg_image = bg_image.resize((800, 450))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = Label(root, image=bg_photo)
bg_label.place(x=0, y=0, width=800, height=450)

# Declaring Variables
level = 1
question_number = 0
score = 0
attempt = 1
correct_answer = 0
player_name = ""
streak = 0


# Function to switch between frames
def switch_to_frame(frame):
    frame.tkraise()


# FUNCTIONS

# Get the player's name
def enterName():
    global player_name

    player_name = name_entry.get().strip()

    if player_name == "":
        messagebox.showwarning("Name Required", "Please enter your name")
    else:
        welcome_label.config(text="Welcome, " + player_name + "!")
        displayMenu()


# Display difficulty menu
def displayMenu():
    global score, question_number, streak

    score = 0
    question_number = 0
    streak = 0

    switch_to_frame(menu_frame)


# Generate random numbers based on difficulty
def randomInt(level):
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


# Randomly choose addition or subtraction
def decideOperation():
    return random.choice(["+", "-"])


# Update progress bar
def updateProgress():
    progress_bar.delete("all")

    progress = (question_number - 1) * 24

    progress_bar.create_rectangle(
        0, 0, progress, 12,
        fill="#9E1228",
        outline=""
    )


# Display a new question
def displayProblem():
    global question_number, attempt, correct_answer

    question_number += 1
    attempt = 1

    num1 = randomInt(level)
    num2 = randomInt(level)
    operation = decideOperation()

    if operation == "+":
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2

    question_label.config(
        text=str(num1) + " " + operation + " " + str(num2) + " ="
    )

    number_label.config(text="Question " + str(question_number) + " of 10")
    score_label.config(text="Score: " + str(score))
    streak_label.config(text="Answer Streak: " + str(streak))
    feedback_label.config(text="")
    answer_entry.delete(0, END)

    updateProgress()


# Check if answer is correct
def isCorrect(answer):
    if answer == correct_answer:
        feedback_label.config(text="Correct!", fg="green")
        return True
    else:
        feedback_label.config(text="Wrong answer!", fg="red")
        return False


# Start the quiz
def startQuiz(chosen_level):
    global level

    level = chosen_level
    switch_to_frame(quiz_frame)
    displayProblem()


# Check submitted answer
def submitAnswer():
    global score, attempt, streak

    try:
        answer = int(answer_entry.get())
    except ValueError:
        messagebox.showwarning("Error", "Please enter a number")
        return

    if isCorrect(answer):
        if attempt == 1:
            score += 10
            streak += 1
        else:
            score += 5

        nextQuestion()

    else:
        streak = 0
        streak_label.config(text="Answer Streak: 0")

        if attempt == 1:
            attempt = 2
            feedback_label.config(text="Wrong! Try again.", fg="red")
            answer_entry.delete(0, END)
        else:
            messagebox.showinfo(
                "Incorrect",
                "The correct answer was " + str(correct_answer)
            )
            nextQuestion()


# Move to next question
def nextQuestion():
    if question_number == 10:

        progress_bar.delete("all")
        progress_bar.create_rectangle(
            0, 0, 240, 12,
            fill="#9E1228",
            outline=""
        )

        score_label.config(text="Score: " + str(score))
        streak_label.config(text="Answer Streak: " + str(streak))

        root.update_idletasks()

        displayResults()
    else:
        displayProblem()


# Display final results
def displayResults():
    if score > 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"

    result = (
        "Well done, " + player_name + "!\n\n"
        "You have completed the quiz.\n\n"
        "Your Score: " + str(score) + "/100\n"
        "Your Grade: " + grade + "\n\n"
        "Would you like to play again?"
    )

    again = messagebox.askyesno("Quiz Completed!", result)

    if again:
        displayMenu()
    else:
        root.destroy()


# WELCOME FRAME
welcome_frame = Frame(root, bg="#FCF3E8")
welcome_frame.place(x=240, y=80, width=320, height=310)

Label(
    welcome_frame,
    text="ARITHMETIC QUIZ",
    font=("Arial", 22),
    bg="#FCF3E8",
    fg="#9E1228"
).pack(pady=30)

Label(
    welcome_frame,
    text="What is your name?",
    font=("Arial", 14),
    bg="#FCF3E8",
    fg="#9E1228"
).pack(pady=10)

name_entry = Entry(
    welcome_frame,
    font=("Arial", 14),
    width=20,
    justify="center"
)
name_entry.pack(pady=10)

Button(
    welcome_frame,
    text="LET'S PLAY",
    font=("Arial", 14),
    width=15,
    command=enterName
).pack(pady=15)


# MENU FRAME
menu_frame = Frame(root, bg="#FCF3E8")
menu_frame.place(x=240, y=80, width=320, height=310)

welcome_label = Label(
    menu_frame,
    text="",
    font=("Arial", 16),
    bg="#FCF3E8",
    fg="#9E1228",
    wraplength=290
)
welcome_label.pack(pady=15)

Label(
    menu_frame,
    text="DIFFICULTY LEVEL",
    font=("Arial", 20),
    bg="#FCF3E8",
    fg="#9E1228"
).pack(pady=10)

Button(
    menu_frame,
    text="1. Easy",
    width=20,
    command=lambda: startQuiz(1)
).pack(pady=5)

Button(
    menu_frame,
    text="2. Moderate",
    width=20,
    command=lambda: startQuiz(2)
).pack(pady=5)

Button(
    menu_frame,
    text="3. Advanced",
    width=20,
    command=lambda: startQuiz(3)
).pack(pady=5)


# QUIZ FRAME
quiz_frame = Frame(root, bg="#FCF3E8")
quiz_frame.place(x=240, y=80, width=320, height=310)

number_label = Label(
    quiz_frame,
    text="",
    font=("Arial", 14),
    bg="#FCF3E8",
    fg="#9E1228"
)
number_label.pack(pady=5)

# Progress bar
progress_bar = Canvas(
    quiz_frame,
    width=240,
    height=12,
    bg="#E8D8CA",
    highlightthickness=0
)
progress_bar.pack(pady=3)

question_label = Label(
    quiz_frame,
    text="",
    font=("Arial", 24),
    bg="#FCF3E8",
    fg="#9E1228"
)
question_label.pack(pady=5)

answer_entry = Entry(
    quiz_frame,
    font=("Arial", 16),
    width=10,
    justify="center"
)
answer_entry.pack(pady=5)

Button(
    quiz_frame,
    text="Submit Answer",
    command=submitAnswer
).pack(pady=5)

Button(
    quiz_frame,
    text="Back to Menu",
    command=displayMenu
).pack(pady=5)

feedback_label = Label(
    quiz_frame,
    text="",
    font=("Arial", 12),
    bg="#FCF3E8",
    fg="#9E1228"
)
feedback_label.pack(pady=3)

score_label = Label(
    quiz_frame,
    text="Score: 0",
    font=("Arial", 14),
    bg="#FCF3E8",
    fg="#9E1228"
)
score_label.pack(pady=3)

# Answer streak
streak_label = Label(
    quiz_frame,
    text="Answer Streak: 0",
    font=("Arial", 12),
    bg="#FCF3E8",
    fg="#9E1228"
)
streak_label.pack(pady=3)


# Run program
switch_to_frame(welcome_frame)
root.mainloop()