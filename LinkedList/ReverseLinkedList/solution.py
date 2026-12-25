from typing import Optional

class ListNode: 
    def __init__(self, val=0, next=None):
        self.val = val 
        self.next = next 


def reverseList(head: Optional[ListNode]) -> Optional[ListNode]: 
    prev = None 
    current = head 
    next_node = None
    while current is not None: 
        next_node = current.next 
        current.next = prev 
        prev = current 
        current = next_node
    return prev
    

head = ListNode(0)
head.next = ListNode(1)
head.next.next = ListNode(2)


print(reverseList(head))