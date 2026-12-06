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
image janie angry = im.Scale("images/janie_angry.png", 850, 850)
image janie annoyed = im.Scale("images/janie_annoyed.png", 850, 850)
image janie annoyed talking = im.Scale("images/janie_annoyed_talking.png", 850, 850)
image janie confused = im.Scale("images/janie_confused.png", 850, 850)
image janie happy = im.Scale("images/janie_happy.png", 850, 850)
image janie neutral = im.Scale("images/janie_neutral.png", 850, 850)
image janie normal talking = im.Scale("images/janie_normal_talking.png", 850, 850)
image janie pout = im.Scale("images/janie_pout.png", 850, 850)
image janie smug = im.Scale("images/janie_smug.png", 850, 850)
image janie worried = im.Scale("images/janie_worried.png", 850, 850)

transform janie_position:
    xalign 0.5
    yalign 1.0
transform janie_position:
    xysize (750, 750)
    xalign 0.5
    yalign 1.0


define mystery = Character("???", color="#ffe6e6")

#player options
default player_name = "Player"

define p = Character("[player_name]", color="#ffffff")

default subject = "they"
default object_pronoun = "them"
default possessive = "their"
default possessive_pronoun = "theirs"
default verb_be = "are"
default verb_have = "have"

#player stats
default friendship = 0
default knowledge = 0
default independence = 0

#backgrounds
# BACKGROUNDS
image bg nightpark = Transform("images/backgrounds/nightpark.png", xysize=(1920, 1080))
image bg nightstreet = Transform("images/backgrounds/nightstreet.png", xysize=(1920, 1080))
image bg room = Transform("images/backgrounds/livingroom.png", xysize=(1920, 1080))
image bg bedroom = Transform("images/backgrounds/bedroom.png", xysize=(1920, 1080))
image bg kitchen = Transform("images/backgrounds/kitchen.png", xysize=(1920, 1080))
image bg office = Transform("images/backgrounds/office.png", xysize=(1920, 1080))
image bg supermarket = Transform("images/backgrounds/supermarket.png", xysize=(1920, 1080))
image bg park = Transform("images/backgrounds/park.png", xysize=(1920, 1080))
image bg nightliving = Transform("images/backgrounds/nightliving.png", xysize=(1920, 1080))
image bg nightbed = Transform("images/backgrounds/nightbed.png", xysize=(1920, 1080))

#character setup
label character_setup:
    scene black
    with fade
    centered "before this story begins..."
    "what is your name?"
    $ player_name = renpy.input("enter your name:", length=20).strip()
    if player_name == "":
        $ player_name = "Yuu"
    
    "nice to meet you, [player_name]!"
    "What pronouns do you use?"

    menu:

        "She / Her":

            $ subject = "she"
            $ object_pronoun = "her"
            $ possessive = "her"
            $ possessive_pronoun = "hers"
            $ verb_be = "is"
            $ verb_have = "has"

        "He / Him":

            $ subject = "he"
            $ object_pronoun = "him"
            $ possessive = "his"
            $ possessive_pronoun = "his"
            $ verb_be = "is"
            $ verb_have = "has"

        "They / Them":

            $ subject = "they"
            $ object_pronoun = "them"
            $ possessive = "their"
            $ possessive_pronoun = "theirs"
            $ verb_be = "are"
            $ verb_have = "have"

        "Custom pronouns":

            $ subject = renpy.input("Subject (e.g. she, he, they):", length=20).strip() or "they"

            $ object_pronoun = renpy.input("Object (e.g. her, him, them):", length=20).strip() or "them"

            $ possessive = renpy.input("Possessive (e.g. her, his, their):", length=20).strip() or "their"

            $ possessive_pronoun = renpy.input("Possessive pronoun (e.g. hers, his, theirs):", length=20).strip() or "theirs"

            "Which verb form should we use?"

            menu:

                "Is / Has":

                    $ verb_be = "is"
                    $ verb_have = "has"

                "Are / Have":

                    $ verb_be = "are"
                    $ verb_have = "have"

    "Your name is [player_name!q]."

    "Your pronouns are [subject!q]/[object_pronoun!q]."

    menu:
        "yes, that's correct.":
            jump chapter_one
        "no, i want to change them.":
            jump character_setup


# The game starts here.

label start:

    jump character_setup

label chapter_one:
    scene black
    with fade
    
    centered "chapter 1: stray encounter"
    scene bg nightstreet
    with fade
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

    scene bg nightpark
    with dissolve

    show cat at cat_position
    with hpunch

    "near a bush sat a small white cat."
    "its fur was dirty and its little paws were trembling."

    p "hey kitty"
    p "whatcha doing out here all alone?"
    c "mrow~"
    "the cat stared at me with its enormous blue eyes, as if it was trying to tell me something."
    p "oh come on, you can't just stare at me like that."
    
    menu:
        "slowly offer the cat your hand":
            $ friendship += 5
            "i crouched down and carefully extended my hand"
            "after a moment of hesitation, the cat rubbed its head against my palm, purring softly"
            c "purr~"
            p "you're a friendly little thing, aren't you?"
        
        "look around for its owner":
            $ friendship += 2
            "i looked around the street but nobody seemed to be searching for a cat"
            p "are you lost?"
            c "nya..."
        
        "sit beside the cat until it feels comfortable":
            $ friendship += 5
            "i sat down on the around, giving the cat some space to approach me"
            "eventually, it walked over and settled beside me"
            p "there you go. nothing to be afraid of."

    
    "the cat didn't have a collar, and there was no sign of an owner."
    "i couldn't bring myself to just leave it here..."
    p "alright, you can come home with me"
    c "nya!!"
    p "but! just for tonight okay, kitty?"
    "famous last words."
    "ayogima 🤣🤣"

    hide cat
    with dissolve
    jump arriving_home

#arriving home
label arriving_home:
    scene bg nightliving
    with fade
    show cat at cat_position
    with dissolve
    
    p "home sweet home"
    p "it's not much, but it's warmer than being outside."
    "the cat immediately began exploring every corner of the room."
    p "make yourself comfortable i guess"
    c "nya~"
    "i laughed and went to go prepare some water and a comfy blanket for the cat"
    "within minutes it had made itself at home."

    menu:
        "gently pet the cat":
            $ friendship += 5
            "i gently stroked its soft white fur"
            c "purrrrrr"
            p "goodnight kitty"

        "let the cat rest":
            $ independence += 2
            "it looked exhausted so i decided to leave it alone"
            p "get some sleep. you've had a looooong day"
    
    hide cat
    with dissolve

    scene bg nightbed
    with fade

    "i turned off the lights and headed to bed, exhausted"
    "...and for the first time in a long time, my home felt a little less empty"

    scene black
    with fade

    "that night, something...strange. happened"
    pause 0.5
    "something that honestly should NOT have even been possible?!"

    jump transformation

#chapter 2: wait...youre human?!
label transformation:
    scene black
    with fade

    centered "chapter 2: wait...you're human?!"

    scene bg bedroom
    with fade
    "the next morning"
    "i jolted awake to the sound of a loud thud in the living room"

    with vpunch
    mystery "OW!!"
    p "ugh...agh..."
    p "whaat.."
    p "please don't tell me the cat broke something alreadyyy"
    "my words slurred from sleep"
    mystery "why are these things so difficult to use?!"
    p "wait..."
    p "what the hell is that voice?!"
    "that was NOT a meow."
    "i rubbed my eyes and bolted to the living room."

    scene bg room
    with hpunch

    show janie confused
    with hpunch
    "there was not a cat in my living room but a girl?!"
    "she was white hair, bright blue eyes..."
    "and cat ears."

    p "W-WHO ARE YOU?!!!!!???"
    show janie worried
    mystery "why are you making that noise? and that face?"
    p "WHAT...WHAT ARE YOU DOING IN MY HOUSE?!"
    show janie annoyed talking
    mystery "you brought me here yesterday."
    p "..."
    p "i brought home a cat."
    show janie smug
    mystery "exactly."
    p "..."
    p "no."
    show janie neutral
    mystery "yes"
    p "absolutely not."
    show janie pout
    mystery "you are being really dramatic"
    p "you were a CAT. a C-A-T cat!"
    show janie angry
    mystery "and you're LOUD"
    show janie neutral
    "we stared at each other for a moment, both of us trying to process the situation"
    p "okay."
    p "i am going back to bed."
    scene bg room
    with fade

    show janie neutral
    with dissolve
    p "okay. let's start over."    
    p "you're telling me that you were a cat yesterday, and now you're a human?"   
    show janie normal talking
    mystery "yes. how many times must i explain it?"
    show janie annoyed
    p "and you have absolutely no idea how this happened?"
    show janie confused
    mystery "no..."
    show janie annoyed talking
    with hpunch
    mystery "i went to sleep, and when i woke up, i looked like THIS."
    show janie worried 
    mystery "is there something wrong with me? am i sick?"
    menu:
        "reassure her":
            $ friendship += 10
            p "no, you're just a little different."
            p "we'll figure this out together."
            show janie happy
            mystery "really?"
            p "really."
        "try to understand what happened":
            $ knowledge += 5
            p "there must be some explanation for this."
            show janie confused
            mystery "do humans normally turn into cats?"
            p "...not that i'm aware of?"
        "make a joke to lighten the mood":
            $ friendship += 5
            p "well, at least i won't need to buy a little box anymore!"
            show janie annoyed talking
            mystery "i dont know what that means."
            p "probably for the best."
    show janie neutral
    p "anyway, do you have a name?"
    show janie confused
    mystery "a name?"
    p "something people call you"
    show janie normal talking
    mystery "yesterday you called me kitty?"
    show janie neutral
    p "...right. we should probably find you a proper name."
    "how about janie?"
    show janie confused
    mystery "ja...nie?"
    p "yeah. it's a nice name."
    show janie happy
    j "janie."
    j "i like it-nya!"
    show janie annoyed
    $ friendship += 5





    return
