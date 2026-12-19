# The Elves have a complete map of the region
# managed by each group of robots (your puzzle
# input). Regions are separated by blank lines;
# each region consists of paths (.), crystals (#),
# robots (@), and shelters (S). (Robots are shown
# in their starting position; each robot starts on
# a path tile.)
#
# Unfortunately, transmitting the instruction
# sequences to individual robots would generate
# too much interference and risk destabilizing the
# time crystals. In broadcast mode, you can only
# send an instruction to all robots in a group.
# So, if you send a group an instruction to move
# right, every robot in the group will move right
# if it is able to do so (and will otherwise do
# nothing).
#
# For each group, you need to find the minimum
# number of instructions required so that every
# robot is in a shelter at the same time. Robots
# don't all need to enter the shelter at the same
# time; robots can wait in shelters while other
# robots in the group finish their journey.
# However, robots still follow instructions while
# in a shelter; if a robot is in a shelter but
# receives an instruction it can follow, it will
# leave the shelter, and will need to be
# instructed to return to it.
#
# Due to issues with signal interference, the
# Elves need to know what you get if you multiply
# together the minimum instructions required for
# each region. 
#
# Using broadcast mode, for each region, determine
# the minimum number of instructions required to
# move every robot in that region into its own
# shelter. What do you get if you multiply these
# values together?
import heapq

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
# the robot (start) to the shelter location 'S'.
def bfs(start, region):
   to_visit = [ (start, 0) ]
   visited = set()
   while len(to_visit) > 0:
      location, distance = to_visit.pop(0)
      x, y = location
      visited.add(location)
      if region[y][x] == 'S':
         return distance
      else:
         for dx, dy in [ (0,-1), (0,1), (-1,0), (1,0) ]:
            if (region[y + dy][x + dx] in ['.', 'S', '@']) and ((x + dx, y + dy) not in visited):
               to_visit.append(((x + dx, y + dy), distance + 1))

               
# This function performs an A* search of the
# region (map) from the starting location of all
# robots (start) on the map to the locations of
# the robot's shelters (stop).  In this bfs, all
# robots are moved each direction (unless they are
# blocked by a wall). Search progresses until all
# robots are parked in their corresponding shelter.
# The dictionary of distances from map locations
# to shelter is used to calculate the heuristic
# for each legal next move.
def a_star(start, stop, distances, region):
   to_visit = []
   h = max(distances[pos] for pos in start)
   heapq.heappush(to_visit, (h, 0, start))
   visited = { start: 0 }
   while len(to_visit) > 0:
      f, distance, location = heapq.heappop(to_visit)
      if distance > visited[location]:
         continue
      if location == stop:
         return distance
      else:
         for dx, dy in [ (0,-1), (0,1), (-1,0), (1,0) ]:
            next_move = []
            for x, y in location:
               if region[y + dy][x + dx] in ['.', 'S', '@']:
                  next_move.append((x + dx, y + dy))
               else:
                  next_move.append((x, y))
            next_move = tuple(next_move)
            if (next_move not in visited) or (distance + 1 < visited[next_move]):
               visited[next_move] = distance + 1
               h = max(distances[pos] for pos in next_move)
               heapq.heappush(to_visit, (distance + 1 + h, distance + 1, next_move))

   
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

   # Find robot and shelter locations and create a
   # list of dictionaries; a dictionary for each
   # map containing the distances from each non-
   # crystal location to the nearest reachable
   # shelter.
   robots = []
   shelters = []
   distances = []
   for i in range(len(map_list)):
      curr_robots = []
      curr_shelters = []
      distances.append(dict())
      for y in range(len(map_list[i])):
         for x in range(len(map_list[i][y])):
            if map_list[i][y][x] == '@':
               curr_robots.append((x, y))
            elif map_list[i][y][x] == 'S':
               curr_shelters.append((x, y))
            if map_list[i][y][x] in ['.', 'S', '@']:
               distances[i][(x, y)] = bfs((x, y), map_list[i])

      robots.append(tuple(curr_robots))
      shelters.append(tuple(curr_shelters))
   
   # For each set of robots and their corresponding
   # shelters for a given map, conduct A* to find
   # the length of the shortest path. Store the
   # shortest-path distances in a list.
   shortest = []
   for i in range(len(map_list)):
      shortest.append(a_star(robots[i], shelters[i], distances[i], map_list[i]))
      print(shortest)

   # Calculate and display the product of the
   # distances.
   product = 1
   for n in shortest:
      product *= n
      
   print(product)
      

   
         
   
