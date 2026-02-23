#Task 1
# a) is the correct answer


#Task 2

class QuizGift:
    def __init__(self): #attributes for max points and the gift Sara receives
        self.max_points = 0
        self.gift = ""

    def compute_result(self, set_time, minutes, points, n):
        if n == 0 or set_time == 0: #base case, if there are no question or no time left
            return 0
        
        elif minutes[n - 1] > set_time: #if the question takes too much time we skip it
            return self.compute_result(set_time, minutes, points, n -1)
        
        else:
            new_time = set_time - minutes[n -1]
            incl_result = self.compute_result(new_time, minutes, points, n -1)

            points_with_n = points[n - 1] + incl_result
            points_without_n = self.compute_result(set_time, minutes, points, n - 1)

            return max(points_with_n, points_without_n) #return the best option
        
    def print_result(self, set_time, minutes, points):
        n = len(points) #max points she can get within the set time
        self.max_points = self.compute_result(set_time, minutes, points, n)
        if self.max_points <= 250: #deciding the gift
            self.gift = "a watch"
        elif 250 < self.max_points <= 750:
            self.gift = "a smartphone"
        else:
            self.gift = "a laptop"
        print(f"Maximum points Sara can obtain: {self.max_points}")
        print(f"Sara will receive {self.gift} as a gift")
        
minutes = [15, 20, 40, 50, 20 ,10]
points = [120, 200, 150, 350, 100, 90]
set_time = 100
result = QuizGift()
result.print_result(set_time, minutes, points)



#Task 3

from abc import ABC, abstractmethod
import math as math

class Shape(ABC):
    @abstractmethod
    def compute_area(self): 
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def compute_area(self):
        return self.side * self.side
    
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def compute_area(self):
        return round(math.pi * self.radius * self.radius, 2)
    
class Triangle(Shape):
    def __init__(self, side1, side2, side3):
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3

    def compute_area(self):
        s = ((self.side1 + self.side2 + self.side3) / 2)
        area = math.sqrt(s * (s - self.side1) * (s - self.side2) * (s - self.side3))
        return area
    
print()
my_square = Square(4)
my_circle = Circle(2)
my_triangle = Triangle(2, 2, 3)



#Task 4

class House:
    count = 0

    def __init__(self, owner, condition, price):
        self.owner = owner
        self.condition = condition
        self.price = price
        self.cost = 0
        self.sold = False
        House.count += 1

    def sell(self, new_owner):
        self.owner = new_owner
        self.sold = True
        House.count -= 1
        print(f'House sold! Profit {self.price}')

    def change_price(self, new_price):
        if self.sold == True:
            print("House has been sold1")
        else:
            self.price = new_price

    def renovate(self, expense, new_condition):
        self.cost = self.cost + expense
        self.condition = new_condition
        print("House renovated!")

    def print_info(self):
        print(f'Owner: {self.owner}, Condition: {self.condition}, Price: {self.price}')

print()
my_house = House('Emily Alphonse', 'Good', '2.2')
my_house.print_info()

my_house.renovate(0.2, 'Excellent')
my_house.sell('John Williams')

my_house.print_info()

        

