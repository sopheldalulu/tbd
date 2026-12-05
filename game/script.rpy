# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define c = Character("cat???", color="#ffffff")
image cat = "images/cat.png"
transform cat_position:
    zoom 1.0
    xalign 0.5
    yalign 1.0
    yoffset -190
    
define j = Character("janie", color="#ff9494")
image janie angry = "images/janie_angry.png"
image janie annoyed = "images/janie_annoyed.png"
image janie annoyed_talking = "images/janie_annoyed_talking.png"
image janie confused = "images/janie_confused.png"
image janie happy = "images/janie_happy.png"
image janie neutral = "images/janie_neutral.png"
image janie normal_talking = "images/janie_normal_talking.png"
image janie pout = "images/janie_pout.png"
image janie smug = "images/janie_smug.png"
image janie worried = "images/janie_worried.png"
transform janie_position:
    zoom 0.85
    xalign 0.5
    yalign 1.0

define p = Character("you", color="#ffffff")
define mystery = Character("???", color="#ffe6e6")

#player stats
default friendship = 0
default knowledge = 0
default independence = 0


# The game starts here.

label start:

    scene black
    with fade
    
    centered "chapter 1: stray encounter"
    "another long day."
    "the sun had already set, and the streets were quiet."
    "all i wanted was to get home, take a shower, go to bed, and forget about my responsibilities."
    "unfortunately, it seemed the universe had other plans for me."

    c "nya~"
    p "what the-"
    "i stoppped walking"
    "was that a cat?"
    c "nya~!!"
    "another meow, this time sounded more lost and helpless"

    

    return
