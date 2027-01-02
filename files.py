notes = (
    "what goes up must come down",
    "maybe confidence is just absence of self doubt",
    "that's all",
)

with open("notes.txt", "w") as f:
    for line in notes:
        f.write(line + "\n")

with open("notes.txt", "r") as f:
    saved = f.read()

print(saved)