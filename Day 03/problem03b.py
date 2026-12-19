# The Elves hand you a map of all of the trees in
# the area (your puzzle input). The map is a grid
# where each position either contains a tree (#)
# or just ground (.). Your job is to count the
# number of times that four trees occur exactly at
# the four corners of a grid-aligned square.
#
# The local afforestation protocols don't actually
# require that the trees be planted in a grid-
# aligned way. The resulting squares might be
# rotated!
#
# Analyze your map of all the trees in the area.
# How many squares does the map contain? Include
# squares at any rotation.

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
   # Read in program
   grid = readFile("input3b.txt")

   count = 0
   # for each side length
   for side in range(1, len(grid)):
      # for each upper-left
      for x1 in range(len(grid) - 1):
         for y1 in range(len(grid) - 1):
            # for each deltaX and deltaY
            for delta in range(side):
               # Determine corner coordinates
               x2 = x1 + (side - delta)
               y2 = y1 + delta
               x3 = x2 - delta
               y3 = y2 + (side - delta)
               x4 = x3 - (side - delta)
               y4 = y3 - delta
               #print((x1, y1), (x2, y2), (x3, y3), (x4, y4))
               # Ensure corners are within bounds
               if (x2 < len(grid)) and (y2 < len(grid)):
                  if (x3 >= 0) and (y3 < len(grid)):
                     if (x4 >= 0) and (y4 < len(grid)):
                        # Check for trees at corners
                        if grid[x1][y1] == "#" and grid[x2][y2] == "#":
                           if grid[x3][y3] == "#" and grid[x4][y4] == "#":
                              count += 1

   # Display resulting count
   print("This map contains " + str(count) + " squares.")
         
      

   
      
