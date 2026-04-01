cars = [
    {"Brand": "Toyota", "Year": 2018},
    {"Brand": "Honda", "Year": 2015},
    {"Brand": "BMW", "Year": 2020},
    {"Brand": "Ford", "Year": 2010}
]
for car in cars:
    if car["Year"]<2018:
        cars.remove(car)
for car in cars:
 print(car["Brand"], car["Year"])