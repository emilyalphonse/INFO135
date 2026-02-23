#Task 1
#The correct set is d)


#Task 2
#The correct answer is 1), the total distance is 19



#Task 3
#creating a code that finds every possible solution for the N Queen problem
COLUMNS = 'abcde'
NUM_QUEENS = len(COLUMNS)
ACCEPT = 1
CONTINUE = 2
ABANDON = 3

def extend(partial_sol):
    results = []
    row = len(partial_sol) + 1

    for column in COLUMNS:
        new_solution = list(partial_sol)
        new_solution.append(column + str(row))
        results.append(new_solution)

    return results

def examine(partial_sol):
    for i in range(len(partial_sol)):
        for j in range(i + 1, len(partial_sol)):

            if attacks(partial_sol[i],
                    partial_sol[j]):
                return ABANDON
    if len(partial_sol) == NUM_QUEENS:
        return ACCEPT
    else:
        return CONTINUE

def attacks(p1, p2):
    column1 = COLUMNS.index(p1[0]) + 1
    row1 = int(p1[1])

    column2 = COLUMNS.index(p2[0]) + 1
    row2 = int(p2[1])

    return (row1 == row2 or
            column1 == column2 or
            abs(row1-row2) == abs(column1-column2))

def solve(partial_sol):
    exam = examine(partial_sol)

    if exam == ACCEPT:
        print(partial_sol)

    elif exam != ABANDON:
        for p in extend(partial_sol):
            solve(p)

#this function checks if a given solution is valid
def is_solution(candidate_solution):
    for i in range(len(candidate_solution)):
        for j in range(i + 1, len(candidate_solution)):
            if attacks(candidate_solution[i], candidate_solution[j]):
                return "Invalid"
    return "Valid"

candidate_solution_1 = ['a1', 'c2', 'e3', 'b4', 'd5']
candidate_solution_2 = ["a1", "b2", "c3", "d4", "e5"]

print(f'Candidate Solution 1: {is_solution(candidate_solution_1)}')
print(f'Candidate Solution 2: {is_solution(candidate_solution_2)}')




#Task 4

class Graph:
    def __init__(self):
        self.graph = {}

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, from_vertex, to_vertex):
        if from_vertex not in self.graph:
            self.graph[from_vertex] = []
        if to_vertex not in self.graph:
            self.add_vertex(to_vertex)
        self.graph[from_vertex].append(to_vertex)

    def print_graph(self):
        for vertex, edges in self.graph.items():
            print(vertex + ": " + str(edges))

    def remove_vertex(self, vertex): #function to remove the vertex
        if vertex in self.graph: #removes the vertex itself from the graph
            del self.graph[vertex]

            for v in self.graph: #remove references to the vertex
                if vertex in self.graph[v]:
                    self.graph[v].remove(vertex) #removes it from the list

#making a graph to test with
g = Graph()
g.add_vertex("A")
g.add_vertex("B")
g.add_edge("A", "B")
g.add_edge("B", "C")
g.add_edge("C", "A")

g.print_graph()

print("\nRemoving vertex B")
g.remove_vertex("B")
g.print_graph()
