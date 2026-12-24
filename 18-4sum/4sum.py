class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        #two pointer method : 

        n = len(nums)
        res = []
        nums.sort()

        for i in range(n):
            if i > 0 and nums[i] == nums[i-1]:
                continue 
        
            for j in range(i+1, n) :
                if j > i+1 and nums[j] == nums[j-1]:
                    continue

                lt, rt = j+1, n-1    

                while lt < rt :
                    ts = nums[i] + nums[j] + nums[lt] + nums[rt]
                    if ts == target:
                        res.append([nums[i], nums[j], nums[lt], nums[rt]])
                        lt += 1 
                        rt -= 1 
                        while lt < rt and nums[lt] == nums[lt - 1]:
                            lt += 1 
                        while lt < rt and nums[rt] == nums[rt + 1]:
                            rt -= 1 
                    
                    elif ts < target : 
                        lt += 1 
                    else : 
                        rt -= 1 
        return res 


