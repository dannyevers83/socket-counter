import csv
import sys

def main():
    if len(sys.argv) == 2:
        try:
            sockets = read_sockets(sys.argv[1])
        except FileNotFoundError:
            sys.exit(f"File not found: {sys.argv[1]}")
    else:
        sys.exit("Usage: python socket_counter.py FILE.csv")

    counts = count_per_room(sockets)
    for room, count in counts.items():
        print(f"{room}: {count}")

    print()
    print("Problems:")
    for problem in find_problems(sockets):
        print(problem)

def read_sockets(filename):
    sockets = []

    with open(filename) as file:
        for row in csv.DictReader(file):
            sockets.append(row)

    return sockets

def count_per_room(sockets):
    counts = {}
    for socket in sockets:
        room_number = socket["room_number"]
        room_name = socket["room_name"]

        if room_number == "":
            room = "No room"
        else:
            room = f"{room_number} {room_name}"

        counts[room] = counts.get(room, 0) + 1
    return counts

def find_problems(sockets):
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
                if height <= 0:
                    problems.append(f"{element_id}: height must be above 0: {height}")
    return problems

if __name__ == "__main__":
    main()
