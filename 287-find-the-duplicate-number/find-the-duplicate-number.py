class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        # Statistics (mode) method
        return mode(nums)

        # #Two pointer : slow and fast pointer

        # sl, ft = nums[0],nums[0]

        # while True:
        #     sl = nums[sl]
        #     ft = nums[nums[ft]]

        #     if sl == ft : 
        #         break 
            
        # sl = nums[0]

        # while sl != ft : 
        #     sl = nums[sl]
        #     ft = nums[ft]
        
        # return sl 

        

