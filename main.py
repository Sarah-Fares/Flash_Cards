from tkinter import *
import pandas
import random
BACKGROUND_COLOR = "#B1DDC6"
current_card = {}
to_learn = {}

try:
    data = pandas.read_csv("data/words_to_learn.csv")
    # print(type(data))
except FileNotFoundError:
    original_data = pandas.read_csv("data/french_words.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")
    # print(to_learn)


def words_to_learn():
    to_learn.remove(current_card)
    print(len(to_learn))
    data = pandas.DataFrame(to_learn)
    # Writing to csv
    data.to_csv("data/words_to_learn.csv", index=False)
    generate_random_word()


def generate_random_word():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    canvas.itemconfig(title, text="French", fill="black")
    canvas.itemconfig(word, text=current_card["French"], fill="black")
    canvas.itemconfig(canvas_image, image=card_front_img)
    flip_timer = window.after(3000, func=flip_card)


def flip_card():
    # To change canvas image
    canvas.itemconfig(canvas_image, image=card_back_img)
    # To change color of the text in canvas
    canvas.itemconfig(title, text="English", fill="white")
    ''' My Solution to get the translated word. '''
    # current_word = canvas.itemcget(word, 'text')
    # for required_dict in range(0, len(to_learn)):
    #     if current_word == to_learn[required_dict]["French"]:
    #         print(to_learn[required_dict])
    #         canvas.itemconfig(word, text=to_learn[required_dict]["English"], fill="white")

    ''' Her Solution to get the translated word.'''
    # print(current_card)
    canvas.itemconfig(word, text=current_card["English"], fill="white")


window = Tk()
window.title("Flashy")
window.config(bg=BACKGROUND_COLOR, padx=50, pady=50)

flip_timer = window.after(3000, func=flip_card)

# Images
card_front_img = PhotoImage(file="images/card_front.png")
card_back_img = PhotoImage(file="images/card_back.png")
right_img = PhotoImage(file="images/right.png")
wrong_img = PhotoImage(file="images/wrong.png")

# Canvas
canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
canvas_image = canvas.create_image(400, 263, image=card_front_img)
title = canvas.create_text(400, 150, font=("Ariel", 40, "italic"), text="")
word = canvas.create_text(400, 263, font=("Ariel", 60, "bold"), text="")
canvas.grid(row=0, column=0, columnspan=2)


# Buttons
wrong_button = Button(image=wrong_img, highlightthickness=0, command=generate_random_word)
wrong_button.grid(row=1, column=0)

right_button = Button(image=right_img, highlightthickness=0, command=words_to_learn)
right_button.grid(row=1, column=1)

generate_random_word()

window.mainloop()

