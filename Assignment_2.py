#Task 1

def selection_sort_three_passes(my_list):
    size = len(my_list)

    for pass_num in range(3):
        minimum_index = pass_num
        for i in range(pass_num + 1, size):
            if my_list[i] < my_list[minimum_index]:
                minimum_index = i
        my_list[pass_num], my_list[minimum_index] = my_list[minimum_index], my_list[pass_num]


    return my_list

my_list = [1502, 1560, 1600, 1540, 100, 1660, 1700, 2024]
sorted_list = selection_sort_three_passes(my_list)
print(sorted_list)


#After three passes, this is the list: 
#[100, 1502, 1540, 1600, 1560, 1600, 1700, 2024] 




#Task 2

def bubble_sort_three_passes(my_list2):
    size = len(my_list2)

    for i in range(3):
        for j in range(0, size - i - 1):
            if my_list2[j] > my_list2[j + 1]:
                temp = my_list2[j]
                my_list2[j] = my_list2[j + 1]
                my_list2[j + 1] = temp
    return my_list2

my_list2 = [400, 10, 210, 160, 70, 220, 280, 380, 180, 260, 540]
sorted_list2 = bubble_sort_three_passes(my_list2)
print(sorted_list2)

#After three passes, this is the list:
#[10, 70, 160, 210, 220, 180, 260, 280, 380, 400, 540]




#Task 3

def sort_and_rem_dup(liste):
    size = len(liste)
    
    #bubble sort algorithm to sort the list in the right order
    for i in range(size):
        for j in range(0, size - i - 1):
            if liste[j] > liste[j + 1]: #switches the placement if they are in wrong order
                temp = liste[j]
                liste[j] = liste[j + 1]
                liste[j + 1] = temp

    sorted_list = [] #creates an empty list
    for element in liste:
        if element not in sorted_list: #removes duplicates
            sorted_list.append(element) #adds elements to new list

    return sorted_list #returns the sorted list without duplicates

liste = [5, 4, 3, 2, 1, 2, 3, 4, 5]
new_list = sort_and_rem_dup(liste)
print(new_list)




#Task 4

#Creates a Stack class that uses a list to save the letters in the words
class Stack: 
    def __init__(self):
        self.items = [] #creates an empty list

    def is_empty(self):
        return len(self.items) == 0 #checks if the stack is empty
    
    def push(self, item):
        self.items.append(item) #adds the elements

    def pop(self):
        if self.is_empty():
            return None #returns None if the stack is empty
        return self.items.pop() #removes and returns the top element


#Creates a Queue class to put the elements in
class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0 #checks if the queue is empty
    
    def enqueue(self, item):
        self.items.append(item) #adds elements at the end of the queue

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0) #removes and returns the first element


def check_palindrome(word):
    word = word.lower()
    stack = Stack() #creates a stack
    queue = Queue() #creates a queue
    
    #Adds all letters in both stack and queue
    for letter in word:
        stack.push(letter) #adds letters in the stack
        queue.enqueue(letter) #adds letters to the queue

    #Compares letters in the stack and in the queue
    #Queue has the letters in FIFO order, while stack has letters in LIFO order
    while not stack.is_empty():
        if stack.pop() != queue.dequeue(): #If letters are not alike, then the word is not a palindrome
            return "Not Palindrome"
        
    return "Palindrome"


result = check_palindrome("hello")
print(result)

result = check_palindrome("civic")
print(result)







