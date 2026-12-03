# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        # linked list or two pointer : fast and slow pointer methods
        curr , prev, nxt = head, None, None #initialized pointers by none and current node pointer to head node value

        while curr != None: #Looping till the curr node value reached to the Null 
            nxt = curr.next #now the nxt pointer node will points to curr's next node value
            curr.next = prev    #curr's next node points to the prev node value
            prev = curr #prev pointer node will become the curr's node
            curr = nxt  #Curr's node will points to the next node value
        #this loop will reversed this linked list 
        head = prev #new head will be prev node
        return head #returning reversed linked list 
