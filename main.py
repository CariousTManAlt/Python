##Main name logic
Name_1 = input("Please enter your first name: ").lower()
Name_2 = input("Please enter your last name: ").lower()

##GLaDOS name logic
if Name_1 == "glados":
    Name_1 = "GLaDOS"

##Oliver's one    
if Name_1 == "oliver" and Name_2 == "ramsey": 
    print("You like Kristin")

##Mr. Samuelson's text block
elif Name_1 == "mr.samuelson" or "henry" and Name_2 == "samuelson":
    print("Mr.Samuelson is a great teacher!")

##Santino's one
elif Name_1 == "santino" and Name_2 == "fernandez": 
    print("You're a femboy and we love you pookie")

##GLaDOS?
elif Name_1 == "GLaDOS" and Name_2 == "":
    print("Okay, Look. We both said a lot of things that you're going to regret later. But I think we can put our differences behind us. For science. You monster.")

##Sam's one
elif Name_1 == "sam" or "samantha" and Name_2 == "waterbury":
    print(Name_1.capitalize() + " is gay")

##Lindsey's one
elif Name_1 == "lindsey":
    print("HIIIIIIIII")

##Ray Ray's one
elif Name_1 == "raiedyn" and Name_2 == "toliver":
    print("sam likes you")
##My one
elif Name_1 == "tristan" and Name_2 == "felman"
    print("hey")
##main text/logic for random name
else: 
    if Name_2 == "": 
        print("Hello, " + Name_1.capitalize() + "," + "How are you today?")
    else:
        print("Hello, " + Name_1.capitalize() + " " + Name_2.capitalize() + "," + "How are you today?")
