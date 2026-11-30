class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        #Binary Lower and Upper Bond method 
        #Lower bond method :- 
        #Initialize the pointer variables 
        l=0 
        r=len(nums)-1 
        ans = len(nums) #Initialize the ans variable by assigning the lenght of the array as a value to it.

        while l <= r :      #Now looping array from left to right 
            mid = (l+r)//2  #Defining mid 

            if nums[mid]>=target:   #checking by the condition whether the middle value of the array is greater than the target. 
                ans=min(ans,mid)    #If yes then updating ans variable value by taking minimum of previous of ans value and the current mid value.
                r = mid-1 #Shifting the right pointer by mid-1 which is (left side) previous of the current value
            else : 
                l = mid + 1     #If not then shifting the left pointer by mid + 1 which is (right side) next value of the current 
        
        return ans # returing the ans 