# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        result = ListNode()
        curr = result

        h1 = list1
        h2 = list2


        while h1 and h2:
            while h1 and h2 and h1.val <= h2.val:
                curr.next = ListNode(val=h1.val)
                curr = curr.next
                h1 = h1.next

            if h1 and h2 and h1.val <= h2.val:
                curr.next = ListNode(val=h2.val)
                curr = curr.next 

            while h1 and h2 and h2.val <= h1.val:
                curr.next = ListNode(val=h2.val)
                curr = curr.next
                h2 = h2.next

            if h1 and h2 and h2.val <= h1.val:
                curr.next = ListNode(val=h1.val)
                curr = curr.next
            

        if h2:
            curr.next = h2 

        if h1 :
            curr.next = h1


        return result.next


            

           