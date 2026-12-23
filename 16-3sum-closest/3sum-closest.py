class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        #Two pointer method 
        #initialize the current sum variable as a float type with holding infinity value
        curr_sum = float('inf')

        #Sorting the list 
        nums.sort()
        #Looping every number till the end of the list 
        for i in range(len(nums)-1):
            #Checking if the i value and the current position of nums of I'th value of it's previous I'th value is same or not 
            if (i >0 and nums[i]==nums[i-1]):
                continue 
            
            #intialize left and right pointers 
            l, r = i + 1, len(nums)-1
            
            #Now looping till left pointer is lesser than right pointer 

            while l < r : 
                #initialize total sum variable with the sum of the triplets
                total_sum = nums[i] + nums[l] + nums[r]

                #checking if the diff between current sum and target is greater than the diff between total sum and the target. if it is then current sum value become the total sum. 
                if (abs(curr_sum - target) > abs(total_sum - target)):
                    curr_sum = total_sum
                
                #Checking if the total sum value is greater than the target. If it is then right pointer will be decremented by 1
                if total_sum > target : 
                    r -= 1
                #If the total sum value is lesser than the target. If it is then left pointer will be incremented by 1
                elif total_sum < target : 
                    l += 1
                #otherwise the total sum value equal to the target then returning the total sum value 
                else: 
                    return total_sum 
        return curr_sum #returning the current sum value 


        
