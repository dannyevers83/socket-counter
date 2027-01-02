# Socket counter

My first own tool, built while learning Python with Harvard's CS50P.

As a BIM MEP engineer I often need to know how many sockets each room has, and
which sockets are missing data. This script reads a socket export (like a
schedule exported from Revit) and reports both.

## What it does

- Counts the sockets per room. Sockets without a room are counted under "No room".
- Finds sockets that need attention: no room, no mounting height, a height that
  isn't a whole number (like `1050 mm`), or a height of 0 or less. A socket at
  0 mm is always a modelling error: floor boxes are a separate family in Revit.
- Shows the element ID with each problem, so you can find it in the model.

## Run it

```
python socket_counter.py sockets.csv
```

Give the CSV file as an argument. Without one, or with a file that doesn't
exist, it stops with a clear message. The sample data in `sockets.csv` is made
up and messy on purpose, just like real model data.

Example output:

```
0.01 Office: 3
0.02 Toilet: 1
0.03 Meeting room: 3
No room: 2
0.04 Kitchen: 4
0.05 Hallway: 1

Problems:
310250: no height
310252: no room
310255: height is not a number: 1050 mm
310256: height must be above 0: -50
310257: no room
310257: no height
```

## Tests

```
pytest test_socket_counter.py
```

Nine tests with pytest, including the edge cases: two problems on one socket,
and the boundary between 0 (not allowed) and 1 (allowed).

## Status

Work in progress. Next: writing the problems to a CSV file. See [TASKS.md](TASKS.md).

Follow along on [dannyevers.xyz](https://dannyevers.xyz/#projects).
