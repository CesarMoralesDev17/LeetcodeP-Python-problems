def isPalindrome(x):
    reversedNum = ""
    i = len(str(x))-1
    while i >= 0:
        reversedNum += str(x)[i]
        i -=1
    isItPalindrome = True if str(reversedNum) == str(x) else False
    return isItPalindrome

print(isPalindrome(-121))