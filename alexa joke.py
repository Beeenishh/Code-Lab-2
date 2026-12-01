# IMPORT MODULES
from tkinter import *
from PIL import ImageTk, Image
import random

# Creating main window
root = Tk()
root.title("Alexa - Joke Assistant")
root.geometry("800x450")
root.resizable(0, 0)
root.iconbitmap("jokeicon.ico")
root.configure(bg="#FFF1B8")

# Background images
welcome_image = Image.open("welcome.jpg")
welcome_image = welcome_image.resize((800, 450))
welcome_photo = ImageTk.PhotoImage(welcome_image)

joke_image = Image.open("jokebg.jpg")
joke_image = joke_image.resize((800, 450))
joke_photo = ImageTk.PhotoImage(joke_image)


# Function to load jokes from text file
def loadJokes():
    file = open("randomJokes.txt", "r", encoding="utf-8")
    jokes = file.readlines()
    file.close()
    return jokes


# Declaring variables
jokes = loadJokes()
punchline = ""


# FUNCTIONS

# Switch between frames
def switch_to_frame(frame):
    frame.tkraise()


# Randomly select a joke
def tellJoke():
    global punchline

    joke = random.choice(jokes)

    setup, punchline = joke.strip().split("?", 1)
    setup = setup + "?"

    setup_label.config(text=setup)
    punchline_label.config(text="")
    punchline_button.config(state=NORMAL)


# Start the application
def startApp():
    switch_to_frame(joke_frame)
    tellJoke()


# Display the punchline
def showPunchline():
    punchline_label.config(text=punchline)


# Display the next joke
def nextJoke():
    tellJoke()


# Return to welcome screen
def goBack():
    switch_to_frame(welcome_frame)


# Close the application
def quitApp():
    root.destroy()


# WELCOME FRAME

welcome_frame = Frame(root)
welcome_frame.place(x=0, y=0, width=800, height=450)

Label(
    welcome_frame,
    image=welcome_photo
).place(x=0, y=0, width=800, height=450)

Button(
    welcome_frame,
    text="Alexa, Tell Me a Joke",
    font=("Arial", 14, "bold"),
    bg="#FFC107",
    fg="#382000",
    command=startApp
).place(x=250, y=350, width=300, height=45)


# JOKE FRAME

joke_frame = Frame(root)
joke_frame.place(x=0, y=0, width=800, height=450)

Label(
    joke_frame,
    image=joke_photo
).place(x=0, y=0, width=800, height=450)


# Title
title_label = Label(
    joke_frame,
    text="Hey, Alexa!",
    font=("Arial", 30, "bold"),
    bg="#FFF1B8",
    fg="#382000"
)
title_label.place(x=200, y=25, width=400)


# Tell me a joke button
joke_button = Button(
    joke_frame,
    text="Alexa, Tell Me a Joke",
    font=("Arial", 14, "bold"),
    bg="#FFC107",
    fg="#382000",
    command=tellJoke
)
joke_button.place(x=250, y=100, width=300, height=45)


# Display joke setup
setup_label = Label(
    joke_frame,
    text="",
    font=("Arial", 16),
    bg="#FFF1B8",
    fg="#382000",
    wraplength=600
)
setup_label.place(x=75, y=165, width=650, height=65)


# Display punchline
punchline_label = Label(
    joke_frame,
    text="",
    font=("Arial", 14),
    bg="#FFF1B8",
    fg="#9C4100",
    wraplength=600
)
punchline_label.place(x=75, y=235, width=650, height=65)


# Show punchline button
punchline_button = Button(
    joke_frame,
    text="Show Punchline",
    font=("Arial", 12),
    bg="#FFC107",
    fg="#382000",
    command=showPunchline,
    state=DISABLED
)
punchline_button.place(x=180, y=325, width=210, height=40)


# Next joke button
next_button = Button(
    joke_frame,
    text="Next Joke",
    font=("Arial", 12),
    bg="#FFC107",
    fg="#382000",
    command=nextJoke
)
next_button.place(x=410, y=325, width=210, height=40)


# Back button
back_button = Button(
    joke_frame,
    text="Back",
    font=("Arial", 12),
    bg="#FFC107",
    fg="#382000",
    command=goBack
)
back_button.place(x=260, y=390, width=120, height=35)


# Quit button
quit_button = Button(
    joke_frame,
    text="Quit",
    font=("Arial", 12),
    bg="#FFC107",
    fg="#382000",
    command=quitApp
)
quit_button.place(x=420, y=390, width=120, height=35)


# Run program
switch_to_frame(welcome_frame)
root.mainloop()