destinations = (
    ("Paris", ("France", "$2000", "Eiffel Tower")),
    ("Tokyo", ("Japan", "$2500", "Shibuya Crossing")),
    ("New York", ("USA", "$1800", "Statue of Liberty")),
    ("Rome", ("Italy", "$1700", "Colosseum"))
)

print("Travel Planner Game")
print("Choose a destination: ")

for i in range(len(destinations)):
    print(i + 1, "-", destinations[i][0])

choice = int(input("\nEnter the number of the city: "))

city, details = destinations[choice - 1]

country, budget, attraction = details

# Display info
print("Travel Details: ")
print("City:", city)
print("Country:", country)
print("Estimated Budget:", budget)
print("Main Attraction:", attraction)