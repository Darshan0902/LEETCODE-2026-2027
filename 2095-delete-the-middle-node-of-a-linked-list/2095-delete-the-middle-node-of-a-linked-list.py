# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        count = 0
        current = head
        previous = None
        while current:
            count+=1
            current=current.next
        if count == 1:
            return None
        middle = count // 2 
        current = head
        previous = None
        for i in range(middle):
            previous = current
            current = current.next
        previous.next = current.next
        return head