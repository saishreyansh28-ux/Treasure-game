print("Welcome to the cave of death!")
name=input("What is your name?")
print("Will you find the treasure or will you die,",name)
print("There are two passages, which do you go")

passage=input("left-right:").lower()

if passage == "right":
    print("You have chosen to go to the right")
    print("You see 3 monsters and a sword on the ground beside the monsters, What do you do?")
    print("a:Pick the sword and fight the monsters")
    print("b:You go back to the beginning")

    fightornot=input("a-b:").lower()
      
    if fightornot == "a":
        print("You fight with them and you defeat them")
        print("You move forward and find an empty room and you look below and find the treasure!")
        print("You have won the game, Congratulations on your treasure!")

    if fightornot == "b":
            print("You go back")
            
if passage == "left":
                print("You have chosen to go left")
                print("You see a dead snake and a sign saying DO NOT GO FORWARD, What do you do?")
                print("a:Continue")
                print("b:Go back to beginning")

                goornot=input("a-b:").lower()

                if goornot == "a":
                    print("You walk forward, see an closed door. What do you do?")
                print("a:open the door")
                print("b:Walk back to the beginning")

                openornot=input("a-b:").lower()

                if openornot == "a":
                    print("You open the door and find the treasure, you are the winner!")
                    if openornot == "b":
                        print("You go back to the beginning, Restart to Begin again!")

                        if goornot == "b":
                            print("You go back to the beginning, Restart to Begin again!")
                            

                        
                

