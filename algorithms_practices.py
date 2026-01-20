'''
EXERCISE 1: 
nums = [5,12,8,20,3,15]

# Write a function that returns how many numbers are greater than 10. 
# Steps: 1. Access the list of nums with a for loop. Step 2: Create if statement that takes numbers in n that are greater than 10. #Step 3: Print the addition of the index of these numbers.
#I will iterate through the list of numbers. I'll keep a counter that starts at 0. For each number, I check if it is greater than 10. If it is, increase the counter by 1. At the end, I return the counter as the result. 
total = 0
for n in nums: 
    if n > 10:
        total = total+1
print(total) 

EXERCISE 2:


#Write a function called count_even(nums) that returns how many even numbers are in the list. 

#Step 1. Create the function. Inside the function I'll create a counter. Then iterate through the list of numbers in order to check if the numbers in the list are even. For each number found I'll add it to the counter and finally I'll return the counter total. 

nums = [1, 2, 3, 4, 6, 9]
def count_even(nums):
    total= 0
    for n in nums:
        if n %2 ==0:
            total = total + 1
    return total 


print(count_even(nums))

EXERCISE 3


# Write a function called sum_positive(nums) that returns the sum of all positive numbers in the list. 
#Steps: First create a counter that iguals zero to add the values of the positive numbers. Then iterate through the list of numbers in order to get the values. For each number I'll check if it is equal or greater than 0. And then add these values to the previously created 
#counter. Finally return the total and print the function to check if runs properly. 
nums = [-2, 5, -1, 3, 0, 4]
def sum_positive(nums):
    total = 0
    for n in nums:
        if n > 0:
            total = total + n
    return total

print(sum_positive(nums))


EXERCISE 4 


#Write a function called first_even(nums) that returns the first even number in the list.
# Iterate through the list in order to access to the numbers. Inside the list, check what numbers are even and return the first found value. 

nums = [1, 3, 5, 8, 10]
def first_even(nums):
    for n in nums:
        if n %2==0:
            return n
    
      
        
    
print(first_even(nums))



# Write a function called index_of_first_negative(nums) that returns the index (position) of the first negative number in the list.
# Since we need to return only, there is no need to create an accumulator nor counter. First step is to iterate through the list of numbers using range(len()). Once that is done, for each number check if it is negative (<0). Once it finds the first number, return the index.

nums = [4, 7, -2, 5, -1]
def index_of_first_negative(nums):
    for i in range(len(nums)):
        if nums[i] < 0:
            return i
    return -1
print(index_of_first_negative(nums))




# Write a function called count_in_range(nums, low, high) that returns how many numbers are between low and high
#First create a counter that equals zero that will count the total of numbers in range. Then iterate through the list of numbers and get the numbers that are between low and high values. Update the counter *to increase the counter found in the list and return it. 

nums = [2, 4, 6, 8]
def count_in_range(nums, low, high):
    nums_range = 0
    for i in nums:
        if low<=i<=high:
            nums_range = nums_range + 1
    return nums_range 
        
print(count_in_range(nums, 3,7))




#Write a function called count_increases(nums) that returns how many times a number is greater than the number immediately before it.
# I'll start by creating a counter to zero. Then iterate through the list of numbers to compare if the number is greater than the number before it. Return the total number of 
nums = [1, 3, 2, 4, 6, 5]
def count_increases(nums):
    total = 0
    for i in range(1, len(nums)):
        if nums[i] > nums[i-1]: 
            total = total +1 
    return total


print(count_increases(nums))



#Write a function called sum_increases(nums) that returns the sum of all positive increases between consecutive elements.
#First create an accumulator that equals 0. Then iterate through the list of numbers starting from the position 1. Create a condition in order to get the result of positive values between consecutive elements. Add these values to the accumulator and return the total. 
nums = [1, 3, 2, 4, 6, 5]
def sum_increases(nums):
    total = 0
    for n in range(1, len(nums)):
        if (nums[n] > nums[n-1]):
            total = total + (nums[n] - nums[n-1])
    return total
print(sum_increases(nums))



# Write a function called count_increases_no_index(nums) that returns how many times a number is greater than the previous one, without using indices.
nums = [1, 3, 2, 4, 6, 5]
def count_increases_no_index(nums):
    counter = 0
    for n in nums:
        if nums[n+1] > nums[n]:
            counter = counter +1
    return counter

print(count_increases_no_index(nums))

LEET CODE 

nums = [1,2,3,4]
def runningSum(nums):
        result = []
        current_sum = 0
        for n in nums:
            current_sum = current_sum + n
            result.append(current_sum)
        return result

print(runningSum(nums))


nums = [1,2,3,1,1,3]
def numIdenticalPairs( nums):
    total = 0
    for i in range(len(nums)):
        for j in range (i+1, len(nums)):
            if nums[i] == nums[j] :
                total = total + 1
    return total

print(numIdenticalPairs(nums))


accounts = [[1,5],[7,3],[3,5]]
def maximumWealth( accounts):
    max_wealth = 0
    for customer in accounts:
        total = 0
        for money in customer:
            total = total + money

        
        if total > max_wealth:
            max_wealth = total
        
    return max_wealth
            

print(maximumWealth(accounts))

nums = [2,7,11,15]
target = 9
seen = {}

def twoSum( nums):
    for i, n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [seen[complement], i]
        seen[n] = i

print(twoSum(nums))


nums = [10, 20, 30]

i = 0
for n in nums:
    print(i, n)
    i += 1

   

#Two sum: 
#Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

#You may assume that each input would have exactly one solution, and you may not use the same element twice.

#You can return the answer in any order.

#The first step is to iterate through the list of numbers starting from de zeroth position. Then iterate again but starting from the 1st position of the list of numbers.
#Then create a condition that the sum of these numbers equals target. Finally return the position of the numbers that equals target. 


def TwoSum(nums, target):
    for i in range(len(nums)):
        for j in range(1 +i, len(nums)):
            if nums[i] + nums[j] == target:
                return [i,j]
print(TwoSum([2,7,11,15], 9))

 

def TwoSum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [seen[complement], i]
        seen[n] = i



print(TwoSum([2,7,11,15], 9))
'''

nums = [1, 3, 5]
k = 2
count = 0
s = set(nums)
for x in nums:
    if x + k in s:
        count += 1

print(count)


def add(a, b):
    print(a + b)

result = add(2, 3)

products = {"Helado": 1000, "Sopa": 2000 }
print(products)