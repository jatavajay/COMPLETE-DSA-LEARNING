# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:        
        res = []
        for lst in lists:
            curr = lst
            while curr:
                res.append(curr.val)
                curr = curr.next

        res.sort()
        dummy = ListNode()
        curr = dummy

        for val in res:
            curr.next = ListNode(val)
            curr = curr.next

        return dummy.next