class Node:
    def __init__(self, data):
        #data is the information we want to store in the node
        self.data = data
        # next is a pointer (or reference) to the next node in the list
        # Initially its None because when we create a node it doesn't point to anything
        self.next = None
#------------------------LINKED LIST CLASS-------------------------
class LinkedList:
    def __init__(self):
        # head is the first node in the list
        # if the list is empty, head will be none
        self.head = None
        # tail is the last node in the list
        # if the list is empty, tail will be none
        # tail is used to make adding new nodes faster
        self.tail = None
        # size keeps track of the number of nodes in the list
        self.size = 1
        
    # check if linked list is empty    
    def is_empty(self):
        return self.head is None
#-------------------------APPEND METHOD------------------------------
    def append(self, data):
    # step 1
        new_node = Node(data)
    # step 2 - if the list is empty, the new node becomes both head and tail
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
            return
        else:
            # step 3 - if the list already has nodes
            # link the current tail to the new node
            self.tail.next = new_node
        # step 4 - move the tail pointer to point to the new node (the new end of the list)
            self.tail = new_node 
        # increment size
        self.size += 1   
#------------------------Traverse Method------------------------------
    def traverse(self):
        print("===============List Contents=================") 
        #if list is empty, let the user know
        if self.is_empty():
            print("Sorry the list is empty")
            return
    # CASE 2: Start from the head and keep following the 'next' until there's no more nodes
    # step 1: create a 'current' marker pointing to the same node as the head
        current = self.head
    # step 2: display data of that node and move to the next node    
        while current != None:
            print(current.data) # print the current node's data
            current = current.next #move to the next node in the chain
# -----------------------INSERT AT POSITION----------------------------
# insert a new node at a specific position (1-based position)
    def insert_at_position(self, position, data):
        #create a node with the data
        new_node = Node(data)
    # case 1: insert at the very beginning of the list(before the head)
        if position == 1:
            if self.is_empty():
                new_node.next = self.head
                self.head = new_node
# if the list was empty, update the tail too
            if self.tail is None:
                self.tail = new_node
            return
# Case 2: Insert somewhere else in the list
        current = self.head
        counter = 1
    # move to the node just before the desired position
        while counter < position - 1:
            current = current.next
            counter += 1
    # insert the new node into the chain
        new_node.next = current.next # step 1: new node points to the next node
        current.next = new_node # step 2: Previous node points to  the new node
        # increment size
        self.size += 1
# Deletes a node from a specific position
    def delete_at_position(self, position):
        # case 1: if list is empty
        if self.is_empty():
            print("list is empty. Nothing to delete")
            return
        #case 2: Deleting the head (first node)
        if position == 1:
            self.head = self.head.next #move head to next node
            # if the list becomes empty, reset the tail as well
            if self.head is None:
                self.tail = None
            # decrement size
            self.size -= 1
            return
        # case 3: Deleting at any other position
        current = self.head
        counter = 1
        #move the node just before the one we want to delete
        while counter < position - 1:
            current = current.next
            counter += 1
        # if deleting the last node, update the tail
        if current.next == self.tail:
            self.tail = current
        # skip over the deleted node
        removing = current.next
        current.next = current.next.next
        # decrement size
        self.size -= 1
        return removing
    
    def get_at_position(self, position):
        if position < 1 or position > self.size:
            return None
        
        if self.is_empty():
            return None
        
        counter = 1
        current = self.head
        while counter < position:
            if current is None:
                return None
            current = current.next
            counter += 1
        
        if current is None:
            return None
            
        return current.data   