from singly_linked_list import SinglyLinkedList


def forward_list_test():
    print("---- Build a forward list ----")

    numbers = [10, 20, 30, 40, 50]
    linked_list = SinglyLinkedList()

    linked_list.build_list_forward(numbers)
    linked_list.display()

    print("Delete the first node:", end=" ")
    linked_list.delete(10)
    linked_list.display()

    print("Delete the last node:", end=" ")
    linked_list.delete(50)
    linked_list.display()

    print("Delete the interior node:", end=" ")
    linked_list.delete(30)
    linked_list.display()


def backward_list_test():
    print("---- Build a backward list ----")

    numbers = [10, 20, 30, 40, 50]
    linked_list = SinglyLinkedList()

    linked_list.build_list_backward(numbers)
    linked_list.display()

    print("Delete the first node:", end=" ")
    linked_list.delete(50)
    linked_list.display()

    print("Delete the last node:", end=" ")
    linked_list.delete(10)
    linked_list.display()

    print("Delete the interior node:", end=" ")
    linked_list.delete(30)
    linked_list.display()


def reverse_print_test():
    print("---- Non-recursive reverse print test----")

    numbers = [10, 20, 30, 40, 50]
    linked_list = SinglyLinkedList()

    linked_list.build_list_forward(numbers)

    print("Insertion order:", end=" ")
    linked_list.display()

    print("Reverse order recursive:", end=" ")
    linked_list.display_reverse_recursive()

    print("Reverse order non-recursive:", end=" ")
    linked_list.display_reverse_nr()


def remove_all_test():
    print("---- Remove all test ----")

    numbers = [1, 2, 4, 6, 1, 3, 6]
    linked_list = SinglyLinkedList()

    linked_list.build_list_forward(numbers)
    linked_list.display()

    print("Removing 1 and all duplicates:", end=" ")
    linked_list.remove_all(1)
    linked_list.display()

    print("Removing 6 and all duplicates:", end=" ")
    linked_list.remove_all(6)
    linked_list.display()


def main():
    forward_list_test()
    backward_list_test()
    reverse_print_test()
    remove_all_test()


if __name__ == "__main__":
    main()