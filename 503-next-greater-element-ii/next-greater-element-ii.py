class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        # Stack method :- 

        #Initializing ans list with -1 till the length of the nums
        ans = [-1]*len(nums)

        #Initialize and filling values in the stack with reverse of the nums element
        st = nums[::-1]

        #looping in reverse till the end of the nums list as it is a circular integer array : 
        for i in range(len(nums)-1,-1,-1):
            #Looping till the value of nums[i] should be greater than or equal to the top element of the stack and if not poping out the element from the stack or else updating the element to the ans stack 
            while st and nums[i] >= st[-1] :
                st.pop()
            
            if st : 
                ans[i] = st[-1]
            
            st.append(nums[i])
        
        return ans 
        
