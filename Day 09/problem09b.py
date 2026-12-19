# For a main circuit board something has damaged
# most of the traces! The puzzle input is a sketch
# of the damaged circuit.
#
# The mainboard uses an unusual design; everything
# is aligned to a grid. Each position on the grid
# contains one of the following tiles:
#
#  # is an obstruction; no traces can pass through
#    this tile.
#  . is a damaged trace. A trace clearly was
#    supposed to be here, but you can't tell what
#    shape it needs to be.
#  | is a vertical trace. It connects to the tiles
#    above and below it.
#  - is a horizontal trace. It connects to its
#    left and right.
#  The last four types of tiles are all corner-
#  shaped traces:
#     F connects to the tile below it and the tile
#       to the right.
#     7 connects to the tile below it and the tile
#       to the left.
#     L connects to the tile above it and the tile
#       to the right.
#     J connects to the tile above it and the tile
#       to the left.
#
# Every tile is supposed to be either an
# obstruction or a trace; you just need to figure
# out what the damaged traces are supposed to be.
#
# Traces always seem to connect in exactly two
# directions. (There are no T-shaped junctions,
# for example.)
#
# Each trace requires a different number of micro-
# seconds to print:
#   | takes 2 microseconds to print.
#   - takes 3 microseconds to print.
#   F takes 5 microseconds to print.
#   7 takes 7 microseconds to print.
#   L takes 11 microseconds to print.
#   J takes 13 microseconds to print.
#
# However, these are only the base print times; to
# find the actual print time of a tile, you need
# to multiply the base print time by the tile's
# position factor. The position factor starts at 1
# and goes up by 1 for each tile between this tile
# and the top edge of the board, and it goes up by
# 1000 for each tile between this tile and the
# left edge of the board.
#
# Deduce the shapes of as many damaged traces as
# you can on the soft serve machine's mainboard.
# How many microseconds would it take to print a
# partially-repaired mainboard with as many traces
# as you can deduce?


# I had to get help from LLM for this one.
import sys
sys.setrecursionlimit(25000)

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


# Determine if the position above the (x, y)
# position will connect to the (x, y) position.
# If yes return True, if no return False, and if
# inconclusive (e.g., '.'), then return None.
def flow_from_above(x, y, board):
   if y == 0:
      return False
   elif board[y - 1][x] in ['#', 'L', 'J', '-']:
      return False
   elif board[y - 1][x] in ['|', '7', 'F']:
      return True
   else:
      return None


# Determine if the position below the (x, y)
# position will connect to the (x, y) position.
# If yes return True, if no return False, and if
# inconclusive (e.g., '.'), then return None.
def flow_from_below(x, y, board):
   if y == len(board) - 1:
      return False
   elif board[y + 1][x] in ['#', '7', 'F', '-']:
      return False
   elif board[y + 1][x] in ['|', 'L', 'J']:
      return True
   else:
      return None   



# Determine if the position to the left of the
# (x, y) position will connect to the (x, y)
# position. If yes return True, if no return
# False, and if inconclusive (e.g., '.'), then
# return None.
def flow_from_left(x, y, board):
   if x == 0:
      return False
   elif board[y][x - 1] in ['#', '7', 'J', '|']:
      return False
   elif board[y][x - 1] in ['-', 'L', 'F']:
      return True
   else:
      return None   


# Determine if the position to the right of the
# (x, y) position will connect to the (x, y)
# position. If yes return True, if no return
# False, and if inconclusive (e.g., '.'), then
# return None.
def flow_from_right(x, y, board):
   if x == len(board[0]) - 1:
      return False
   elif board[y][x + 1] in ['#', 'L', 'F', '|']:
      return False
   elif board[y][x + 1] in ['-', '7', 'J']:
      return True
   else:
      return None


def find_root(p, parent):

   while parent[p] != p:
      p = parent[p]

   return p


def build_graph(board, directions, traces):

   # Identify all non-obstruction locations.
   vertices = {
      (x, y)
      for y, row in enumerate(board)
      for x, tile in enumerate(row)
      if tile != '#'
   }

   incident = {p: set() for p in vertices}
   selected = set()
   optional = set()

   for p in vertices:

      x, y = p

      for i, (dx, dy) in enumerate(directions):

         q = (x + dx, y + dy)

         a = None if board[y][x] == '.' \
                  else i in traces[board[y][x]]

         # Reject connections outside the board
         # or into an obstruction.
         if q not in vertices:
            if a is True:
               return None
            continue

         # Avoid processing each edge twice.
         if p > q:
            continue

         tile = board[q[1]][q[0]]

         b = None if tile == '.' \
                  else (i ^ 1) in traces[tile]

         # Reject conflicting existing connections.
         if a is not None and b is not None and a != b:
            return None

         if a is False or b is False:
            continue

         edge = (p, q)

         incident[p].add(edge)
         incident[q].add(edge)

         # Determine whether the edge is required
         # or optional.
         if a is True or b is True:
            selected.add(edge)
         else:
            optional.add(edge)

   return vertices, incident, selected, optional


def build_components(vertices, selected):

   # Initially, each vertex belongs to its
   # own connected component.
   parent = {p: p for p in vertices}
   size = {p: 1 for p in vertices}

   for p, q in selected:

      a = find_root(p, parent)
      b = find_root(q, parent)

      # Both vertices are already connected.
      if a == b:

         # Reject a prematurely closed circuit.
         if size[a] != len(vertices):
            return None

      else:

         # Merge the smaller component into
         # the larger component.
         if size[a] < size[b]:
            a, b = b, a

         parent[b] = a
         size[a] += size[b]

   return parent, size

def propagate_constraints(vertices, incident,
                          selected, optional):

   while True:

      components = build_components(vertices, selected)

      if components is None:
         return None

      parent, size = components

      include = set()
      exclude = set()

      # Eliminate connections that would
      # prematurely close a circuit.
      for p, q in optional:

         a = find_root(p, parent)
         b = find_root(q, parent)

         if a == b and size[a] < len(vertices):
            exclude.add((p, q))

      # Determine how many additional connections
      # each vertex requires.
      for p in vertices:

         needed = 2 - len(incident[p] & selected)
         available = incident[p] & optional

         # Too many or too few possible connections.
         if needed < 0 or needed > len(available):
            return None

         # No additional connections are needed.
         if needed == 0:
            exclude.update(available)

         # All remaining connections are required.
         elif needed == len(available):
            include.update(available)

      # Reject contradictory requirements.
      if include & exclude:
         return None

      # Stop if no further deductions can be made.
      if not include and not exclude:
         return parent, size

      # Apply newly established constraints.
      selected.update(include)
      optional.difference_update(include | exclude)


def all_reachable(vertices, incident,
                  selected, optional):

   if not vertices:
      return False

   seen = {next(iter(vertices))}
   stack = list(seen)

   allowed = selected | optional

   while stack:

      p = stack.pop()

      for edge in incident[p] & allowed:

         a, b = edge
         q = b if a == p else a

         if q not in seen:
            seen.add(q)
            stack.append(q)

   return seen == vertices


def dfs(vertices, incident, selected, optional):

   # Deduce as many connections as possible.
   components = propagate_constraints(
      vertices, incident, selected, optional
   )

   if components is None:
      return None

   parent, size = components

   # Determine whether the circuit is complete.
   if not optional:

      p = next(iter(vertices))

      if size[find_root(p, parent)] == len(vertices):
         return selected

      return None

   # Reject configurations where portions of
   # the board have become unreachable.
   if not all_reachable(vertices, incident,
                        selected, optional):
      return None

   # Select the most constrained unresolved vertex.
   p = min(
      (p for p in vertices if incident[p] & optional),
      key=lambda p: len(incident[p] & optional)
   )

   # Select one of its optional edges.
   edge = next(iter(incident[p] & optional))

   # Recursively explore including the edge.
   result = dfs(vertices, incident,
                selected | {edge},
                optional - {edge})

   if result is not None:
      return result

   # Recursively explore excluding the edge.
   return dfs(vertices, incident,
              selected.copy(),
              optional - {edge})


def apply_solution(board, vertices, solution,
                   directions, traces):

   # Reverse lookup for determining trace shapes.
   shapes = {
      ends: trace for trace, ends in traces.items()
   }

   for x, y in vertices:

      if board[y][x] == '.':

         p = (x, y)

         ends = tuple(
            i for i, (dx, dy) in enumerate(directions)
            if tuple(sorted((p, (x + dx, y + dy))))
               in solution
         )

         board[y][x] = shapes[ends]


def complete_circuit(board):

   # Directions: above, below, left, right.
   directions = (
      (0, -1),
      (0, 1),
      (-1, 0),
      (1, 0)
   )

   traces = {
      '|': (0, 1),
      '-': (2, 3),
      'F': (1, 3),
      '7': (1, 2),
      'L': (0, 3),
      'J': (0, 2)
   }

   # Construct the graph representation.
   graph = build_graph(board, directions, traces)

   if graph is None:
      return False

   vertices, incident, selected, optional = graph

   if not vertices:
      return False

   # Search for a valid circuit.
   solution = dfs(vertices, incident,
                  selected, optional)

   if solution is None:
      return False

   # Update the circuit board.
   apply_solution(board, vertices, solution,
                  directions, traces)

   return True


def calc_print_time(board):
   times = { '|' : 2, '-' : 3, 'F' : 5, '7' : 7, 'L' : 11, 'J' : 13, '.' : 0, '#': 0 }
   time = 0
   for y in range(len(board)):
      for x in range(len(board[0])):
         time += times[board[y][x]] * (1 + y + (x * 1000))

   return time

   
if __name__ == '__main__':
   # Read in mainboard sketch.
   board_sketch = readFile("input9b.txt")

   # Convert it to a list of characters
   mainboard = [ list(l) for l in board_sketch ]

   # Keep iterating and making corrections to the
   # board as long as corrections can be made.
   done = False
   while not done:
      done = True
      # Iterate through each trace on the board.
      for y in range(len(mainboard)):
         for x in range(len(mainboard[0])):
            # Chack adjacent locations for connect
            # capability.
            connect = []
            connect.append(flow_from_above(x, y, mainboard))
            connect.append(flow_from_below(x, y, mainboard))
            connect.append(flow_from_left(x, y, mainboard))
            connect.append(flow_from_right(x, y, mainboard))

            # If current trace is '.', then
            # determine if it can be replaced. 
            if mainboard[y][x] == '.':
               # Above and below
               if connect[0] == True and connect[1] == True and connect[2] != True and connect[3] != True:
                  done = False
                  mainboard[y][x] = '|'
               elif connect[0] != False and connect[1] != False and connect[2] == False and connect[3] == False:
                  done = False
                  mainboard[y][x] = '|'

               # Left and right
               elif connect[0] != True and connect[1] != True and connect[2] == True and connect[3] == True:
                  done = False
                  mainboard[y][x] = '-'
               elif connect[0] == False and connect[1] == False and connect[2] != False and connect[3] != False:
                  done = False
                  mainboard[y][x] = '-'

               # Below and right
               elif connect[0] != True and connect[1] == True and connect[2] != True and connect[3] == True:
                  done = False
                  mainboard[y][x] = 'F'
               elif connect[0] == False and connect[1] != False and connect[2] == False and connect[3] != False:
                  done = False
                  mainboard[y][x] = 'F'

               # Below and left
               elif connect[0] != True and connect[1] == True and connect[2] == True and connect[3] != True:
                  done = False
                  mainboard[y][x] = '7'
               elif connect[0] == False and connect[1] != False and connect[2] != False and connect[3] == False:
                  done = False
                  mainboard[y][x] = '7'

               # Above and right
               elif connect[0] == True and connect[1] != True and connect[2] != True and connect[3] == True:
                  done = False
                  mainboard[y][x] = 'L'
               elif connect[0] != False and connect[1] == False and connect[2] == False and connect[3] != False:
                  done = False
                  mainboard[y][x] = 'L'

               # Above and left
               elif connect[0] == True and connect[1] != True and connect[2] == True and connect[3] != True:
                  done = False
                  mainboard[y][x] = 'J'
               elif connect[0] != False and connect[1] == False and connect[2] != False and connect[3] == False:
                  done = False
                  mainboard[y][x] = 'J'

   if complete_circuit(mainboard):
      print('Circuit successfully repaired.')
   else:
      print('Unable to complete circuit.')

   # Calculate the estimated print time and
   # display the estimate.
   print('Time to print = ' + str(calc_print_time(mainboard)) + ' microseconds.')
                  
