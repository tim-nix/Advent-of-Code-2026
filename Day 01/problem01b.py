# All of the crates, tanks, boxes, and bins are
# labeled with the ID number of the type of thing
# they contain; the Elves have even found a list
# of each container's ID number (your puzzle
# input) for you to reference.
#
# Identify the three LEAST common IDs in the list.
#
# Analyze your list of IDs. What do you get if you
# multiply together the three IDs which appear
# most often?

# Read in the data file and convert it to a list
# of integers.
def readFile(filename):
   lines = []
   try:
      with open(filename, "r") as file:
            return [int(line) for line in file]
            
   except FileNotFoundError:
      print("Error: File not found!")
   except:
      print("Error: Can't read from file!")
   
   return lines



if __name__ == '__main__':
   values = readFile("input1b.txt")
   counts = dict()
   for v in values:
      counts[v] = counts.get(v, 0) + 1

   top_three = sorted(counts.items(), key=lambda x: x[1], reverse = False)[:3]
   print(top_three)
   product = 1
   for v, _ in top_three:
      product *= v

   # Display the product of the three IDs which
   # appear most often.
   print('product = ' + str(product))
