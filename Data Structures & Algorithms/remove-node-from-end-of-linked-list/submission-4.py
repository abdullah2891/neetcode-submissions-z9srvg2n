# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow=fast=head

        curr_slow = slow 
        curr_fast = fast
        counter = 0

        # we want to stop where next is the target node 
        while counter < n:
            curr_fast = curr_fast.next
            counter += 1 

        result = ListNode()
        curr_result = result
        while curr_fast:
            curr_result.next = ListNode(curr_slow.val)
            curr_result = curr_result.next
            curr_slow = curr_slow.next
            curr_fast = curr_fast.next


        curr_slow = curr_slow.next 
        curr_result.next = curr_slow


        return result.next