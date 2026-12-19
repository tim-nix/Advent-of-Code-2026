# The barrel of quantum uncertainty was buried
# under a giant X that can be found by following
# the very convenient emergency backup shovel
# location instructions (your puzzle input) that
# one of the Elves keeps taped to the inside of
# his hat at all times.
#
# The location instructions describe a set of 2D
# locations, each named by a unique sequence of
# capital letters. The locations are described in
# the following ways:
#
# 'X is at 123,456' means that location X is at
# coordinates 123,456.
# 'Y is -2,+8 from X' means that location Y's
# coordinates can be found by starting at
# location X and then going -2,+8 from there.
# 'Z is between X and Y' means that location Z
# is exactly halfway between locations X and Y.
#
# What are the coordinates of X?

# I had to get help from LLM for this one.
from z3 import Solver, Real, sat, unsat, Or

# Read in the data file and store the results as
# a list of strings in which each string stores 
# the contents of a line of data file text.
def readFile(filename):
   lines = []
   try:
      with open(filename, "r") as file:
            return [line.replace('\n', '') for line in file]
            
   except FileNotFoundError:
      print("Error: File not found!")
   except:
      print("Error: Can't read from file!")


# Return the symbolic coordinates for a location.
# Create them if they do not already exist.
def getLocation(name, coordinates):
   if name not in coordinates:
      coordinates[name] = (Real(name + "_x"),
                           Real(name + "_y"))

   return coordinates[name]


if __name__ == '__main__':
   # Read in locations.
   locations = readFile("input7b.txt")

   coordinates = dict()
   solver = Solver()

   # Process each location instruction.
   for line in locations:
      parts = line.split()

      x, y = getLocation(parts[0], coordinates)

      # Case 1: Absolute coordinates.
      if parts[2] == "at":
         cx, cy = map(int, parts[3].split(','))

         solver.add(x == cx)
         solver.add(y == cy)

      # Case 2: Midpoint between two locations.
      elif parts[2] == "between":
         x1, y1 = getLocation(parts[3], coordinates)
         x2, y2 = getLocation(parts[5], coordinates)

         solver.add(2 * x == x1 + x2)
         solver.add(2 * y == y1 + y2)

      # Case 3: Relative coordinates.
      else:
         x1, y1 = getLocation(parts[4], coordinates)
         dx, dy = map(int, parts[2].split(','))

         solver.add(x == x1 + dx)
         solver.add(y == y1 + dy)

   # Solve the system of equations.
   if solver.check() == sat:
      model = solver.model()

      x, y = coordinates['X']

      cx = model.eval(x)
      cy = model.eval(y)

      print(f"X is located at ({cx}, {cy})")

      # Verify that the solution for X is unique.
      solver.push()
      solver.add(Or(x != cx, y != cy))

      result = solver.check()

      if result == unsat:
         print("The coordinates of X are unique.")
      elif result == sat:
         print("Other coordinates for X are possible.")
      else:
         print("Uniqueness could not be determined.")

      solver.pop()

   else:
      print("No satisfying model was obtained.")
