# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        #linked list fast and slow pointer methods : 
        if head.next is None:   #If the head node's next value is None then return None
            return None

        slptr, ftptr = head, head #Initialize slow and fast pointer with head of ListNode value
        prev = None #Taking another pointer with value None
        while ftptr and ftptr.next :    #Looping till the fast pointer value is None 
            prev = slptr    #Assigning previous pointer to slow pointer node value
            slptr = slptr.next  #Incrementing slow pointer with it's next node value
            ftptr = ftptr.next.next #Incrementing fast pointer with it's next to next node value
        prev.next = prev.next.next #Removing the middle node value from List Node
        return head #returning the ListNode with the middle node value removed


            