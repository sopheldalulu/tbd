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


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show cat at cat_position
    with dissolve
    c "nya~"
    narrator "in a more lost and helpless manner it meows again"
    c "nya~!!!!"

    # These display lines of dialogue.

    j "You've created a new Ren'Py game."

    j "Once you add a story, pictures, and music, you can release it to the world!"

    # This ends the game.

    return
