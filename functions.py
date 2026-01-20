'''
def count_evens(nums):
    total = 0
    for n in nums:
        if n %2 == 0: 
            total = total + 1
    return total


caca =[3, 4, 6, 7]
(count_evens(caca))




def sum_positive(nums):
    total = 0
    for n in nums:
        if n >0:
            total = total + n   
    return total

numeritos=  [-2, 5, -1, 10]

print(sum_positive(numeritos))


#First find the greater value in nums, then compare it to target and finally return the index of n if higher than target. 

def first_greater(nums,target):
    nums = [-2, 5, -1, 10]
    target = 6
    for n in range(len(nums)):
        greater_num = nums[0]
        if nums [n] > greater_num:
            greater_num = nums[n]
            if greater_num > target:
                print(greater_num)
            else:
                print(-1)
    print(greater_num)    




def first_greater(nums,target):
  for i in range(len(nums)):
    if nums[i] >target:
        return i       
  return -1

solution= first_greater([3, 7, 2, 9], 6)
print(solution)


for i in range(len(nums)):
    if nums[i] > target:
        found = i
        break
print(found)
   


nums = [3, 7, 2, 9]
target = 6

for i in range(len(nums)):
   if nums[i] >target:
      max_index = i
      break
print(max_index)

  
#Devuelve True si todos los números son positivos.
# Si alguno es negativo o 0, devuelve False.

def all_positive(nums): 
    for n in nums:
        if n <=0:
            return False
    return True
    
test = all_positive([1, 1, -3])
print(test)
 


def sum_even(nums):
    total = 0
    for n in nums:
        if n %2 == 0:
            total = total + n
    return total

total_t = sum_even([1,2,3,4,6])

y = total_t * 2
print(y)



def count_greater(nums, target):
    total_count= 0
    for i in range(len(nums)):
        
        if nums[i] > target:
            total_count = total_count+1 
            
    return total_count

total = count_greater([3, 7, 2, 9], 5)
print(total)

'''

def has_negative(nums):
    for i in nums:
        if i < 0:
            return True
    return False

test= has_negative([1,3,-2])
print(test)