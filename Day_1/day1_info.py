name = str(input("what is your name?"))
age = float(input("what is your age?"))
city = str(input("Which city do you live in ?"))
weight = float(input("what is your weight?"))
height = float(input("What is your height"))
bwi = weight / height ** 2
print(name,"is ", age, "years old, and lives in", city)
print("Your body weight index is", bwi)