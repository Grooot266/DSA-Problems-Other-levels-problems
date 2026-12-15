class Solution:
        def findAnagrams(self, s: str, p: str) -> list[int]:
            #Sliding Window :Character frequency matching
            res = []  #initializing the hash map 

            p_ct = Counter(p) #Using counter function to counts the frequently repeating characters in p and store it in the format of dictionary  
            s_ct = Counter(s[: len(p )])  #Same of the s string but it will be counting till the length of the string p 

            for i in range(len(s) - len(p)): #Looping till the differences of the lengths between s and p strings 
                    if p_ct == s_ct :   #if the p counter is equal to the s counter then adding the it to the hash map and decreasing the s counter by -1 
                        res.append(i)
                    s_ct[s[i]] -= 1 

                    if s_ct[s[i]] == 0 :    #if the character value is 0 then del that character from the counter 
                        del s_ct[s[i]]
                    
                    s_ct[s[i+len(p)]] += 1  #To get next character index value 

            if s_ct == p_ct : #if the s counter value is exactly the same as p counter then appending the res of the differences of lengths between s and p strings 
                res.append(len(s) - len(p))

            return res #returning the result 
        
