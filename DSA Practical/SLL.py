
# Singly Linear Linked List

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, new_node):
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head
            while(temp.next):
                temp = temp.next
            temp.next = new_node

    def insert(self, new_node, pos):
        if pos == 1:
            new_node.next = self.head
            self.head = new_node
        else:
            p = 1
            temp = self.head
            while(p != pos-1):
                temp = temp.next
                p += 1
            new_node.next = temp.next
            temp.next = new_node

    def delete(self, value):
        if self.head == None:
            print("List is empty")
            return

        temp = self.head
        prev = None

        if temp.data == value:
            self.head = self.head.next
        else:
            while(temp and temp.data != value):
                prev = temp
                temp = temp.next

                if temp == None:
                    print("Value is not present in the list")
                    return

            prev.next = temp.next
            temp = None

    def count(self):
        c = 0
        temp = self.head

        while(temp):
            c += 1
            temp = temp.next

        print("Total nodes:", c)

    def reverse(self):
        prev = None
        temp = self.head

        while(temp):
            next_node = temp.next
            temp.next = prev
            prev = temp
            temp = next_node

        self.head = prev

    def print(self):
        print("List elements:")
        temp = self.head

        while(temp):
            print(temp.data, end=" ")
            temp = temp.next
        print()


list1 = LinkedList()

n1 = Node(10)
n2 = Node(20)

list1.append(n1)
list1.append(n2)
list1.append(Node(30))
list1.append(Node(40))
list1.append(Node(55))
list1.append(Node(65))

list1.print()
list1.count()

list1.insert(Node(34), 7)
list1.print()
list1.count()

list1.delete(65)
list1.print()
list1.count()

list1.reverse()
print("Reversed List:")
list1.print()
