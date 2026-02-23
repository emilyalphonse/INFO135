#TASK 1
#a) and b) 
import math
italian = 102400
french = 480000

italian_steps = math.ceil(math.log2(italian))
french_steps = math.ceil(math.log2(french))

print(f'Italian steps: {italian_steps}')
print(f'French steps: {french_steps}')

#Italian: 17
#French: 19




#TASK 2
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None #next points to the next node in the list

# The Node class is used to represent indivdual elements in the linked list
# This was just to test if my code works

class LinkedList:
    def __init__(self):
        self.head = None #points to the first node og the linked list

    
    def print_list(self):
        current = self.head

# The while loop is used to traverse the list until the end
        while current:
            print(current.data) #prints the current node
            current = current.next #moves to the next node





#TASK 3
def reverse_list(my_list):
    stack = [] #creating an empty stack
    for item in my_list:
        stack.append(item) #putting alle elements of the list in the stack

    reversed_list = [] #creating an empty list for the reversed elements
    while stack:
        reversed_list.append(stack.pop())
#I removed elements with .pop and added them to the reversed_list

    return reversed_list

my_list = [1, 2, 3, 4, 5]
print(reverse_list(my_list))




