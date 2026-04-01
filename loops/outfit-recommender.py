def outfit(x, y):
    if x < 15:
        if y == "yes":
            return("Wear a coat! The weather is cold! and do not forget to take your umbrella!")
        else:
            return("Wear a coat! The weather is cold! and you can go out without your umbrella")
        
    elif 15 <= x < 20:
        if y == "yes":
            return("You can wear alight jacket and do not forget to take your umbrella!")
        else:
            return("You can wear alight jacket and you can go out without your umbrella")
        
    elif 20 <= x < 25:
        if y == "yes":
            return("You can go out without any outwear and do not forget to take your umbrella!")
        else:
            return("You can go out without any outwear and you can go out without your umbrella")
        
    else:
        if y == "yes":
            return("The weather is so hot, do not forget to wear a hat and do not forget to take your umbrella!")
        else:
            return("The weather is so hot, do not forget to wear a hat and you can go out without your umbrella")



answer = ""
while answer != "yes":
    answer = input("Do you want to check the weather? (yes/no)").lower()
    T = int(input("What is the weather's temperature?"))
    R = input("Is it raining").lower()
    print(outfit(T, R))

