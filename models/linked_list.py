from models.node import Node

class LinkedList:
    def __init__(self):
        self.head = None

    def __str__(self):
        return " -> ".join(map(str, self)) if self.head else "Порожній"

    def __iter__(self):
        current = self.head
        while current:
            yield current.data
            current = current.next

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def reverse_list(self):
        prev, current = None, self.head
        while current:
            next_node = current.next
            current.next = prev
            prev, current = current, next_node
        self.head = prev

    @staticmethod
    def find_middle(head: Node) -> Node:
        """Повертає середній вузол списку (для merge sort)."""
        if not head or not head.next:
            return head
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    @staticmethod
    def merge_sorted(left: 'LinkedList', right: 'LinkedList') -> 'LinkedList':
        result = LinkedList()
        dummy = Node(0)
        current = dummy
        l, r = left.head, right.head

        while l and r:
            if l.data <= r.data:
                current.next, l = l, l.next
            else:
                current.next, r = r, r.next
            current = current.next

        current.next = l or r
        result.head = dummy.next
        return result

    def sort(self):
        if not self.head or not self.head.next:
            return self

        middle = LinkedList.find_middle(self.head)
        right = LinkedList()
        right.head = middle.next
        middle.next = None

        left = LinkedList()
        left.head = self.head

        left_sorted = left.sort()
        right_sorted = right.sort()

        return LinkedList.merge_sorted(left_sorted, right_sorted)
