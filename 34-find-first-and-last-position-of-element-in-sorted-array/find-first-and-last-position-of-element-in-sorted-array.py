class Solution:
    #Binary Search Lower and Upper Bond method:- 

    #Defining the lower bond function
     def lowerbond(self, nums: List[int], target: int) -> int:
        #Initialized the pointer variables and assigning the ans value as a lenght of the array 
        l=0 
        r=len(nums)-1 
        ans = len(nums)

        while l <= r :  #Looping values of the array from left to right 
            mid = (l+r)//2  #Taking the mid value

            if nums[mid]>=target:   #Checking by the condition for the lower bond whether the array index of the mid value is higher or equal to the target or not 
                ans=min(ans,mid) #If yes then taking the minimum value of the previous ans vairable and the current mid value
                r = mid-1 #shifting the right pointer by mid -1 (previous to the current)
            else : 
                l = mid + 1  #if not then shifting the left pointer by mid + 1 (next to the current)
        
        return ans 
            
    #Defining the Upper bond function 
     def upperbond(self, nums: List[int], target: int) -> int:
        #Initialized the pointer variables and assigning the ans value as a lenght of the array 
        l=0 
        r=len(nums)-1 
        ans = len(nums)

        while l <= r :  #Looping values of the array from left to right 
            mid = (l+r)//2 #Taking the mid value

            if nums[mid]>target:    #Checking by the condition for the Upper bond whether the array index of the mid value is higher to the target or not 
                ans=min(ans,mid) #If yes then taking the minimum value of the previous ans vairable and the current mid value
                r = mid-1 #shifting the right pointer by mid -1 (previous to the current)
            else : 
                l = mid + 1 #if not then shifting the left pointer by mid + 1 (next to the current)
        
        return ans 

     def searchRange(self, nums: List[int], target: int) -> List[int]:
        lb = self.lowerbond(nums,target) #assigning the lower bond function
        ub = self.upperbond(nums,target) #assigning the upper bond function

        if lb == ub : #Checking by the condition if lower bond is equal to upper bond then returning -1,-1 index 
            return [-1,-1]
        else :
            return [lb,ub-1]    #else returning the lower bond index and upper bond index -1