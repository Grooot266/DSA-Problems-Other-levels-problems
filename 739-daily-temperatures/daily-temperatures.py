class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        #Stack Method 

        #initialize a empty stack 
        st = []
        #intialize a stack with 0 values till the length of the lst

        ans = [0]*len(temperatures)

        #Looping till the ength of the temp list 
        for i in range(len(temperatures)):
            #Looping till the temp of ith indx is greater than the last element of the temp stack's index
            while st and temperatures[i] > temperatures[st[-1]]:
                idx = st.pop()
                ans[idx] = i - idx
            st.append(i)
        
        return ans 
