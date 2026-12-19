# The Elves generate a password from a seed and
# some parameters (your puzzle input). Once
# generated, you can pass the pass password word
# challenge by passing the pass password word to
# the pass facility warden.
#
# The seed is a small string of letters that act
# as the starting point for the string extension
# algorithm. The algorithm lets you generate a
# much longer string of letters from the seed.
# The parameters tell you which letters in the
# much longer string are the actual password.
#
# The algorithm extends the seed into a much
# longer string over a series of steps. Each step
# takes the string from the previous step as input
# and produces a new, longer string. (On step 1,
# there is no previous step, and so its input is
# the seed.)
#
# On each step N (starting with N=1), find the N
# letters that start from the Nth letter in the
# string, and copy those letters in the reverse
# order to the end of the string. So, step 1 would
# use just the first letter of the string, step 2
# would use the 2 letters starting with the 2nd
# letter in the string, step 3 would use the 3
# letters starting with the 3rd letter in the
# string, and so on.
#
# You need to add 100000000000000 to the "Password
# start" value.
#
# Using the seed, password start, and password
# length given to you by the Elves, what is the
# password?
import math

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


# This function determines the character that will
# occur in position 'i' given the position and the
# original seed.
def getCharacter(seed, i):
   length = len(seed)

   # Loop until a seed position is reached.
   while i > length:
      # Calculate the step that generated position i.
      n = (math.isqrt(8 * (i - length) - 7) + 1) // 2

      # Calculate the string length at that step.
      s_n = length + (n * (n + 1)) // 2

      # Replace i with its source position.
      i = n + (s_n - i)
      
   return seed[i - 1]


if __name__ == '__main__':
   # Read in password data.
   password_data = readFile("input8b.txt")

   # Break password data up into seed, starting
   # location, and password length.
   seed = list(password_data[0][6:])
   start = 100000000000000 + int(password_data[1].split()[2])
   length = int(password_data[2].split()[2])

   # Iterate through each position of the password
   # within the extended string and, based on the
   # position, determine the character.
   password = ''
   for i in range(start, start + length):
      password += getCharacter(seed, i)

   # Display the resulting password.
   print(password)
