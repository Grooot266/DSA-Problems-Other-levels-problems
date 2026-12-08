class Solution:
    def removeStars(self, s: str) -> str:
        #Stack method :- 
        ans = [] #Initialize stack 
        for i in s: #Looping every char in string
            if i == "*": #Checking if char is *
                ans.pop()   #Removing the last element from the stack 
            else:
                ans+=[i]    #Adding elements until * is not met
        return "".join(ans) #Glues back the list and return the string.
        




            
