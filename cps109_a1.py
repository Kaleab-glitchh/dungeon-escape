# DUNGEON ESCAPE

# This program is a interactive adventure game where the player
# wakes up trapped inside a mysterious dungeon and must find
# a way to escape. The player starts with 100 health and must
# make decisions throughout different rooms. Each room presents
# challenges such as solving riddles, avoiding traps, and
# fighting monsters. Depending on the choices made, the player
# may lose health, gain health, or progress further into the
# dungeon. If the player's health reaches zero, the game ends.
# The main objective is to successfully escape the dungeon
# while keeping the player alive.


def log_result(message):
    # file output- records the result of the game in the results log.
    with open("results.txt", "a") as file:
        file.write(message + "\n")


def get_choice():
    # asks for a choice in Rooms 4 and 5 until it is 1, 2, or 3, then returns it as an integer.
    choice = input("What will you choose: ")
    while choice not in ["1", "2", "3"]:
        print("Invalid input! Try again.")
        choice = input("What will you choose: ")
    return int(choice)


def menu():
    # start every new game with 100 health points.
    health = 100
    # show the menu again after the instructions until start or quit is picked.
    y = 2
    while y == 2:
        print('      Welcome to Dungeon Escape')
        print('1 = Start - 2 = Instructions - 3 = Quit')
        # ask the player whether to start, read instructions, or quit.
        y = input("          Select one: ")
        # repeat the menu until a valid option is entered.
        while y not in ["1", "2", "3"]:
            print("Invalid input! Please choose 1, 2, or 3.")
            y = input("          Select one: ")
        # convert the menu choice to a number.
        y = int(y)
        # display the game instructions before returning to the menu.
        if y == 2:
            print("The objective is to escape the dungeon by duelling SCARYYYY monsters, solving mysteries, and finding your way out of escape rooms. The goal is to escape the room without dying. You start with 100 Health, answer questions correctly or else... Good luck (you're gonna need it!).")
    # end the program when the player selects Quit.
    if y == 3:
        print('GAME ENDED')
        return

    # begin Room 1 when the player chooses to start.
    print(" You slowly open your eyes")
    print(" You wake up from a dream, and you find yourself in an enclosed dark room.   ")
    print(" You hear creaking wood sounds, the lights above rapidly flickering, and the room feels like   it's 4°C ")
    print(" As you're struggling to breathe, you see a door in front of you, ever so slightly open")
    print(" What should you do ?")
    print(" 1 - Get up and try entering through the door, basically blind")
    print(" 2 - Go back to sleep and accept ur fate")
    print(" 3 - Look for a flashlight in the room")

    # g the player's first decision in the dark room.
    room1choice = input(" Select one: ")
    # doesn't allow letters and numbers outside the available choices.
    while room1choice not in ["1", "2", "3"]:
        print('Invalid input, Try again')
        room1choice = input('Select one: ')
    room1choice = int(room1choice)

    # going back to sleep ends the game early.
    if room1choice == 2:
        print('You went back to sleep and never woke up. GAME ENDED')
        return

    # entering blindly costs health when the player trips.
    if room1choice == 1:
        print("You tripped on a flashlight and hit your head. You pick it up, turn it on and walk through the door")
        health -= 10
        print(' -10 health')
        print(' New health =', health)
    # finding the flashlight lets the player keep playing safely.
    else:
        print(" You look around and find a flashlight on the floor! You turn it on and walk through the door")
    print('When you walk through the door, the door behind you suddenly slams shut, leaving you trapped')
    print(' This next room is completely empty')
    print(' However its not as dark as the last because of the flashlight')
    print('You see another locked door at the other side of the room')
    print(' As you walk up to the door, you see a message at the very top saying')
    print(' To escape this room, you must solve the following Python question: ')
    print('x = 5')
    print('y = 2')
    print('Choose 1, 2, or 3')
    print(' x ** y + 5 = __?')
    print('1 - 45/ 2 - 30/ 3 - 35')
    # room 2 asks a Python question to unlock the door.
    anwser1 = input('Select one: ')
    # keeps asking until the correct answer (2) is entered.
    while anwser1 != "2":
        # accepts only integer answers so text cannot crash the game.
        if not anwser1.isdigit():
            print('Invalid input, Try again')
        # wrong answers cost 20 health until the player gets it right.
        else:
            health -= 20
            print('Wrong! Try again ')
            if health <= 0:
                print('You died!')
                log_result("Died in Room 2")
                return
            print('New health =', health)
        anwser1 = input('Select one: ')
    # the correct answer opens the way to Room 3.
    print('Correct!')
    print('The door slowly opens')
    print('You walk into the 3rd room, and...')
    print('Theres a different aura')
    print('Theres blood all over the floor, broken glass at each corner')
    print('All you can feel is this sense of uneasiness')
    print(' And know something is about to go down')
    print(' As you look up')
    print('Theres a 10 Foot Jelly Monster!')
    print('He spots you and quickly starts charging towards you')
    print('What should you do!?')

    # the Jelly Monster fight has three different rounds.
    for round_num in [1, 2, 3]:

        # show the options for the current round.
        # First round - dodge the charging monster or take damage.
        if round_num == 1:
            print("1 - Dodge / 2 - Attack / 3 - Run for exit")
        # second round: the player can use broken glass as a weapon.
        elif round_num == 2:
            print("The monster prepares another attack!")
            print("You notice broken glass on the floor.")
            print("1 - Grab glass / 2 - Punch monster / 3 - Hide")
        # third round: Finish the monster or try to escape.
        else:
            print("The monster is getting weaker!")
            print("1 - Final attack / 2 - Run for exit / 3 - Defend")

        # dont allow invalid choices before continuing the monster round.
        choice = input("What will you choose: ")
        while choice not in ["1", "2", "3"]:
            print("Invalid input! Please choose 1, 2, or 3.")
            choice = input("What will you choose: ")
        choice = int(choice)

        if round_num == 1:
            if choice == 1:
                print("You dodge! The monster crashes into the wall!")
            elif choice == 2:
                print("You attack, but the monster kicks you!")
                health -= 15
                print('You lost 15 health')
            else:
                print("You run, but the monster catches you!")
                health -= 15
                print('You lost 15 health')

        elif round_num == 2:
            if choice == 1:
                print("You grab the glass and injure the monster!")
            elif choice == 2:
                print("You punch the monster, but it strikes back!")
                health -= 10
                print('You lost 10 health')
            else:
                print("You hide, but the monster finds you!")
                health -= 10
                print('You lost 10 health')

        else:
            if choice == 1:
                print("You deliver the final blow!")
                print("The monster collapses!")
            elif choice == 2:
                print("You escape through the door!")
                health -= 10
                print('You lost 10 health')
            else:
                print("You defend yourself and escape!")
                health -= 10
                print('You lost 10 health')
        # show the updated health after each monster round.
        print("Remaining health =", health)

        # stop the adventure if the monster brings the players health to zero.
        if health <= 0:
            print("You died! GAME OVER")
            log_result("Died in Room 3")
            return

    print("You survived Room 3!")
    print("You advance to Room 4!")

    # ROOM 4 - THE FORGOTTEN LIBRARY

    print("You enter Room 4: The Forgotten Library.")
    print("You see an ancient book, a wooden chest, and a dark doorway.")

    # check if the ancient book has already been read.
    book_read = False
    # check whether the one time healing potion has been collected.
    chest_opened = False
    choice = 0

    # let the player explore until choosing the doorway to Room 5.
    while choice != 3:
        print("1 - Read the ancient book")
        print("2 - Open the wooden chest")
        print("3 - Enter the dark doorway")

        # dont allow invalid options when exploring the library.
        choice = get_choice()

        if choice == 1:
            # read the boss clue from an external text file only once.
            if not book_read:
                print("You open the ancient book!")
                # File input: open and display the ancient book contents.
                with open("ancient_book.txt", "r") as file:
                    print(file.read())
                book_read = True
            else:
                print("You already read the book!")

        elif choice == 2:
            # only the first chest opening can restore health.
            if not chest_opened:
                print("You discover a healing potion!")
                # remember the starting health to calculate the actual gain.
                health_before = health
                # health cannot go above the maximum of 100.
                health = min(health + 20, 100)
                print("+", health - health_before, " health!", sep="")
                print("Remaining health =", health)
                chest_opened = True
            else:
                print("The chest is empty!")

        else:
            print("You enter Room 5!")

    # ROOM 5 - THE FINAL BATTLE

    print("ROOM 5 - THE FINAL BATTLE")
    print("A giant stone guardian blocks the exit!")

    # the final guardian fight also has three rounds.
    for boss_round in [1, 2, 3]:
        print("Final Battle - Round", boss_round)

        # the first boss round tests whether the player dodges.
        if boss_round == 1:
            print("The guardian swings its sword!")
            print("1 - Dodge / 2 - Attack / 3 - Run")

        # the second boss round gives an opening to attack its arm.
        elif boss_round == 2:
            print("The guardian's sword gets stuck!")
            print("1 - Hide / 2 - Attack its arm / 3 - Run")

        # the third boss round is the final attack.
        else:
            print("The guardian prepares its greatest attack!")
            print("1 - Attack / 2 - Wait and dodge / 3 - Run")

        # check the player's decision for the current boss round.
        boss_choice = get_choice()

        # remember the health before this round so the loss can be shown.
        health_before = health

        if boss_round == 1:
            if boss_choice == 1:
                print("You successfully dodge!")
            elif boss_choice == 2:
                print("The guardian hits you!")
                health -= 15
            else:
                print("The guardian catches you!")
                health -= 15

        elif boss_round == 2:
            if boss_choice == 1:
                print("The guardian finds you!")
                health -= 10
            elif boss_choice == 2:
                print("You injure the guardian!")
            else:
                print("The guardian throws a stone at you!")
                health -= 15

        else:
            if boss_choice == 1:
                print("You attack too early and the guardian hits you, but you still deal a lethal blow")
                health -= 20
            elif boss_choice == 2:
                print("You dodge and destroy the guardian!")
            else:
                print("The guardian hits you as you escape!")
                health -= 20

        # show how much health was lost this round, then the total left.
        print("You lost", health_before - health, "health")
        print("Remaining health =", health)

        # saves a loss and stop if the player runs out of health.
        if health <= 0:
            print("You died! GAME OVER")
            log_result("Died in Room 5")
            return

    print("CONGRATULATIONS! YOU ESCAPED THE DUNGEON!")

    # file output - add asuccessful escape to the results file.
    log_result("Escaped the dungeon! Health: " + str(health))


menu()