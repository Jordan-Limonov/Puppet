# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define n = Character("")
define ni = Character("", what_italic=True)
define puppet = Character("[p]")
# character stats defined as [level,atk, def, spd, hp, ammoCapacity]
define puppetStats = [1,1,1,1,10,3]
# defines "pity" counts for [atk,def,spd,hp]
define puppetStatCounter = [0,0,0,0]
define doe = Character("[s1]")
define kurt = Character("[s2]")
define tanya = Character("[s3]")
define winona = Character("[s4]")
define cade = Character("[s5]")
define sawyer = Character("[s6]")

define currLineup = ["puppet", "doe", "kurt", "tanya"]

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    # # scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    # # show eileen happy

    # These display lines of dialogue.
    python:
        p = renpy.input("NAME YOUR CHARACTER")
        p = p.strip() or __("P")
        if p == "P":
            p_flag = False
        else:
            p_flag = True
    if not p_flag:
        n "YOU MUST NAME YOUR CHARACTER"
        jump start
    jump nameSoldiers
label nameSoldiers:
    python:
        # TODO: handle case when player inputs OG name
        # for the sake of natural gameplay, probably just change to an alternate name
        s1 = renpy.input("NAME SOLDIER 1")
        s1 = s1.strip() or __("D")
        s2 = renpy.input("NAME SOLDIER 2")
        s2 = s2.strip() or __("K")
        s3 = renpy.input("NAME SOLDIER 3")
        s3 = s3.strip() or __("T")
        s4 = renpy.input("NAME SOLDIER 4")
        s4 = s4.strip() or __("W")
        s5 = renpy.input("NAME SOLDIER 5")
        s5 = s5.strip() or __("C")
        s6 = renpy.input("NAME SOLDIER 6")
        s6 = s6.strip() or __("S")

    n "RELAYING ORDERS"
    n "YOU ARE TO NAVIGATE TO THE SPECIFIED VILLAGE"
    n "KILL ANY AND ALL ENEMIES YOU FIND"

    ni "The scratchy, abrasive voice abruptly stops speaking. [puppet] stows away the radio before making their way through a temporary camp set up in the middle of a dense forest in the middle of summer."
    ni "The trees are a sickeningly vivid green, the sky a burnt orange. The sticky heat of the environment feels like someone had doused everything with a light layer of honey."
    ni "[puppet] reaches the middle of the camp and claps their hands forcefully."

    puppet "Everyone, listen up!"
    doe "Yes, sir!"
    puppet "New orders. We're going to a nearby village and killing any and all enemies we find."
    kurt "U-understood!"
    tanya "Understood, [puppet]! Shall [doe], [kurt], and I join you at the vanguard?"
    puppet "Yes. [winona], [cade], and [sawyer], are you listening?"
    winona "Yes?"
    cade "What's it now?"
    sawyer "..."
    puppet "You three are in reserve for the vanguard. Everyone else will bring up the rear."
    winona "Understood, [puppet]."
    puppet "Move out!"
    # move to menu
    python:
        dayState = 1
    jump menu

label endGame:
    return

# TODO: maybe remove this later
label toggleMenu:
    python:
        quick_menu = not quick_menu
    call screen battle