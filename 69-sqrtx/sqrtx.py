class Solution:
    def mySqrt(self, x: int) -> int:
        #Binary Search Method 
        lt,rt = 1,x #Pointers initialize by assigning value 1 and itself x as the highest value to the right pointer
        ans = 1 #initialize ans variable by starting value as 1 

        if x < 2 :  #if x value is less than 2 which 1 or 0 their sqrt are always 1 and 0 
            return x

        while lt <= rt :    #Looping the values from left pointer to right pointer
            mid = (lt+rt)//2    #Calculating mid 
            if mid*mid > x :     #if the mid value sqare is higher than x then decreasing the right pointer by mid - 1 till it become lesser than x value
                rt = mid - 1
            else:   #otherwise if the mid value is less than x then ans will be equal to mid value and left pointer will always increased by mid + 1 
                ans = mid
                lt = mid + 1 
        return ans #returning answer
    