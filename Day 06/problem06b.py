# The lighting system is currently all tangled up,
# and the Elves are having trouble untangling it.
# Fortunately, it comes with an instruction manual
# (your puzzle input) which describes which lights
# are connected to which other lights.
#
# Each line of text contains the ID of a light, a
# dash, and then a comma-separated list of other
# light IDs that the first light is connected to.
# So, the line 7-8 means "light 7 is connected to
# light 8", while the line 5-7,6,2 means "light 5
# is connected to light 7, light 6, and light 2"
# (but says nothing about whether lights 7, 6, or
# 2 are connected with each other). Connections
# aren't directional; 1-2 means the same thing as
# 2-1.
#
# The lighting system also comes with a method
# that can be used to set up the grid in exactly
# the correct orientation by putting the lights
# with IDs 1, 2, and 3 at specific coordinates:
#
# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
#
# Once the lighting system is correctly posi-
# tioned, what are the coordinates of the light
# with ID 2026?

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


# From the puzzle input, construct an adjacency
# matrix as a dictionary of sets with the vertices
# as the dictionary keys.
def generate_adjacency_list(connections):
   adj_list = dict()
   # Iterate through the lines of puzzle input.
   for line in connections:
      # Split on the '-' to get the first node.
      line_split = line.split('-')
      node1 = line_split[0]
      # Split on the ',' to get the other nodes.
      nodes = line_split[1].split(',')
      if node1 not in adj_list:
         adj_list[node1] = set()
      # Add each connection to the adjacency list.
      for node2 in nodes:
         if node2 not in adj_list:
            adj_list[node2] = set()

         # Add connection both ways.
         adj_list[node1].add(node2)
         adj_list[node2].add(node1)

   # Return the adjacency list.
   return adj_list


def get_min_distance(source, sink, adj_list):
   # Add adjacent nodes to source and distance to
   # the to_visit list.
   to_visit = [ (a, 1) for a in list(adj_list[source]) ]
   visited = set()
   
   # Keep traversing the graph as long as there
   # are nodes to visit.
   while len(to_visit) > 0:
      current_node, current_distance = to_visit.pop(0)
      if current_node == sink:
         return current_distance
      elif (current_node not in visited):
         visited.add(current_node)

         # Add unvisited adjacent nodes to the
         # to_visit list.
         next_hops = [ (a, current_distance + 1) for a in list(adj_list[current_node]) ]
         for next_hop in next_hops:
            if next_hop[0] not in visited:
               to_visit.append(next_hop)


# Convert the point (x, y) based on the transform
# parameters:
# swap: x, y --> y, x
# sx: flip sign of x
# sy: flip sign of y 
def transform(point, swap, sx, sy):
    x, y = point

    if swap:
        x, y = y, x

    return (sx * x, sy * y)
   

if __name__ == '__main__':
   # Read in instructions and convert to adjacency
   # list.
   connections = readFile("input6b.txt")
   adj_list = generate_adjacency_list(connections)

   # Determine number of lights per side
   n = int(len(adj_list) ** 0.5)

   # Corners have exactly two neighbors.
   vertices = list(adj_list.keys())
   corners = [ v for v in vertices if len(adj_list[v]) == 2 ]

   # Get two adjacent corners (0, 0) and (0, s)
   corner0 = corners[0]
   if get_min_distance(corners[0], corners[1], adj_list) == n - 1:
      corner1 = corners[1]
   else:
      corner1 = corners[2]

   # Define the absolute coordinates
   absolute = {
      '1': (47, 30),
      '2': (29, 59),
      '3': (56, 35)
   }

   # Get the relative coordinates
   relative = dict()
   for sink in [ '1', '2', '3', '2026' ]:
      d1 = get_min_distance(corner0, sink, adj_list)
      d2 = get_min_distance(corner1, sink, adj_list)
      x = (d1 - d2 + (n - 1)) // 2
      y = d1 - x
      relative[sink] = (x, y)

   # Evaluate all eight orientations and identify
   # the one consistent with the three reference
   # lights
   for swap in (False, True):
      for sx in (1, -1):
         for sy in (1, -1):

            # Calculate the coordinates after
            # applying a rotaion and/or reflection
            transformed = { k: transform(v, swap, sx, sy) for k, v in relative.items() }

            # Calculate the translation vector
            tx = absolute['1'][0] - transformed['1'][0]
            ty = absolute['1'][1] - transformed['1'][1]

            # Calculate the coordinates after
            # applying the positional offset to
            # the transformed coordinates
            translated = { k: (v[0] + tx, v[1] + ty) for k, v in transformed.items() }

            # If the translated coordinates match
            # the absolute coordinates, then print
            # the coordinates for '2026'
            if all(translated[k] == absolute[k] for k in absolute):
               print(translated['2026'])
