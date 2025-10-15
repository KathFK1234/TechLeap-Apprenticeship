# First, a function with a unique name that takes the list as a parameter
def secLargest(numList):
   # Create a list of unique numbers to cover cases of duplicate numbers
   uniqueNums = list(set(numList))

   # Sort the list in ascending order
   uniqueNums.sort(reverse=False)

   #Print the list to confirm the code works as it ought to
   print(uniqueNums)

   # Return the second largest number which is in index 1
   return uniqueNums[1]

# Testing the code with a random list of numbers
secLargest([2, 3, 3, 5, 87, 1])