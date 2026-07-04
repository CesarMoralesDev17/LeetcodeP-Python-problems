def singleNumber(nums):
        #passed 60/61 cases
        #will modify due to the O(n^2) time complexity
        checkedNumbers = []
        for num in nums:

            if num not in checkedNumbers:
                checkIfSingle = list(filter(lambda n: n == num,nums))
                if len(checkIfSingle) == 1:
                    return num
            checkedNumbers.append(num)
        return num