class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def build_list_forward(self, values):
        self.head = None

        for value in values:
            new_node = Node(value)

            if self.head is None:
                self.head = new_node
            else:
                current = self.head

                while current.next is not None:
                    current = current.next

                current.next = new_node

    def build_list_backward(self, values):
        self.head = None

        for value in values:
            new_node = Node(value)
            new_node.next = self.head
            self.head = new_node

    def display(self):
        current = self.head
        print("Head", end=" -> ")

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    def delete(self, value):
        if self.head is None:
            return

        if self.head.data == value:
            self.head = self.head.next
            return

        current = self.head

        while current.next is not None:
            if current.next.data == value:
                current.next = current.next.next
                return

            current = current.next

    def remove_all(self, value):
        while self.head is not None and self.head.data == value:
            self.head = self.head.next

        current = self.head

        while current is not None and current.next is not None:
            if current.next.data == value:
                current.next = current.next.next
            else:
                current = current.next

    def display_reverse_recursive(self):
        print("None", end=" <- ")
        self._display_reverse_recursive(self.head)
        print("Head")

    def _display_reverse_recursive(self, node):
        if node is None:
            return

        self._display_reverse_recursive(node.next)
        print(node.data, end=" <- ")

    def display_reverse_nr(self):
        stack = []
        current = self.head

        while current is not None:
            stack.append(current.data)
            current = current.next

        print("None", end=" <- ")

        while len(stack) > 0:
            print(stack.pop(), end=" -> ")

        print("Head")