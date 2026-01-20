"""
num = 1
while num <=10:
    print(num)
    num = num + 1

Second exercise

num = 1
while num <=20:
    if num % 2 ==0:
        print(num)
    num = num + 1


num = 2
while num <= 64:  
    print(num)
    num = num * 2
    

num= 1 
total = 0
while num <=100:
    total = total + num
   
    num = num + 1
print(total)    



num= 1
total= 0 
while num <= 100:
    if num % 2 ==0:
        total = total + num 
    num = num + 1 
print(total) 

total = 0
num = 1
while num <= 32:
    total = total + num
    num = num + num
print(total)

    

num = 100
while num >=0:
    print(num)
    num = num -7



number = int(input("Number? "))
while number >=0:
    print(number)
    number = number-1

    


nums = [3,7,2,9,5]

for n in nums:
    print(n)
    
total = sum(nums)
print(total)  


largest = nums[0]
for n in nums:
    if n > largest:
        largest = n
print(largest)


for i in range(len(nums)):
    print(f"Index {i} -> {nums[i]}")
    



  
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] + nums[j] == target:
            print(i, j)



nums= [3,7,2,9,5]
target = 14
# The first step is to access the index of the list. 
# Desired iterations: 
# 1. index: 0 +1 = target? False, keep looping
# 2. index0+2 = target? if false, keep looping.. etc... 

for i in range(len(nums)):
    for j in range(i+1, (len(nums))):
        if nums[i] + nums[j] == target:
            print(i, j)
            print(nums[i], nums[j])
                  



nums = [3, 10, 4, 7, 2]
max_value = nums[0]
max_index = 0
for i in range(len(nums)) :
    if nums[i] > max_value:
        max_value = nums[i]
        max_index = i
print(max_index) 



nums = [3, 10, 4, 7, 2]
smallest_value = nums[0]
smallest_index = 0
for i in range(len(nums)) :
    if nums[i] < smallest_value:
        smallest_value = nums[i]
        smallest_index = i
print(smallest_index) 



nums = [3, 10, 4, 7, 2]
total = 0
for i in range(len(nums)):
    total= total + nums[i] 
    print(i, total)

     """

nums = [3, 10, 4, 7, 2]

for i in range(len(nums)):
    if nums[i] > 5:
        print(i)