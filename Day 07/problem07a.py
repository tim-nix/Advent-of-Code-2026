# An emergency backup shovel can be found by
# following the very convenient emergency backup
# shovel location instructions (your puzzle input)
# that one of the Elves keeps taped to the inside
# of his hat at all times.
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
# What are the coordinates of the SHOVEL?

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


if __name__ == '__main__':
   # Read in locations.
   locations = readFile("input7b.txt")

   coordinates = dict()
   done = False
   # Keep finding coordinates until SHOVEL is found
   while not done:
      # Move unsolved locations here
      new_locations = []

      # Iterate through locations and split it on
      # the spaces.
      for line in locations:
         parts = line.split()

         # If third word is "at" then convert the
         # coordinates (fourth word) and assign.
         if parts[2] == "at":
            coords = parts[3].split(',')
            coordinates[parts[0]] = (int(coords[0]), int(coords[1]))

         # If third word is "between" then can only
         # assign if other two locations are known.
         elif parts[2] == "between":
            if (parts[3] in coordinates) and (parts[5] in coordinates):
               x1,y1 = coordinates[parts[3]]
               x2,y2 = coordinates[parts[5]]
               coordinates[parts[0]] = (((x1 + x2) // 2, (y1 + y2) // 2))
            # Otherwise, wait to assign.
            else:
               new_locations.append(line)

         # Otherwise, must be an offset address
         # from another point.
         else:
            # If other point is known then find
            # offset and calculate location.
            if parts[4] in coordinates:
               x,y = coordinates[parts[4]]
               offset_parts = parts[2].split(',')
               offset = (int(offset_parts[0]), int(offset_parts[1]))
               coordinates[parts[0]] = (x + offset[0], y + offset[1])

            # Otherwise, wait to assign.
            else:
               new_locations.append(line)

      # If "SHOVEL" has been found, then exit.
      if 'SHOVEL' in coordinates:
         done = True
      # Otherwise, make another pass.
      else:
         locations = new_locations

   # Display the coordinates of "SHOVEL"
   print("SHOVEL is located at " + str(coordinates['SHOVEL']))
            
      
   
   
