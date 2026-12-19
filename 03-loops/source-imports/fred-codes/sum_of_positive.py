# Create a function that takes an array of numbers and returns the sum of all the positive numbers in the array. If there are no positive numbers, return 0.
def positive_sum(arr):
    return sum(n for n in arr if n > 0) # Your code here

    