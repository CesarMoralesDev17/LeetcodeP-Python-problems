def reverse(x):
        x = str(x)
        reversedInt = ""
        i = len(x)-1
        if "-" in x:
                reversedInt += "-"
        while i >=0:
            
            if x[i] == 0 or x[i] == "-":
                reversedInt += ""
            else:
                reversedInt += x[i]
            i -= 1
        reversedInt = int(reversedInt)
        if reversedInt >= (2**31)-1 or reversedInt <= -2**31:
            return 0
        else:
            return reversedInt

