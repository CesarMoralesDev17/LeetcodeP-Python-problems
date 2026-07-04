
def twoSum(nums, target):
    index = 0
    increment = 1
    while index < len(nums):
        sum = nums[index] + nums[increment]
        if sum == target:
            return(index,increment)
            break 
        if increment == (len(nums)-1):
            index = index+1
            increment = index+1  
        else:  
            increment = increment + 1
nums1 = [2,7,11,15]
target1 = 9
nums2 = [3,2,4]
target2 = 6
nums3 = [3,3]
target3 = 6

print(twoSum(nums1,target1))
print(twoSum(nums2,target2))
print(twoSum(nums3,target3))
        