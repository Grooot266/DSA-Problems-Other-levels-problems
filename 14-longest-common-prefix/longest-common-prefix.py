class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        #Array problem 
        res=""          #Defining result string

        for i in range(len(strs[0])):   #Looping till the length of the every word present at the index 
            for s in strs : #looping every character present in the array
                if i == len(s) or s[i] != strs[0][i]:   #checking if the index length is equal to the character length or not and sliced value should not equal to the characters present at the pointed index
                    return res 
            res += strs[0][i]   
        
        return res