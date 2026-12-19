# The Elves hand you a map of all of the trees in
# the area (your puzzle input). The map is a grid
# where each position either contains a tree (#)
# or just ground (.). Your job is to count the
# number of times that four trees occur exactly at
# the four corners of a grid-aligned square.
#
# Analyze your map of all the trees in the area.
# How many squares does the map contain?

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
   for side in range(1, len(grid)):
      for x1 in range(len(grid) - 1):
         for y1 in range(len(grid) - 1):
            x2 = x1 + side
            y2 = y1 + side
            if x2 < len(grid) and y2 < len(grid):
               if grid[x1][y1] == "#" and grid[x2][y1] == "#":
                  if grid[x1][y2] == "#" and grid[x2][y2] == "#":
                     count += 1

   print("This map contains " + str(count) + " squares.")
         
      

   
      
