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
# Figure out the fewest number of instructions
# required to reprint each barcode in the list.
# What is the total number of required
# instructions?

from itertools import product
import re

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


if __name__ == '__main__':
   # Read in barcodes
   barcodes = readFile("input4b.txt")

   count = 0
   
   # Iterate through barcodes
   for b in barcodes:
      #print('Barcode = ' + b)
      # Find minimum number of characters needed.
      chars = list(set(list(b.replace('?', ''))))
      re_b = b.replace('?', '.')
      # If all wildcards, then any single character.
      if len(chars) == 0:
         count += 1
         #print("pattern = o")
         #print("count = " + str(count))

      # If all wildcards but one, than that character.
      elif len(chars) == 1:
         count += 1
         #print("pattern = " + chars[0])
         #print("count = " + str(count))

      # Otherwise, search for pattern
      else:
         found = False
         length = len(chars)
         while (not found):
            # Start with permutations of minimal length
            perms = list(product(chars, repeat=length))
            # For each permutation
            for p in perms:
               # Repeat the pattern to required length
               pattern = ''.join(p)
               test_code = (pattern * (len(re_b) // len(pattern) + 1))[:len(re_b)]
               # If match with barcode, then add
               # instruction count
               if re.fullmatch(re_b, test_code):
                  #print("pattern = " + pattern)
                  count += len(p)
                  #print("count = " + str(count))
                  found = True
                  break
            # No match found, so increment pattern length
            length += 1


   # Display the resulting instruction count.
   print("Minimum instructions required = " + str(count))

            
         
      

   
      
