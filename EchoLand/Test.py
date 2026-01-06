class Human:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

human = {
    "Gary": {
        "name": "gary",
        "age": 22,
        "gender": "male"
    }
}

humans = []
for i, data in human.items():
    humans.append(Human(**data))

print(humans[0].name)
