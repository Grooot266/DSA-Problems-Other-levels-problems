class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        #Set method : Intersection 
        return list(set(nums1) & set(nums2))

