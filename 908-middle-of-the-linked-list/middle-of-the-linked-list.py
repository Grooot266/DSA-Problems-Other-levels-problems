# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    #Linked list method
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        if head == None:    #if the head of the list node is empty then return None
            return None
        curr = head         #Assiging the current pointer with the head value 
        l = 0
        while curr!=None:   #looping till the current pointer points to no value
            curr = curr.next    #increasing the current pointer with the next current pointer value 
            l+=1    #incrementing left pointer 
        curr = head #again assigning the current pointer value with the head of the list node 
        for i in range(l//2):   #looping till the range of the l//2 for middle value
            curr = curr.next    #increasing the current pointer with the next current pointer value as the calculated middle value is right next to the current pointer value.
        
        return curr #returning current pointer value 