class Solution:
    def isValid(self, s: str) -> bool:
        #Stack method 
        stack = []  #Initialize empty stack 
        sy = {')':'(',']':'[','}':'{'}  #Creating the dictionary of those characters

        for ch in s :   #looping every single character present in the string
            if ch in sy :   #If any matching character match with the symbols dictionary then pop out of the stack 
                if not stack or stack[-1] != sy[ch]:    #if stack do not have  any symbol then returning False and removing it from the stack one end
                    return False 
                stack.pop()
            else :
                stack.append(ch)    #Or append the character in to the stack 
        return not stack
