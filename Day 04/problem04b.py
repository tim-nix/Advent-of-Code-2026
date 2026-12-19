# You go to make a list of all of the existing
# barcodes, but one of the Elves seems to have
# anticipated this situation and has already put
# together the list (your puzzle input) for you.
#
# Each line of text in the list represents a
# single barcode. Barcodes consist of an ordered
# list of any of six colors: red (r), orange (o),
# yellow (y), green (g), blue (b), and violet (v).
#
# However, none of the barcodes are in good
# condition, and parts of the barcodes can't be
# read at all; whenever a color can't be
# determined, a question mark (?) is given
# instead.
#
# Each instruction consists of a single color, and
# once you push "print", it will repeat that list
# of instructions until it has produced a barcode
# of the desired length.
#
# However, that document they gave you wasn't a
# list of barcodes - it was one barcode. They
# aren't sure how all the random newlines got in
# there. So, start by removing all of the newlines
# in your document; this will leave you with the
# actual, very long barcode that needs reprinting.
#
# Figure out the fewest number of instructions
# required to reprint the barcode. What is the
# total number of required instructions?

from itertools import product
import re

# Read in the data file and store the results as
# a list of strings in which each string stores 
# the contents of a line of data file text.
def readFile(filename):
   line = []
   try:
      with open(filename, "r") as file:
            return [line.replace('\n', '') for line in file]
            
   except FileNotFoundError:
      print("Error: File not found!")
   except:
      print("Error: Can't read from file!")


if __name__ == '__main__':
   # Read in barcodes
   barcodes = readFile("input4b.txt")

   # Convert to single barcode
   big_barcode = ''
   for b in barcodes:
      big_barcode += b

   # Check continguous lengths until correct
   # pattern is found.
   found = False
   length = 1
   while (not found) and (length <= len(big_barcode)):
      found = True
      # Generate pattern of wildcards.
      pattern = ['?'] * length

      # Check each character in the barcode
      for i in range(len(big_barcode)):
         # If the pattern is wildcard, set it to
         # the barcode character.
         if pattern[i % length] == '?':
            pattern[i % length] = big_barcode[i]
         # If the barcode character is wildcard,
         # then keep moving forward.
         elif big_barcode[i] == '?':
            continue
         # If the pattern character matches the
         # barcode character, keep moving forward.
         elif pattern[i % length] == big_barcode[i]:
            continue
         # Otherwise, the pattern does not match,
         # so move to the next length.
         else:
            found = False
            # No match found, so increment pattern length
            length += 1
            break

   # Display the resulting instruction count.
   #print(pattern)
   print("Minimum instructions required = " + str(length))

            
         
      

   
      
