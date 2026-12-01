class Solution(object):
    def mergeKLists(self, lists):
        values = []

        for head in lists:
            while head:
                values.append(head.val)
                head = head.next

        values.sort()

        dummy = ListNode(0)
        curr = dummy

        for value in values:
            curr.next = ListNode(value)
            curr = curr.next

        return dummy.next