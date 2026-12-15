# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
            dummy = ListNode(0)
            tail = dummy

            while True:
                min_index = -1

                # Find the minimum current node
                for i in range(len(lists)):
                    if lists[i] is not None and (
                        min_index == -1 or
                        lists[i].val < lists[min_index].val
                    ):
                        min_index = i

                if min_index == -1:
                    break

                tail.next = lists[min_index]
                tail = tail.next

                lists[min_index] = lists[min_index].next

            return dummy.next