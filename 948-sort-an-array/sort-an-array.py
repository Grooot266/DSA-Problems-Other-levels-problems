class Solution:
    # Merge sort approach
    def sortArray(self, nums: list[int]) -> list[int]:

        def merge(nums, L, M, R):    # helper function: merges two sorted halves (not recursive)
            left, right = nums[L : M+1], nums[M+1 : R+1]   # copy left half and right half
            i, j, k = L, 0, 0   # i -> position in nums, j -> position in left, k -> position in right

            while j < len(left) and k < len(right):   # loop while BOTH halves still have elements
                if left[j] <= right[k]:   # left value is smaller or equal -> take it
                    nums[i] = left[j]
                    j += 1
                else:                     # right value is smaller -> take it
                    nums[i] = right[k]
                    k += 1
                i += 1

            while j < len(left):    # copy any leftover elements from the left half
                nums[i] = left[j]
                j += 1
                i += 1

            while k < len(right):   # copy any leftover elements from the right half
                nums[i] = right[k]
                k += 1
                i += 1

        def mergeSort(nums, l, r):
            if l >= r:          # base case: 0 or 1 element is already sorted
                return nums

            m = (l + r) // 2
            mergeSort(nums, l, m)       # sort left half
            mergeSort(nums, m + 1, r)   # sort right half
            merge(nums, l, m, r)        # merge the two sorted halves
            return nums

        return mergeSort(nums, 0, len(nums) - 1)