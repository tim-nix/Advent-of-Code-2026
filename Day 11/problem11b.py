# The warehouse logistics software (your puzzle
# input) runs on a computer that has only a single
# register called the accumulator, or acc for
# short. The software is written in a simple but
# unusual assembly language which only has two
# instructions:
#
#   acc = acc + X takes the current value of the
#   accumulator, adds X to it, and stores the
#   result back into the accumulator.
#
#   acc = X - acc takes the value X, subtracts the
#   value of the accumulator from it, and stores
#   the result into the accumulator.
#
# Optionally, any instruction can be modified by a
# single conditional expression which appears
# after the instruction. This condition can be in
# one of two forms:
#
#   ... if acc < Y means the instruction is only
#   run if the accumulator's value is less than Y.
#
#   ... if acc > Y means the instruction is only
#   run if the accumulator's value is greater than
#   Y.
#
# What location ID does the logistics software
# report for item number 2026?

# Rather than taking an item number and returning
# its location ID, the logistics software actually
# takes a location ID and returns the item number
# of the item stored there.
#
# Location IDs are integers, but are otherwise
# unconstrained; they can even be negative! You
# need to figure out every location ID which
# produces the item number of the hard copy, 2026.
#
# How many location IDs produce item number 2026?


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


# This function handles the arithmetic operation
# for an instruction. The operation can be either
# addition or subtraction, and the acc register
# can be either the first or second operand. The
# resulting value of acc is returned.
def handle_op(acc, i):
   if (i[2] == 'acc') and (i[3] == '+'):
      return acc + int(i[4])
   elif (i[2] == 'acc') and (i[3] == '-'):
      return acc - int(i[4])
   elif (i[4] == 'acc') and (i[3] == '+'):
      return acc + int(i[2])
   elif (i[4] == 'acc') and (i[3] == '-'):
      return int(i[2]) - acc
   else:
      print('Unknown operator: ' + i[3])
      

# This function reverses the arithmetic operation
# for an instruction. Given the resulting value of
# acc, the function determines and returns the
# original value of acc prior to execution of the
# instruction.
def reverse_op(acc, i):
   if (i[2] == 'acc') and (i[3] == '+'):
      return acc - int(i[4])
   elif (i[2] == 'acc') and (i[3] == '-'):
      return acc + int(i[4])
   elif (i[4] == 'acc') and (i[3] == '+'):
      return acc - int(i[2])
   elif (i[4] == 'acc') and (i[3] == '-'):
      return int(i[2]) - acc
   else:
      print('Unknown operator: ' + i[3])
      

# This function determines the lower and upper
# bounds of possible acc values prior to execution
# of each instruction. Starting with the target
# value, the instructions are processed in reverse
# order. Conditional instructions are assumed to
# have been either executed or skipped. The
# resulting bounds may include invalid acc values
# but are guaranteed to contain all valid values.
# The bounds are returned in instruction order.
def find_bounds(instructions, target):
   bounds = [(target, target)]

   for i in reversed(instructions):
      lo, hi = bounds[-1]

      # Reverse the arithmetic operation.
      a, b = sorted((reverse_op(lo, i),
                     reverse_op(hi, i)))

      # Account for the possibility that a
      # conditional instruction was skipped.
      if len(i) == 9:
         a = min(a, lo)
         b = max(b, hi)

      bounds.append((a, b))

   bounds.reverse()
   return bounds


# This recursive function counts the number of
# possible acc values within a given interval
# that ultimately produce the target value. The
# interval is restricted to the previously
# calculated bounds for the current instruction.
# If the instruction is conditional, the interval
# is split into two intervals representing the
# execution and non-execution of the instruction.
# Each valid interval is processed recursively.
# Memoization is used to store the results of
# previously processed intervals, thereby avoiding
# redundant recursive calls. The total number of
# successful acc values is returned.
def count_locations(j, lo, hi, instructions, bounds, memo):
   # Restrict the interval to known bounds.
   L, H = bounds[j]
   lo = max(lo, L)
   hi = min(hi, H)

   # Base case: empty interval.
   if lo > hi:
      return 0

   # Base case: successfully reached the end.
   if j == len(instructions):
      return 1

   # Check for a previously solved subproblem.
   key = (j, lo, hi)

   if key in memo:
      return memo[key]

   i = instructions[j]

   # Unconditional instruction.
   if len(i) == 5:
      a, b = sorted((handle_op(lo, i),
                     handle_op(hi, i)))

      total = count_locations(j+1, a, b,
                              instructions, bounds, memo)

   # Conditional instruction.
   else:
      t = int(i[8])

      # Split into executed (a, b) and
      # skipped (c, d) intervals.
      if i[7] == '<':
         a, b = lo, min(hi, t-1)
         c, d = max(lo, t), hi

      elif i[7] == '>':
         a, b = max(lo, t+1), hi
         c, d = lo, min(hi, t)

      # Follow the skipped branch.
      total = count_locations(j+1, c, d,
                              instructions, bounds, memo)

      # Follow the executed branch.
      if a <= b:
         a, b = sorted((handle_op(a, i),
                        handle_op(b, i)))

         total += count_locations(j+1, a, b,
                                  instructions, bounds, memo)

   # Save the result for future use.
   memo[key] = total

   return total


if __name__ == '__main__':
   # Read in instructions.
   instructions = readFile("input11b.txt")
   instructions = [i.split() for i in instructions]

   # Determine the possible accumulator bounds by
   # traversing the instructions in reverse.
   bounds = find_bounds(instructions, 2026)

   # Dictionary for memoization.
   memo = {}

   # Count the successful location IDs.
   lo, hi = bounds[0]

   count = count_locations(0, lo, hi, instructions, bounds, memo)

   # Display the number of possible location IDs.
   print('Count of location IDs: ' + str(count))

   
