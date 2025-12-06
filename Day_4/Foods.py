Food=[]
while len(Food)<3:
 F=input("What is your top 3 food?")
 Food.append(F)

print(Food)
print("Your favorite food is", Food[0])
# | Method             | What it does       |
#| ------------------ | ------------------ |
#| `.append(item)`    | adds to the end    |
#| `.remove(item)`    | removes by value   |
#| `.pop(index)`      | removes by index   |
#| `.insert(i, item)` | adds at a position |

