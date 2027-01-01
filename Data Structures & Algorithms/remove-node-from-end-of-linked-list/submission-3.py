# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length_list = 0
        c = head

        while c:
            length_list+= 1 
            c = c.next

        counter = 0
        result = ListNode()
        curr_result = result
        curr = head

        while curr:
            if counter == length_list - n:
                curr = curr.next
                counter += 1 

            if curr is None:
                break

            curr_result.next = ListNode(curr.val)
            curr = curr.next
            curr_result = curr_result.next
            counter += 1 


        return result.next