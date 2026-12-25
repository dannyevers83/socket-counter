# Socket counter

My first own tool, built while learning Python with Harvard's CS50P.

As a BIM MEP engineer I often need to know how many sockets each room has, and
which sockets are missing data. This script reads a socket export (like a
schedule exported from Revit) and reports both.

## What it does

- Counts the sockets per room. Sockets without a room are counted under "No room".
- Finds sockets that need attention: no room, no mounting height, a height that
  isn't a whole number (like `1050 mm`), or a negative height.
- Shows the element ID with each problem, so you can find it in the model.

## Run it

```
python socket_counter.py
```

It reads `sockets.csv` from the same folder. The sample data is made up and
messy on purpose, just like real model data.

Example output:

```
0.01 Office: 3
0.02 Toilet: 1
0.03 Meeting room: 3
No room: 2
0.04 Kitchen: 4
0.05 Hallway: 1

problems:
310250: no height
310252: no room
310255: height is not a number: 1050 mm
310256: height is negative
310257: no room
310257: no height
```

## Status

Work in progress. Next: tests with pytest, a command-line argument for the file
name, and writing the problems to a CSV file. See [TASKS.md](TASKS.md).

Follow along on [dannyevers.xyz](https://dannyevers.xyz/#projects).
