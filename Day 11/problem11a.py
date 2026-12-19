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


# This function handles the addition or sub-
# traction to acc.  The acc register can be either
# the first or second operand. The operator can be
# either addition or subtraction.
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
      

# This function handles the conditional expression
# for the instruction, assuming it exists. The
# conditional can be either greater than (>) or
# less than (<).  The acc register is assumed to
# always be the left operand. If the condition is
# met, then handle_op() is called to perform to
# operation. Otherwise, the original acc value is
# returned.
def handle_conditional(acc, i):
   if i[7] == '<':
      if acc < int(i[8]):
         return handle_op(acc, i)
      else:
         return acc
   elif i[7] == '>':
      if acc > int(i[8]):
         return handle_op(acc, i)
      else:
         return acc
   else:
      print('Unknown comparator: ' + i[8])

if __name__ == '__main__':
   # Read in instructions.
   instructions = readFile("input11b.txt")

   # The item number we are looking for.
   acc = 2026
   # Perform each operation
   for i in instructions:
      i_list = i.split()
      # Handle instructions with no conditional.
      if len(i_list) == 5:
         acc = handle_op(acc, i_list)
         
      # Handle instructions with a conditional.
      elif len(i_list) == 9:
         acc = handle_conditional(acc, i_list)

      # Should only see this message if assumptions
      # are wrong about instructions.
      else:
         print('Unknown instruction: ' + i)

   # Display the resulting location ID.
   print('Location ID: ' + str(acc))

   
