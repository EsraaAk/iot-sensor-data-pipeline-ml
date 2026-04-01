temperature = int(input("What is the weather tempature today?"))
rain= input("Is it raining today?(Yes/No)").lower()
if temperature < 10:
    print("Don't forget to wear a heavy jacket!!")
elif 10<=temperature<20:
    print("You can wear a light jacket :)")
else:
    print("You don't have to wear a jacket ")

if rain=="yes":
    print("Dont' forget to bring your umbrella")
else:
    print("No need for umbrella")