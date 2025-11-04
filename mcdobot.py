import time

print("Welcome to Mcdonald, I am ur ai order assistance!")
time.sleep(1)
order = input("what can i get for you, sir?")
if order.lower() == "burger":
    combo = (input("Certainly! Would u like a combo?")).lower()
    if combo == "yes":
        print("Abosuleetly,We got fries and apple pie, do u want to add those?")
    elif combo == "no":
        print("Thats Ok, we have more options for u to choose")
    else:
        print("Sorry, i dont understand what are u saying")
