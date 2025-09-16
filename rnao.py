name = input("What is your name?")

while True:
    age = input("How old are you?")
    try:
        
        age_float = float(age)
        age_int = int(age_float)
        break
    
    except ValueError:
        print("Please enter a valid number")
        
print(f"Hello,{name}. You are {age_int} years old.")

# Conditional Structures

if age_int < 50:
    print(f"{name}, your still in your prime, my g")
else:
    print(f"{name}, Enjoy your last couple decades")

#--------------------------------------------

while True:
    score = input (f"Please enter the grade score {name} has been awarded: ")
    try:
        score_float = float(score)
        break
    except ValueError:
        print("Please enter a valid number")

if score_float >= 70.0:
    print (f"{name}, has earned a Distinction! Congratulations!|")
elif score_float >= 60.0 or score_float <= 69.9:
    print (f"'{name}, has earned a Merit")
elif score_float >= 40.0 or score_float <= 59.9:
    print (f"{name}, has earned a Pass")
else:
    print (f"{name}, has earned a fail, and will need to resit in the Summer!")
