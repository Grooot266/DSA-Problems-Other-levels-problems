class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        #Hash Map method
        ans = defaultdict(list) #creating hash map (dictionary) from the given list of strings

        for s in strs : #Looping thorugh each word present in the strs
            key = "".join(sorted(s))    #sort the characters of string and glued back by ("".join) 
            ans[key].append(s)  #append its value to the original string keys to the dictionary 

        return list(ans.values())   #returning the list 