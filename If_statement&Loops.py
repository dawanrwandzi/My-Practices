# Chapter 5 - conditional statements and loops
# 1- conditional statements (if, elif, else)
score = 100  # IF statement
if score >= 90:
    print("A")

score = 80  # IF-ELSE statement
if score >= 90:
    print("A")
else:
    print("B")

score = 70  # IF-ELIF-ELSE statement
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")

score = 65  # IF-ELIF-ELSE statement with multiple conditions
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

score = 95  # Nested IF statement    
submitted_project = True

if score >= 90:
        if submitted_project:
            print("A+")
        else:
            print("A")  
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

# match case
country = "United States"
match country:
    case "United States":
        print("US")
    case "United Kingdom":
        print("Uk")
    case "India":
        print("IN")
    case _:
        print("Unknown Country")