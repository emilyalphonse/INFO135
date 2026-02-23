#Task 1
#a)

def hash_function(key, m = 13):
    return key % m

keys = [27, 130]

hash_values = {key: hash_function(key) for key in keys}
for key, hash_val in hash_values.items():
    print(f"Key {key} maps to index {hash_val}")

#b is the correct option


#Task 2

def linear_probing(hash_table, key, m):
    index = key % m

    while hash_table[index] is not None:
        index = (index + 1) % m #move to the next slot

    hash_table[index] = key #places the key in the free slot

def create_hash_table(keys, m): #creates hash table and inserts keys using linear probing
    hash_table = [None] * m #table with empty slots

    for key in keys:
        linear_probing(hash_table, key, m)

    return hash_table

keys = [11, 12, 14, 17, 18, 19, 20, 21, 25]
m = 11

hash_table = create_hash_table(keys, m) #creates the hash table

print(hash_table)
load_factor = len(keys) / m #calculates load factor
print(f"Load Factor: {load_factor:.3f}")

#Q1 - the Load Factor is 0.818
#Q2 - (A) is the correct option



#Task 3

import random
import hashlib as hl

class HashClass:
    def __init__(self, id_num):
        self.id_num = id_num
        self.hashed_number = None

    def hash_it(self): #generates a random number and adds it to the ID number
        salt = random.randint(1, 1000)
        number = salt + self.id_num
        self.hashed_number = hl.sha1(str(number).encode()).hexdigest()
        #hashes the new number

    def print_it(self): #prints the generated hash number
        if self.hashed_number is None:
            self.hash_it()
        print(f"Hashed ID number: {self.hashed_number}")

my_hash = HashClass(11011999)
my_hash.print_it()



#Task 4

def most_frequent_integer(my_list):
    if not my_list:
        return None
    
    my_dict = {}
    for number in my_list:
        if number in my_dict:
            my_dict[number] += 1
        else:
            my_dict[number] = 1

    most_frequent = max(my_dict, key = my_dict.get)
    return most_frequent

my_list = [10, 2, 5, 2, 0, 5, 6, 5, 8, 10]
result = most_frequent_integer(my_list)
print(result)