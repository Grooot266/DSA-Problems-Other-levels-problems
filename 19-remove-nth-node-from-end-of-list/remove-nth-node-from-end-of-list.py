# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        #linked list or two pointer : fast and slow pointer methods
        p1, p2 = head, head #initial pointers with head of list node
        for i in range(n):  #looping till the nth range
            p2 = p2.next    #incresing p2 pointer in the list node

        if p2==None:    #if p2 pointer reached to the null then removing the head of the list node
            return head.next    #returning the next head value of the List node
             
        while p2.next != None:    #now increasing p1 and p2 pointer till the p2's next node value is null 
            p2 = p2.next
            p1 = p1.next

        p1.next = p1.next.next #Now removing the nth node by place the p1's next node value to it's next of next node value so it will remove the nth position node value

        return head #returning the head node value 

