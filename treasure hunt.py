 def game():
    print("Welcome to Treasure Hunt!")
    print('''Vanishing Point
    88888888888888888888888888888888888888888888888888888888888888888888888
    88.._|      | `-.  | `.  -_-_ _-_  _-  _- -_ -  .'|   |.'|     |  _..88
    88   `-.._  |    |`!  |`.  -_ -__ -_ _- _-_-  .'  |.;'   |   _.!-'|  88
    88      | `-!._  |  `;!  ;. _______________ ,'| .-' |   _!.i'     |  88
    88..__  |     |`-!._ | `.| |_______________||."'|  _!.;'   |     _|..88
    88   |``"..__ |    |`";.| i|_|MMMMMMMMMMM|_|'| _!-|   |   _|..-|'    88
    88   |      |``--..|_ | `;!|l|MMoMMMMoMMM|1|.'j   |_..!-'|     |     88
    88   |      |    |   |`-,!_|_|MMMMP'YMMMM|_||.!-;'  |    |     |     88
    88___|______|____!.,.!,.!,!|d|MMMo * loMM|p|,!,.!.,.!..__|_____|_____88
    88      |     |    |  |  | |_|MMMMb,dMMMM|_|| |   |   |    |      |  88
    88      |     |    |..!-;'i|r|MPYMoMMMMoM|r| |`-..|   |    |      |  88
    88      |    _!.-j'  | _!,"|_|M<>MMMMoMMM|_||!._|  `i-!.._ |      |  88
    88     _!.-'|    | _."|  !;|1|MbdMMoMMMMM|l|`.| `-._|    |``-.._  |  88
    88..-i'     |  _.''|  !-| !|_|MMMoMMMMoMM|_|.|`-. | ``._ |     |``"..88
    88   |      |.|    |.|  !| |u|MoMMMMoMMMM|n||`. |`!   | `".    |     88
    88   |  _.-'  |  .'  |.' |/|_|MMMMoMMMMoM|_|! |`!  `,.|    |-._|     88
    88  _!"'|     !.'|  .'| .'|[@]MMMMMMMMMMM[@] \|  `. | `._  |   `-._  88
    88-'    |   .'   |.|  |/| /                 \|`.  |`!    |.|      |`-88
    88      |_.'|   .' | .' |/                   \  \ |  `.  | `._-Lee|  88
    88     .'   | .'   |/|  /                     \ |`!   |`.|    `.  |  88
    88  _.'     !'|   .' | /                       \|  `  |  `.    |`.|  88
    88 vanishing point 888888888888888888888888888888888888888888888(FL)888''')
    print("your mission is to find the treasure.")
    choice1=input('you\'re at a crossroad,enter "left" or "right" ')
    if choice1 =="left" or choice1=="Left":
        print("DAMN RIGHT CHOICE GURL")
    else:
        print("sorry game over")
        exit()

    choice_2=input('you\'re at a lake ,"swim" or "wait for a boat" ')

    if choice_2.lower()=="wait for a boat":
        print("DAMN RIGHT CHOICE GURL")

    else:
        print("sorry pls womanup and try again")
        exit()

    choice3=input('THERE ARE 3 DOORS/n which one would u want to go through "red","yellow" or "blue" ')
    if choice3.lower()=="blue"or choice3.lower()=="red":
         print("sorry game over")
         exit()
    else:
        print("DAMN GURL U WON")
print(" if u want to retry the game enter->1 else enter->0 ")
game()
choice4=input('enter choice: ')
if choice4==1:
    game()
else:
    print("sorry game over")



