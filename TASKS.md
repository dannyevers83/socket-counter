# Socket counter: my first own tool

Goal: read a socket export (like a schedule exported from Revit) and report
what's in it, and what's wrong with it.

Data: `sockets.csv`. It's messy on purpose, just like real model data.

## Step 1: count per room (weeks 2 and 6)
Read the CSV with `csv.DictReader` and print how many sockets each room has:

    0.01 Office          3
    0.03 Meeting room    3
    ...

Sockets without a room are counted under "No room".

## Step 2: find problems (weeks 1 and 3)
Print a list of sockets that need attention:
- no room
- no mounting height
- a mounting height that isn't a whole number (like "1050 mm")
- a negative mounting height

Show the element_id for each, so you can find it in the model.

## Step 3: tests (week 5)
Put the checks in functions that return a value (for example
`parse_height(text)`), and write tests for them with pytest in
`test_socket_counter.py`. Think of the edge cases.

## Step 4: command-line argument (week 4)
Run it as `python socket_counter.py sockets.csv` instead of a fixed file name.
Exit with a clear message when the argument is missing or the file doesn't exist.

## Bonus
- Write the problems to `problems.csv` (week 6).
- Accept "1050 mm" as 1050 (week 7: regular expressions).
