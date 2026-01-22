print("what transport do you want?")
print("1. bike")
print("2. car")

choice = int(input("type your choice 1 or 2: "))
if(choice == 1):
    print("what type of bike")
    print("1.scooty")
    print("2.scooter")
    choice2 = int(input("type your choice 1 or 2: "))
    if choice2 == 1:
        print("you have selected a scooty")
    else:
        print("you have selected a scooter")
elif(choice == 2):
    print("what type of car do you want: ")
    print("1.sedan")
    print("2.XUV")
    choice3 = int(input("select 1 or 2: "))
    if choice3 == 1:
        print("you have selected a sedan")
    else:
        print("you have selected a XUV")
else:
    print(" invalid input")
