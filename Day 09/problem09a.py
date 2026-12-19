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

   # Calculate the estimated print time and
   # display the estimate.
   print('Time to print = ' + str(calc_print_time(mainboard)) + ' microseconds.')
                  
