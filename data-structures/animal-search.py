def find_animal(animals, name):
  
    for animal in animals :
        if animal["name"] == name:
            return animal
    return none
 

animals = [
    {"name": "Lion", "speed": 80},
    {"name": "Cheetah", "speed": 120},
    {"name": "Horse", "speed": 88},
    {"name": "Elephant", "speed": 40}
]

result = find_animal(animals, "Horse")
print(result)

