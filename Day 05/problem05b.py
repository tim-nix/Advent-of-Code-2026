# The screen initially displays the value 0. The
# available buttons (your puzzle input) might be
# any of the following, where A and B are place-
# holders for numbers:
#
# - [A]: When pressed, appends A to the displayed
# value. (If the displayed value was 0, it is
# replaced with A instead.) So, if the screen
# currently shows 0, pushing [3] once would change
# the value to 3, and pushing it a second time
# would change the value to 33.
#
# - [*A]: When pressed, multiplies the displayed
# value by A. If the screen currently shows 0,
# pushing [*11] once would leave the value as 0;
# if the screen currently shows 123, pushing [*11]
# would change the value to 1353.
#
# - [/A]: When pressed, divides the displayed
# value by A, rounded down. If the screen
# currently shows 118, pushing [/7] would change
# the value to 16; pushing [/7] again would change
# the value to 2.
#
# - [A->B]: When pressed, replaces all instances
# of A in the displayed value with B. If the
# screen currently shows 101, pushing [1->8] would
# change the value to 808. If the screen currently
# shows 0, pushing [0->8] would change the value
# to 8.
#
# - [oct]: When pressed, replaces the displayed
# value with the digits of its octal representa-
# tion. If the screen currently shows 123, pushing
# [oct] would change the value to 173; pushing
# [oct] a second time would change the value to
# 255.
#
# - [bksp]: When pressed, removes the rightmost
# digit of the displayed value. (If the displayed
# value only had one digit, the value becomes 0
# instead.) If the screen currently shows 26,
# pushing [bksp] would change the value to 2;
# pushing [bksp] a second time would change the
# value to 0, and pushing [bksp] again would leave
# the value as 0.
#
# Rather than call you every time they want to
# cook something in the microwave, the Elves would
# like to know every number that they can make
# using the buttons on the fancy microwave
# (starting from the screen displaying 0).
#
# Of course, even fancy microwaves have limits,
# regardless of what the fancy salespeople want
# you to believe. In this case, the fancy
# microwave's screen can only display at most
# four digits. As a safety feature, if a button
# would cause the value displayed by the screen to
# exceed four digits, that button instead does
# nothing.

import sys

# Read in the data file and store the results as
# a list of strings in which each string stores 
# the contents of a line of data file text.
def readFile(filename):
   try:
      with open(filename, "r") as file:
            return file.readline().replace('\n', '').split()
            
   except FileNotFoundError:
      print("Error: File not found!")
   except:
      print("Error: Can't read from file!")


# The purpose of this function is to handle a
# given button press (button) and its effect on
# the screen output (start_output).
def handle_button(button, start_output):
   # Handle add digit
   if len(button) == 3:
      if start_output == '0':
         return button[1]
      else:
         return start_output + button[1]

   # Handle multiplication
   elif button[1] == '*':
      return str(int(start_output) * int(button[2]))

   # Handle division
   elif button[1] == '/':
      return str(int(start_output) // int(button[2]))

   # Handle replace digit
   elif button[2] == '-':
      return start_output.replace(button[1], button[4])

   # Handle convert to octal
   elif button == '[oct]':
      return str(oct(int(start_output)))[2:]

   # Handle 'backspace'
   elif button == '[bksp]':
      if len(start_output) == 1:
         return '0'
      else:
         return start_output[:-1]
   

def depth_first_search(buttons, current_output, output_set):
   # Base case: We have already explored this value.
   if current_output in output_set:
      return

   # Mark the current value as visited.
   output_set.add(current_output)

   # Explore each possible button press.
   for button in buttons:
      new_output = int(handle_button(button, str(current_output)))

      # Only explore valid screen values.
      if new_output <= 9999:
         depth_first_search(buttons, new_output, output_set)
      

if __name__ == '__main__':
   sys.setrecursionlimit(20000)
   
   # Read in barcodes
   buttons = readFile("input5b.txt")

   #print(buttons)

   # The set of all reachable outputs
   output_set = set()

   depth_first_search(buttons, 0, output_set)

   
   # Display the resulting sum
   print('Sum of reachable numbers = ' + str(sum(output_set)))
