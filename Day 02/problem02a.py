# A robot's job is to follow a long series of
# colorful waypoints, automatically watering,
# fertilizing, and weeding as it travels. The
# Elves are trying to figure out how far the
# robot's current program will take it.
#
# The waypoints appear in a repeating pattern of
# six colors: red (r), orange (o), yellow (y),
# green (g), blue (b), and violet (v). The robot
# starts at a red waypoint. So, the first few
# waypoints look like this:
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbv...
#
# The robot has a program (your puzzle input)
# which tells it which color of waypoint to go to
# next. The robot always goes to the very next
# waypoint of the indicated color. So, if the
# robot were at a red waypoint, an instruction of
# o would cause it to travel a distance of 1 (to
# the waypoint directly in front of it), while an
# instruction of r would cause it to travel a
# distance of 6 before it found the next red
# waypoint.
#
# Starting at a red waypoint, what distance would
# the program cause the robot to travel?

# Read in the data file and store the results as
# a list of strings in which each string stores 
# the contents of a line of data file text.
def readFile(filename):
   try:
      with open(filename, "r") as file:
            return file.readline()
            
   except FileNotFoundError:
      print("Error: File not found!")
   except:
      print("Error: Can't read from file!")


if __name__ == '__main__':
   # Read in program
   program = readFile("input2b.txt")

   # Set up traversal
   waypoints = "roygbv"
   robot_position = 0
   instruction = 0
   distance = 0

   # Iterate through each instruction in program
   while instruction < len(program):
      robot_position = (robot_position + 1) % len(waypoints)
      distance += 1
      # Find the next match; increment distance
      # for each step.
      while program[instruction] != waypoints[robot_position]:
         robot_position = (robot_position + 1) % len(waypoints)
         distance += 1

      # Move to next instruction
      instruction += 1

   # Display total travel distance
   print("Total distance = " + str(distance))
      
