def romanToInt(s):
        s = s.upper()
        arrPairs = []
        symbols = ['I','V','X','L','C','D','M']
        values =  [ 1,  5 , 10, 50,100,500,1000]
        combinations = ['IV','IX','XL','XC','CD','CM']
        combinationsValues = [4,9,40,90,400,900]
        splitRomanCombs = []
        splitRomanSing = []
        i = 0
        result = 0
        for comb in combinations:
            if comb in s:
                splitRomanCombs.append(comb)
                s = s.replace(comb,"")
        for char in s:
            splitRomanSing.append(char)
        for comb in splitRomanCombs:
            result += combinationsValues[combinations.index(comb)]
        for digit in splitRomanSing:
            result += values[symbols.index(digit)]
        
        print(splitRomanCombs)
        print(splitRomanSing)
        return result


                
        
    
    
print(romanToInt("iii"))   
print(romanToInt("lViiI"))
print(romanToInt("MCMXCIV"))

#100010001001001051