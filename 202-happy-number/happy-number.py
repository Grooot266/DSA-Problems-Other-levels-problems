class Solution:
    def isHappy(self, n: int) -> bool:
        #Hash map method 

        st = set()  #Initialize the empty set 

        while n != 1:   #Intialize loop till the number should not equal to 1
            str_num = str(n)    #Converting integer number to string for each digits present in the number
            n = sum(int(d)**2 for d in str_num) #Assiging n value to the squares of digits present in the string.

            if n != 1 and n in st : return False    #Checking if the n value should not equal to 1 and n value should not in the set then return false or else add the number to the set 
            else: st.add(n)
        
        return True #Return true once resultant set has the happy number 

        


        
        