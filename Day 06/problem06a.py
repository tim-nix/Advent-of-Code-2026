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
# To begin, the Elves would like to know the ID of
# the light which is exactly in the middle of the
# grid.
#
# Analyze the wire connections described in the
# instruction manual. What is the ID of the light
# which is exactly in the middle of the grid?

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


# From the source node (and the adjacency list)
# find the shortest path length to the node
# fartherest away.
def get_max_min_distance(source, adj_list):
   # Add adjacent nodes to source and distance to
   # the to_visit list.
   to_visit = [ (a, 1) for a in list(adj_list[source]) ]
   visited = set()
   max_distance = 0
   #print(to_visit)
   # Keep traversing the graph as long as there
   # are nodes to visit.
   while len(to_visit) > 0:
      current_node, current_distance = to_visit.pop(0)
      if (current_node not in visited):
         visited.add(current_node)
         # If the shortest path to this node is
         # the longest seen, then update
         # max_distance.
         if (current_distance > max_distance):
            max_distance = current_distance

         # Add unvisited adjacent nodes to the
         # to_visit list.
         next_hops = [ (a, current_distance + 1) for a in list(adj_list[current_node]) ]
         for next_hop in next_hops:
            if next_hop[0] not in visited:
               to_visit.append(next_hop)
         #print(to_visit)

   # Return the longest, shortest path found.
   return max_distance
         
      

if __name__ == '__main__':
   # Read in instructions and convert to adjacency
   # list.
   connections = readFile("input6b.txt")
   adj_list = generate_adjacency_list(connections)
   #print('Adjacency list constructed.')

   # For each vertex, find the longest, shortest
   # path length.
   vertices = list(adj_list.keys())
   max_min_distances = dict()
   for source in vertices:
      max_min_distances[source] = get_max_min_distance(source, adj_list)
   #print(max_min_distances)

   # Find the shortest, longest, shortest path
   # length and display it (it's the center).
   min_key = min(max_min_distances, key=max_min_distances.get)
   print('The ID of the center light is ' + min_key)

   
