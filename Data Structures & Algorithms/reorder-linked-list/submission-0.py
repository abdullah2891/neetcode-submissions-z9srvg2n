# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    '''
    [2,4,6,8,10]
    [10, 8, 6, 4, 2]

    [2,10,4,8,6]
    '''
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast , slow = head, head


        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next



        curr = slow 
        prev = None 


        while curr:
            front = curr.next
            curr.next = prev
            prev = curr
            curr = front

        
        first , second = head, prev 


        while second and second.next:
            front = first.next
            second_front = second.next

            first.next = second
            second.next = front

            first = front
            second = second_front


        

        

    


            
            