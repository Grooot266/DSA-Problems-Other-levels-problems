# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #Linked list :Slow and fast pointer method 
        ftptr, slptr = head, head #Intializing slow and fast pointer 

        while ftptr!=None and ftptr.next!=None :    #If the fast pointer pointed index value is Null or it's next pointed index value is null then incremented slow pointer value to the next pointed index value and fast pointer value will be incremented by next of next pointed index value(By 2) 
            slptr = slptr.next
            ftptr = ftptr.next.next

            if slptr == ftptr : #If the pointers meet each other then the list node has cycle.
                return True
        return False    #Otherwise the list node has no cycle 
