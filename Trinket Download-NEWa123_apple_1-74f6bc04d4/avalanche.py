# Apple Avalanche 

import turtle as trtl
import random

# ------------- constants and globals -------------
APPLE_IMAGE = "applelogo.gif"    
BACKGROUND_IMAGE = "background.gif"

letter_list = list("asdfjkl")
current_letter = ""              

score = 0 

apple = trtl.Turtle()  
score_writer = trtl.Turtle()
           
# set up the screen
wn = trtl.Screen()
wn.setup(width=800.0, height=500.0)
wn.bgpic(BACKGROUND_IMAGE)
wn.addshape(APPLE_IMAGE)

apple.penup()
apple.hideturtle()

# ------------- functions students will complete -------------

def generate_random_letter():
    global current_letter, letter_list

    if len(letter_list)==0:
        return ""
    else:
        number_of_letters = len(letter_list)
        slot = random.randint(0,number_of_letters-1)
        current_letter=letter_list.pop(slot)
        return current_letter
    

score_writer.hideturtle()
score_writer.penup()
score_writer.goto(350, 350)
score_writer.write(score, font=("Courier", 30, "bold"))

def update_score():
    global score
    score+=1
    score_writer.clear()
    score_writer.write(score, font=("Courier", 30, "bold"))
    print(score)




def get_random_xy():
    x = random.randint(-300,300)
    y = random.randint(50,250)
    return (x,y)

def draw_apple_and_letter():


    global current_letter

    apple.clear()          # erase old letter
    apple.shape(APPLE_IMAGE)
    apple.showturtle()

    current_letter = generate_random_letter()
    if current_letter == "":
        apple.hideturtle()
        return
    location = get_random_xy()
    apple.goto(location[0], location[1])
    apple.write(current_letter, font=("Courier", 40, "bold"))
    return
    
def drop_apple():
    """
    Make the apple fall straight down and then draw a new apple and letter.
    """
    global apple
    xcoord = apple.xcor()
    ycoord = apple.ycor()
    apple.goto(xcoord, ycoord-250)
    apple.clear()
    apple.hideturtle()
    draw_apple_and_letter()


# ------------- key handling -------------

def handle_key(letter_pressed):
    """
    Called when a key is pressed.
    If the key matches the current letter, drop the apple.
    """
    global current_letter
    # Compare the key pressed to the letter on the apple
   
    if letter_pressed == current_letter:
        drop_apple()
        update_score()



# individual key functions 
def press_a():
    handle_key("a")

def press_s():
    handle_key("s")

def press_d():
    handle_key("d")

def press_f():
    handle_key("f")

def press_j():
    handle_key("j")

def press_k():
    handle_key("k")

def press_l():
    handle_key("l")




# ------------- basic setup and start -------------

# draw the first apple and letter
draw_apple_and_letter()
print(get_random_xy())

# connect keys
wn.onkeypress(press_a, "a")
wn.onkeypress(press_s, "s")
wn.onkeypress(press_d, "d")
wn.onkeypress(press_f, "f")
wn.onkeypress(press_j, "j")
wn.onkeypress(press_k, "k")
wn.onkeypress(press_l, "l")

wn.listen()
wn.update()
trtl.mainloop()