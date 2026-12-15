class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        #Set method : Intersection 
        # return list(set(nums1) & set(nums2))

        # Sorting and two pointer method 

        result = set()  #initialize result as a set to keep unique values only
        #Sorting both the list
        nums1.sort()    
        nums2.sort()

        #Initialize pointers 
        p1, p2 = 0, 0

        while p1 < len(nums1) and p2 < len(nums2):  #Looping till the pointer values are less than the length of both the list. 
            if nums1[p1] == nums2[p2]:  #if the pointed index value of nums1 is qual to the pointed value of the nums2 then add value to the resultant set 
                result.add(nums1[p1])
                p1 += 1 
                p2 += 1
            elif nums1[p1] < nums2[p2]: #If the pointed index value of the nums1 is less than the pointed value of the nums 2 then incrementing the p1 pointer by 1. If not the increasing the p2 pointer by 1 
                p1 += 1 
            else :
                p2 += 1
        return list(result) #returning the final resultant by converting set to the list 
        




