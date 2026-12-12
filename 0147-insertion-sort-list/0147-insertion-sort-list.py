# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:
        lst = []
        curr = head
        while curr:
            lst.append(curr.val)
            curr = curr.next
            
        n  = len(lst)
        for i in range (1,n):
            j  = i-1
            key = lst[i]
            while (j>=0 and lst[j]>key):
                lst[j+1]=lst[j]
                j-=1
            lst[j+1]  = key

        curr = head
        for i in lst:
            curr.val = i
            curr= curr.next
        return head