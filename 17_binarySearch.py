'''
Binary search helps us find an element in an array (if it exists) and return its position (index)

arr = ["a", "b", "c", "d", |"e"|, "f", "g", "h", "i"]

How many iterations do I require to find the index of "a"?
1
How many iterations do I require to find the index of d?
4
How many iterations do I require to find the index of i?
9

This array has a special property -> IT IS SORTED

FOR SORTED ARRAYS
1. We go to the middle index : mid = len(arr)//2
    Lets call the letter I want to search as "Target"
2. Now I need to check whether:
                                Target > mid?
                                Target = mid?
                                Targer < mid?
'''
# print(5/2)
# print(5//2)
'The // signs always rounds down the answer of a division to give a whole number'

def binSearch(arr, target):
    lowerBound = 0
    upperBound = len(arr) - 1

    while lowerBound <= upperBound:
        midIndex = (lowerBound + upperBound) // 2
        midValue = arr[midIndex]

        if midValue == target:
            print("The Index of the target is: ", midIndex)
            break
        elif midValue < target:
            lowerBound = midIndex + 1
        elif midValue > target:
            upperBound = midIndex - 1


myarr = ["a", "b", "c", "d", "e", "f", "g", "h", "i"]
binSearch(myarr, "9")