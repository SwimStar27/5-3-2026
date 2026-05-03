quiz = (
    ("Capital of France?", "Paris"),
    ("Red Planet?", "Mars"),
    ("5 + 7?", "12")
)

score = 0

for q, a in quiz:
    answer = input(q + " ")

    if answer == a:
        print("Correct!")
        score += 1
print("Score:", score, "out of", len(quiz))