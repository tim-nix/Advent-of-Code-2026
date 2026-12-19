# The Elves have a complete map of the region
# managed by each group of robots (your puzzle
# input). Regions are separated by blank lines;
# each region consists of paths (.), crystals (#),
# robots (@), and shelters (S). (Robots are shown
# in their starting position; each robot starts on
# a path tile.)
#
# As many times as you need to, you can send any
# single robot an instruction to move up, down,
# left, or right. For each region, you need to
# determine the fewest instructions required to
# move all robots onto a shelter. Robots may only
# occupy paths or shelters; they will never move
# onto crystals, as doing so would disrupt them.
# Two robots may not simultaneously occupy the
# same path or shelter.
#
# Due to issues with signal interference, the
# Elves need to know what you get if you multiply
# together the minimum instructions required for
# each region. 
#
# For each region, determine the minimum number of
# instructions required to move every robot in
# that region into its own shelter. What do you
# get if you multiply these values together?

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


# This function performs a breadth-first search of
# the region (map) from the starting location of
# the robot (start) to the location of the robot's
# shelter (stop).
def bfs(start, stop, region):
   to_visit = [ (start, 0) ]
   visited = set()
   while len(to_visit) > 0:
      location, distance = to_visit.pop(0)
      x, y = location
      visited.add(location)
      if location == stop:
         return distance
      else:
         for dx, dy in [ (0,-1), (0,1), (-1,0), (1,0) ]:
            if (region[y + dy][x + dx] in ['.', 'S']) and ((x + dx, y + dy) not in visited):
               to_visit.append(((x + dx, y + dy), distance + 1))

   
if __name__ == '__main__':
   # Read in maps.
   maps = readFile("input10b.txt")

   # Split up the different maps. The original
   # boundaries are denoted by an empty line.
   # Also, split up lines of the map into a list
   # of characters.
   map_list = []
   curr_map = []
   for l in maps:
      if l == '':
         map_list.append(curr_map)
         curr_map = []
      else:
         curr_map.append(list(l))
   map_list.append(curr_map)

   # Find robot and shelter locations.
   robots = []
   shelters = []
   for curr_map in map_list:
      curr_robots = []
      curr_shelters = []
      for y in range(len(curr_map)):
         for x in range(len(curr_map[y])):
            if curr_map[y][x] == '@':
               curr_robots.append((x, y))
            elif curr_map[y][x] == 'S':
               curr_shelters.append((x, y))

      robots.append(curr_robots)
      shelters.append(curr_shelters)

   # For each robot and shelter pair, conduct bfs
   # to find the length of the shortest path.
   # Store the sum of the distances on the same
   # map.
   shortest = []
   for i in range(len(map_list)):
      distance = 0
      for j in range(len(robots[i])):
         distance += bfs(robots[i][j], shelters[i][j], map_list[i])
      shortest.append(distance)

   # Calculate and display the product of the
   # distance sums of each map.
   product = 1
   for n in shortest:
      product *= n
      
   print(product)
      

   
         
   
