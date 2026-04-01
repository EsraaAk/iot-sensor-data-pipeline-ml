students = [
    {"name": "Ali", "Grade": 92},
    {"name": "Zara", "Grade": 85},
    {"name": "John", "Grade": 75}
]
for item in students:
    if item["Grade"] >= 80:
        print(item["name"],item["Grade"])
    
    