cars = [
    {"Brand": "Toyota", "Year": 2018},
    {"Brand": "Honda", "Year": 2015 },
    {"Brand": "BMW", "Year" : 2020}
]
cars.append({"Brand": "Tesla", "Year": 2022})

for car in cars:
    if car["Brand"] == "Honda":
        cars.remove(car)

for car in cars:
    print(car["Brand"], car["Year"])


