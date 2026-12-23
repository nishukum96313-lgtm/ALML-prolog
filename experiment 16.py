network = {
    "Dog": ["Animal"],
    "Cat": ["Animal"],
    "Animal": ["Living Thing"],
    "Dog": ["Animal", "Barks"]
}

for key, value in network.items():
    print(key, "->", value)

x = input("Enter concept: ")
print("Related:", network.get(x, "Not found"))
