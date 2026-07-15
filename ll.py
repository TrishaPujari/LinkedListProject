class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def Mid_value(head):
    slow=head
    fast=head

    while fast is not None and fast.next is not None:
        fast=fast.next.next
        slow=slow.next

    return slow
# Create nodes
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

print("Hello git")

mid=Mid_value(head)
print(mid.data)