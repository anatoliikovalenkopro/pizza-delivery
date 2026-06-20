print("Welcome to Python Pizza Deliveries!")

size = input("What size pizza do you want? S, M, or L: ").lower()
if size == "s":
    bill = 15
elif size == "m":
    bill = 20
elif size == "l":
    bill = 25
else:
    print("You need to choose")

print(f"Your current bill is ${bill}$")


pepperoni = input("Do you want pepperoni on your pizza? Y or N: ").lower()
if size == "s" and pepperoni == "y":
    bill += 2
elif size == "m" and pepperoni == "y":
    bill += 3
elif size == "l" and pepperoni == "y":
    bill += 3
elif pepperoni == "n":
    bill += 0

print(f"Your current bill is ${bill}$")

extra_cheese = input("Do you want extra cheese? Y or N: ").lower()
if extra_cheese == "y":
    bill += 1

print(f"Your final bill is ${bill}$")