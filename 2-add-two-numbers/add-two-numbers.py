# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        #Linked list
        dum_list = ListNode() #Initialize dummy node
        ans = dum_list  #assigning ans node to dummy node
        total = carry = 0 #intializing variable to 0 

        while l1 or l2 or carry : #Traversing until l1 node, l2 node or carry contains a value
            total = carry #Assigning total to point carry value
            #Calculating sum 
            if l1:  
                total += l1.val
                l1 = l1.next
            if l2:
                total += l2.val
                l2 = l2.next
            
            # Extracting the digits
            num = total % 10 
            carry = total // 10

            #Creating new node  
            dum_list.next = ListNode(num)
            dum_list = dum_list.next

        return ans.next #returning final ans linked list



        