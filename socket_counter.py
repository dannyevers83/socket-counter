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
    
    