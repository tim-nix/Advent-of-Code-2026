# An Elf hands you a schematic of the workshop
# (your puzzle input). The schematic describes
# different types of rooms; each room type has a
# single-character name and can be deployed any
# number of times in either recursive mode (shown
# first after each room name) or mundane mode
# (shown second after each room name).
#
# A room deployed in recursive mode acts like a
# template which is automatically filled with
# other rooms. The diagram consists of a square
# grid of characters; each character corresponds
# to the name of a type of room to deploy in that
# position.
#
# A room deployed in mundane mode consists of a
# square grid of either walls (#) or empty space
# (.). Every room deployed in mundane mode has a
# single opening along each of its four outer
# walls; these act as doorways through which
# adjacent rooms can be accessed.
#
# Once you have your fully-expanded map, you need
# to find the fewest steps required to get from
# any position in the leftmost column (the front
# door) to any position in the rightmost column
# (the receiving department). 
#
# Start with a recursive deployment of room T,
# perform a total of eight recursive expansions,
# and then deploy every room on your resulting map
# in mundane mode. Then, what is the fewest steps
# required to get from any empty space in the
# leftmost column to any empty space in the
# rightmost column?
from heapq import heappush, heappop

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


# The purpose of this function is to extract the
# recursive and mundane room definitions from the
# input data and store them in separate
# dictionaries indexed by room name.
def extract_maps(map_data):
   recursive = dict()
   mundane = dict()
   r_map = False
   m_map = False
   for line in map_data:
      split = line.split()
      
      if (line == '') and (not r_map) and (not m_map) and (key != ''):
         r_map = True
         new_r = []
      elif (line == '') and (r_map) and (not m_map):
         r_map = False
         m_map = True
         recursive[key] = new_r
         new_m = []
      elif (line == '') and (not r_map) and (m_map):
         m_map = False
         mundane[key] = new_m
         key = ''
      elif (line == '') and (key == ''):
         continue
      elif split[0] == "Room":
         key = split[1][1]
      elif r_map:
         l = list(split[0])
         new_r.append(l)
      elif m_map:
         l = list(split[0])
         new_m.append(l)
      else:
         print("Line not recognized: " + line)

   if m_map:
      mundane[key] = new_m

   return (recursive, mundane)


# The purpose of this function is to identify the
# external doorways of each mundane room and use
# BFS to determine the shortest distances between
# all reachable pairs of doorways.
def find_mundane_shortest_paths(mundane):
   doorways = dict()
   distances = dict()
   for key in mundane:
      doorways[key] = []
      for y in range(len(mundane[key])):
         # West doorway
         if mundane[key][y][0] == '.':
            doorways[key].append((0,y))

         # North doorway
         if mundane[key][0][y] == '.':
            doorways[key].append((y,0))

         # East doorway
         if mundane[key][y][len(mundane[key][y]) - 1] == '.':
            doorways[key].append((len(mundane[key][y]) - 1,y))

         # South doorway
         if mundane[key][len(mundane[key][y]) - 1][y] == '.':
            doorways[key].append((y,len(mundane[key][y]) - 1))

      distances[key] = dict()
      for d1 in doorways[key]:
         for d2 in doorways[key]:
            if (d1 != d2) and ((d1, d2) not in distances[key]):
               shortest = bfs(d1, d2, mundane[key])
               if shortest != None:
                  distances[key][(d1, d2)] = shortest
                  distances[key][(d2, d1)] = shortest

   return distances
      

# The purpose of this function is to use breadth-
# first search to determine the shortest distance
# between two locations in a mundane room. Return
# None if no path exists.
def bfs(start, stop, m_map):
   to_visit = [ (start, 0) ]
   visited = { start }
   while len(to_visit) > 0:
      current, distance = to_visit.pop(0)

      if current == stop:
         return distance
      
      x, y = current
      for dx, dy in [ (0,-1), (0,1), (-1,0), (1,0) ]:
         next_x = x + dx
         next_y = y + dy
         if (next_x >= 0) and (next_x < len(m_map[0])):
            if (next_y >= 0) and (next_y < len(m_map)):
               if (m_map[next_y][next_x] == '.') and ((next_x, next_y) not in visited):
                  to_visit.append(((next_x, next_y), distance + 1))
                  visited.add((next_x, next_y))

   return None


# The purpose of this function is to construct a
# weighted graph of a recursive room by translating
# the doorway coordinates of its constituent rooms
# and connecting adjacent doorways.
def build_graph(r_map, distances, width):
   graph = dict()

   for y in range(len(r_map)):
      for x in range(len(r_map[y])):
         room = r_map[y][x]

         for (d1, d2), distance in distances[room].items():
            p1 = (x * width + d1[0], y * width + d1[1])
            p2 = (x * width + d2[0], y * width + d2[1])

            if p1 not in graph:
               graph[p1] = dict()

            graph[p1][p2] = distance

   for x, y in graph:
      current = (x, y)
      east = (x + 1, y)
      south = (x, y + 1)

      if (x % width == width - 1) and (east in graph):
         graph[current][east] = 1
         graph[east][current] = 1

      if (y % width == width - 1) and (south in graph):
         graph[current][south] = 1
         graph[south][current] = 1

   return graph


# The purpose of this function is to use Dijkstra's
# algorithm to determine the shortest distances
# from a starting vertex to all reachable vertices
# in a weighted graph.
def dijkstra(graph, start):
   to_visit = [(0, start)]
   distances = {start: 0}

   while len(to_visit) > 0:
      distance, current = heappop(to_visit)

      if distance > distances[current]:
         continue

      for neighbor, weight in graph[current].items():
         new_distance = distance + weight

         if new_distance < distances.get(neighbor, float('inf')):
            distances[neighbor] = new_distance
            heappush(to_visit, (new_distance, neighbor))

   return distances


# The purpose of this function is to identify the
# external doorways of an expanded room and
# determine the shortest distances between all
# reachable pairs of doorways using Dijkstra's
# algorithm.
def find_recursive_shortest_paths(graph, width):
   doorways = []
   distances = dict()

   # Identify the external doorways.
   for x, y in graph:
      if x == 0 or x == width - 1 or y == 0 or y == width - 1:
         doorways.append((x, y))

   # Determine distances between external doorways.
   for i in range(len(doorways) - 1):
      d1 = doorways[i]
      shortest = dijkstra(graph, d1)

      for j in range(i + 1, len(doorways)):
         d2 = doorways[j]

         if d2 in shortest:
            distances[(d1, d2)] = shortest[d2]
            distances[(d2, d1)] = shortest[d2]

   return distances


# The purpose of this function is to determine the
# shortest path across the workshop by examining
# the previously calculated distances between
# doorways on the west and east boundaries.
def find_shortest_path(distances, width):
   shortest = float('inf')

   for (d1, d2), distance in distances.items():
      if d1[0] == 0 and d2[0] == width - 1:
         shortest = min(shortest, distance)

   return shortest

   
if __name__ == '__main__':
   # Read in map data.
   map_data = readFile("input12b.txt")

   # Extract the recursive and mundane room definitions.
   recursive, mundane = extract_maps(map_data)

   # Determine the shortest distances between reachable
   # external doorways for each mundane room.
   shortest = find_mundane_shortest_paths(mundane)

   # Determine the initial width of the mundane rooms.
   width = len(mundane['T'])

   # Perform nine successive recursive room expansions.
   for level in range(9):
      expanded = dict()

      # Expand and simplify the graph for each room type.
      for key in recursive:
         # Construct the weighted graph using the room
         # definitions from the previous expansion level.
         graph = build_graph(recursive[key], shortest, width)

         # Determine the width of the expanded rooms.
         expanded_width = width * len(recursive[key])

         # Simplify the graph by retaining only the shortest
         # distances between reachable external doorways.
         expanded[key] = find_recursive_shortest_paths(
            graph, expanded_width
         )

      # Replace the previous doorway distances and room
      # width in preparation for the next expansion.
      shortest = expanded
      width = expanded_width

   # Determine and display the shortest distance from
   # the west boundary to the east boundary of the workshop.
   print(find_shortest_path(shortest['T'], width))
