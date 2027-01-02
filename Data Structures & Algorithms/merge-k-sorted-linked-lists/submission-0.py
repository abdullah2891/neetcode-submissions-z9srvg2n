# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from heapq import heapify, heappush, heappop

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        heapify(heap)

        for index, l in enumerate(lists):
            if l:
                heappush(heap,(l.val, index, l))
        
        response = ListNode()
        curr = response

        while heap:
            _,index, node = heappop(heap)

            curr.next = ListNode(val=node.val)
            curr = curr.next
            node = node.next
            if node:
                heappush(heap, (node.val, index, node))
 


        return response.next