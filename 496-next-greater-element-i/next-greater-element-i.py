class Stack:
    def __init__(self):
        self.stack = []

    def push(self, n):
        self.stack.append(n)

    def pop(self):
        self.stack.pop()

    def top(self):
        if len(self.stack) == 0:
            return -1
        return self.stack[-1]

    def size(self):
        return len(self.stack)

    def isEmpty(self):
        if len(self.stack) == 0:
            return True
        return False

    def printStack(self):
        for i in self.stack:
            print(i, end=" ")
        print()


class Solution:
    # Stack Method
    # Defining a helper function
    def nextGreater(self, arr):
        n = len(arr)  # taking length of the list
        ans = [-1] * n  # pointing the last element present on the last index of the list
        st = Stack()  # Initialized the empty stack
        st.push(arr[-1])  # push last elemnt into the stack
        for i in range(n - 2, -1, -1):  # Looping by n-2 till the last of the element of the list
            while st.size() > 0 and st.top() <= arr[i]:
                st.pop()
            if st.size() == 0:  # if the size of the stack is 0 or no element present then return empty stack
                ans[i] = -1
            else:
                ans[i] = st.top()

            st.push(arr[i])

        return ans

    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans = self.nextGreater(nums2)
        dict1 = {}
        for i in range(len(nums2)):
            dict1[nums2[i]] = ans[i]
        return list(map(lambda x: dict1[x], nums1))
