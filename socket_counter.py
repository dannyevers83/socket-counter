import csv

sockets = []

with open("sockets.csv") as file:
    for row in csv.DictReader(file):
        sockets.append(row)

counts = {}
for socket in sockets:
    room_number = socket["room_number"]
    room_name = socket["room_name"]

    if room_number == "":
        room = "No room"
    else:
        room = f"{room_number} {room_name}"

    counts[room] = counts.get(room, 0) + 1

for room, count in counts.items():
    print(f"{room}: {count}")

problems = []

for socket in sockets:
    element_id = socket["element_id"]
    text = socket["elevation_mm"]

    if socket["room_number"] == "":
        problems.append(f"{element_id}: no room")

    if text == "":
        problems.append(f"{element_id}: no height")
    else:
        try:
            height = int(text)
        except ValueError:
            problems.append(f"{element_id}: height is not a number: {text}")
        else:
            if height < 0:
                problems.append(f"{element_id}: height is negative: {height}")

print()
print("Problems:")
for problem in problems:
    print(problem)