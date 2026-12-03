from collections import deque
import random
import matplotlib.pyplot as plt

#Undirected graph using an adjacency list
class Graph:

    def __init__(self, n):
        self.adj = {}
        for i in range(n):
            self.adj[i] = []

    def are_connected(self, node1, node2):
        return node2 in self.adj[node1]

    def adjacent_nodes(self, node):
        return self.adj[node]

    def add_node(self):
        self.adj[len(self.adj)] = []

    def add_edge(self, node1, node2):
        if node1 not in self.adj[node2]:
            self.adj[node1].append(node2)
            self.adj[node2].append(node1)

    def number_of_nodes():
        return len()
    
    #added this method
    def get_size(self):
        return len(self.adj)


#Breadth First Search
def BFS(G, node1, node2):
    Q = deque([node1])
    marked = {node1 : True}
    for node in G.adj:
        if node != node1:
            marked[node] = False
    while len(Q) != 0:
        current_node = Q.popleft()
        for node in G.adj[current_node]:
            if node == node2:
                return True
            if not marked[node]:
                Q.append(node)
                marked[node] = True
    return False


#Depth First Search
def DFS(G, node1, node2):
    S = [node1]
    marked = {}
    for node in G.adj:
        marked[node] = False
    while len(S) != 0:
        current_node = S.pop()
        if not marked[current_node]:
            marked[current_node] = True
            for node in G.adj[current_node]:
                if node == node2:
                    return True
                S.append(node)
    return False

#DFS2
# My approach is similar to DFS, but we keep track of the predecessor of each node
# And when we find node2 we can create the path by following the predecessors back to node1.
# We also have to check if node2 is adjacent to node1, because in that case itll never be added to the stack

def DFS2(G, node1, node2):

    # check if the nodes are the same, then we return only the first node
    if node1 == node2:
        return [node1]
    
    # we create a stack wirh the first node
    S = [node1]

    # create dictionary to see which nodes are marked
    # mark the first node as visited 
    marked = {}
    for node in G.adj:
        marked[node] = False

    #create a dictionary for predecessor of each node
    pred = {}

    # while the stack is not empty
    while len(S) != 0:
        #we pop the last node in stack
        this_node = S.pop()

        #if this node is not marked
        if not marked[this_node]:
            #we mark it as visited
            marked[this_node] = True

            #for each adjacent node:
            for node in G.adj[this_node]:

                # if the node isnt marked and isnt in the stack
                if not marked[node] and node not in S:
                    # We set the predecessor of the node to be the current node
                    # this allows us to create a path at the end
                    pred[node] = this_node
                
                # if the node is node 2 (we have a path)
                if node == node2:
                    
                    #We check if node2 is not in pred, if it isnt, we set its predecessor to be the current node. 
                    # This is because if node2 is adjacent to node1 then itll never be added to the stack
                    if node2 not in pred:
                        pred[node2] = this_node
                    
                    # We construct the path by following the predecessors back to node1
                    path = [node2]
                    while path[-1] != node1:
                        path.append(pred[path[-1]])
                    #reverse the path to get it in the correct order and return it
                    path.reverse()
                    return path
                # if the node is not marked, we add it to the stack (done after checking if its node2 because if node2 is adjacent to node1, then itll never be added to the stack)
                S.append(node)
                    
#BFS2
#My approach is similar to BFS but like DFS2 we keep track of the predecessors
# When we find node2 we can create the path by following the predecessors back to node1
# We also have to check if node2 is adjacent to node1, because in that case itll never be added to the queue

def BFS2(G, node1, node2):

    # First we check if the nodes are the same, then we return only the first node
    if node1 == node2:
        return [node1]
    
    # We start the queue with the first node, and we mark it as visited
    Q = deque([node1])

    # We create a dictionary to keep track of which nodes have been visited, and we mark the first node as visited. Similar to BFS.
    marked = {node1 : True}
    for node in G.adj:
        if node != node1:
            marked[node] = False
    
    # This dictionary keeps track of the predecessor of each node
    # this is help construct the path at the end, if we find node2
    pred = {}

    #make sure to check the queue isnt empty
    while len(Q) != 0:
        # we pop the first node in the queue
        this_node = Q.popleft()
        #here we check all the adjacent nodes of the current node, and if they havent been marked, we mark them, 
        # Then we add them to the queue, and set their predecessor to be the current node
        for node in G.adj[this_node]:
            if not marked[node]:
                marked[node] = True
                pred[node] = this_node
                Q.append(node)

                # if the node we just added to the queue is node2, then we can construct the path by following the predecessors back to node1
                # We return the path in the correct order by reversing it at the end
                if node == node2:
                    path = [node2]
                    while path[-1] != node1:
                        #here we are appending the pred of last node
                        path.append(pred[path[-1]])
                    path.reverse()
                    return path
    return []

#DFS3
# Very similar to DFS2, but we need to get all paths to chosen node
# we should just return the full predecessor dictionary

def DFS3(G, node1):

    # create a stack with the first node
    S = [node1]

    # marked dicttionary with first node marked as visited
    marked = {}
    for node in G.adj:
        marked[node] = False

    # create predecessor dictionary
    pred = {}

    # while the stack is not empty
    while len(S) != 0:

        # pop the last node in the stack
        this_node = S.pop()

        # if the node is not marked
        if not marked[this_node]:
            # mark it
            marked[this_node] = True

            # check its neighbors if they are not marked
            # we set their predecessor to be the current node and add them to the stack
            for node in G.adj[this_node]:
                if not marked[node]:
                    if node not in pred:
                        pred[node] = this_node
                    # add to stack 
                    S.append(node)
    #return the predecessor dictionary  
    return pred

#BFS3
# This is very similar to BFS2
# We need to get all paths to chosen node
# we should just return the full predecessor dictionary

def BFS3(G, node1):

    # We start the queue with the first node, and we mark it as visited
    Q = deque([node1])

    marked = {node1 : True}
    for node in G.adj:
        if node != node1:
            marked[node] = False

    # create predeccesor dictionary 
    pred = {}

    # make sure to check the queue isnt empty
    while len(Q) != 0:
        # we pop the first node in the queue
        this_node = Q.popleft()

        # for each adjacent node
        for node in G.adj[this_node]:
            # if node isnt marked yet
            if not marked[node]:
                #mark the node, set its predecessor to be the current node, and add it to the queue
                marked[node] = True
                pred[node] = this_node
                Q.append(node)
    # return the full predecessor dictionary 
    return pred

#Connected
# a graph is considered connect if we can reach all the nodes form a given node
def is_connected(G):

    # if no nodes, we just say true
    if len(G.adj) == 0:
        return True

    # pick first node
    start = list(G.adj.keys())[0]

    # use BFS3 to get all reachable nodes
    pred = BFS3(G, start)

    # if number of reachable nodes + start is equal to total nodes
    # then it is connected
    if len(pred) + 1 == len(G.adj):
        return True
    return False

#Cycles
def has_cycle(G):

    markedNodes = {}
    for node in G.adj:
        markedNodes[node] = False

    # we check every component
    for start in G.adj:
        if not markedNodes[start]:
            S = [(start, -1)]  # (node, parent) pairs
            while len(S) != 0:
                current, parent = S.pop()

                if not markedNodes[current]:
                    markedNodes[current] = True

                    for neighbor in G.adj[current]:
                        if not markedNodes[neighbor]:
                            S.append((neighbor, current))
                        # if neighbor visited and not parent then cycle
                        elif neighbor != parent:
                            return True
    return False

#------------------Experiment 1--------------------

#we first create a creatrandomgraph function to create random graphs for our experiments:

#We import random to help us create random graphs
import random

def create_random_graph(i, j):

    # The maximum number of edges in an undirected graph with i nodes is i choose 2, which is i*(i-1)//2
    # This is calculated below
    max_edges = i*(i-1)//2

    #Check if the number of edges we want is greater than max edges possible
    if j > max_edges:
        #raise an error
        raise ValueError("Too many edges for the number of nodes")
    
    # We create a graph with i nodes and no edges
    G = Graph(i)

    #Create edges added variable to keep track of how many edges we have added, we want to add j edges
    edges_added = 0

    # We keep adding random edges until we have added j edges
    while edges_added < j:
        # We randomly connect 2 nodes
        # We use random.randint to get a random integer between 0 and i-1
        node1 = random.randint(0, i-1)
        node2 = random.randint(0, i-1)
        # if the nodes are the same, we skip because we dont want self loops
        if node1 == node2:
            continue
        # if the nodes are not already connected
        if not G.are_connected(node1, node2):
            # We can connect them
            G.add_edge(node1, node2)
            #increment edges added
            edges_added += 1
    return G

# We can now proceed with experiment 1:
import matplotlib.pyplot as plt

def experiment1():

    n = 100 # fixed number of nodes
    m = 100 # number of graphs per edge

    max_edges = n*(n-1)//2

    #Here we create a list of edges
    #start at 0
    #we have a step of 5 (increasing by 5 edges each time)
    #we have a maximum of 2n edges or the maximum number of edges possible whichever is smaller
    #these are then put into a list
    edges = list(range(0, min(200, max_edges) + 1, 5))

    prob = [] # list to store probabilities

    # we go through each edge number
    for j in edges:

        # cycle counter
        cycles = 0

        # for each edge number we create m random graphs
        for _ in range(m):
            G = create_random_graph(n, j)

            #use has_cycle function and increment if graph does have
            if has_cycle(G):
                cycles += 1 
        #calculate the probability of a cycle for one edge number
        probability = cycles / m
        #append the probability to the probability list
        prob.append(probability)

    # Plotting the results
    plt.plot(edges, prob)
    plt.xlabel('Number of Edges')
    plt.ylabel('Probability of Cycle')
    plt.title('Probability of Cycle vs Number of Edges')
    plt.ylim(0, 1.1)
    plt.xlim(0, min(n * 2, max_edges))
    plt.grid()
    plt.savefig('experiment1')  # Save the figure as a PNG file
    plt.show()

#---------------Experiment 2---------------

# we test probability graph is connected
# fix number of nodes at 100, and number of runs at 100
# a maximum of 1000 edges is set because after a certain point the graph is almost always connected
# we have a step of 5 values

def experiment2():

    nodes = 100
    runs = 100

    edge_values = []
    probabilities = []

    max_edges = nodes * (nodes - 1) // 2

    # we skip some values to make it faster
    for edges in range(0, min(1000, max_edges + 1), 5):

        connected_count = 0

        for r in range(runs):

            G = create_random_graph(nodes, edges)

            if is_connected(G):
                connected_count += 1

        prob = connected_count / runs

        edge_values.append(edges)
        probabilities.append(prob)

    # plotting
    plt.plot(edge_values, probabilities)
    plt.xlabel("Number of Edges")
    plt.ylabel("Probability Graph is Connected")
    plt.xlim(0, 1000)
    plt.title("Experiment 2: Edges vs Connected Probability")
    plt.savefig('experiment2')  # Save the figure as a PNG file

#-------------------------------part 2 --------------------

#Use the methods below to determine minimum vertex covers

def add_to_each(sets, element):
    copy = sets.copy()
    for set in copy:
        set.append(element)
    return copy

def power_set(set):
    if set == []:
        return [[]]
    return power_set(set[1:]) + add_to_each(power_set(set[1:]), set[0])

def is_vertex_cover(G, C):
    for start in G.adj:
        for end in G.adj[start]:
            if not(start in C or end in C):
                return False
    return True

def MVC(G):
    nodes = [i for i in range(G.get_size())]
    subsets = power_set(nodes)
    min_cover = nodes
    for subset in subsets:
        if is_vertex_cover(G, subset):
            if len(subset) < len(min_cover):
                min_cover = subset
    return min_cover

#--------------------VC Approximation Functions----------

#Helpers
# This function copies the graphs edges to new graph
def graph_copy(G):
    
    #create new graph with same number of nodes
    H = Graph(G.get_size())
    
    #we go through each edge in G
    for u in G.adj:
        # we go through each adjacent node of u to get the edges
        for v in G.adj[u]:
            #if u < v, we add the edge to H
            if u < v:
                H.add_edge(u, v)
                
    return H

#this helper function returns list of all edges in graph
def edge_of(G):
    
    #set edges as empty list
    #seen is a set to keep track of edges we have already added
    edges = []
    seen = set()
    
    #we go through each edge in G
    for u in G.adj:
        for v in G.adj[u]:
            # we check if u < v to avoid adding the same edge twice (since its undirected)
            if u < v:
                a, b = (u, v)
            # if v < u, we add the edge in the opposite order (v, u)
            else: 
                v, u
            # we check if the edge has not already been added to the list of edges
            if (a, b) not in seen:
                #add to seen set and add the edge to the list of edges
                seen.add((a,b))
                edges.append((a,b))
                
    return edges

# This helper function removes all edges incident to vertex
def remove_inc_edges(G, v):
    
    # we get a list of adjacent nodes to v
    neigh = list(G.adj[v])
    
    # for each neighbor of v
    for u in neigh:
        #check if v is adjacent to u and remove if it is
        if v in G.adj[u]:
            G.adj[u].remove(v)
    # after we remove v we can clear list of adjacent nodes
    G.adj[v].clear()
    
#simple helper function to return the degree of a vertex in a graph
def degree(G, v):
    return len(G.adj[v])


#-------------------------Approximations----------------

def approx1(G):
    #we create a copy of the graph so we dont modify the original graph 
    H = graph_copy(G)
    # start with empty set
    C = []
    # go through all edges
    while len(edge_of(H)) > 0:
        # we find vertex with highest degree in H
        v = max(H.adj.keys(), key=lambda x: degree(H, x))
        # Add v to c 
        # checks if v is not already in C (if not we continue and do step 2 again)
        if v not in C:
            C.append(v)
        # remove all incident edges using helper
        remove_inc_edges(H, v)
        
    return C 


def approx2(G):
    # start with empty set
    C = []
    # get list of all nodes in graph
    nodes = list(G.adj.keys())
    
    #we check if C is vertex cover and if not we go into the loop
    while not is_vertex_cover(G, C):

        # we get a list of all nodes that are not in C
        # these are the choices we have to add to C
        choices = [v for v in nodes if v not in C]

        # we should have a break in case no choices left
        if not choices:    
            break

        # selcet a random vertex from the choices and add it to C
        v = random.choice(choices)
        C.append(v)

    return C

def approx3(G):
    # start with empty set
    H = graph_copy(G)
    # set is used to avoid duplicates
    C = set()
    
    #while true loop
    while True:
        #get the list of edges in H using helper function
        E = edge_of(H)
        # if no edges left we break loop
        if not E:
            break
        # Select random edge (u, v)
        u, v = random.choice(E)
        # add u and v to C
        C.add(u)
        C.add(v)
        # remove incident edges
        remove_inc_edges(H, u)
        remove_inc_edges(H, v)
        
    return list(C)

#-----------------VC Experiments--------------------

# this is the experiment for expected performance vs edges

def experiment3():
    # we have 8 nodes fixed as MVC is very slow and we want to be able to run enough trials to get good results
    n = 8
    # we have 1000 trials per edge number to get good results
    trials = 1000
    # here we have the m values
    # its important to note we cannot have m = 30 here as the maximum number of edges in a graph with 8 nodes is 28 (8 choose 2)
    m_values = [1, 5, 10, 15, 20, 25, 28]  # 28 is max for n=8

    #set up ratios
    ratios1 = []
    ratios2 = []
    ratios3 = []

    #for each m in list
    for m in m_values:
        sum_mvc = 0
        sum_a1 = 0
        sum_a2 = 0
        sum_a3 = 0

        # we run trials number of times for each m to get good results
        for _ in range(trials):
            #create graph
            G = create_random_graph(n, m)
            #calc MVC and approxs
            mvc = MVC(G)
            a1 = approx1(G)
            a2 = approx2(G)
            a3 = approx3(G)

            # sum the sizes of the vertex covers to calculate expected performance ratio at the end
            sum_mvc += len(mvc)
            sum_a1 += len(a1)
            sum_a2 += len(a2)
            sum_a3 += len(a3)

        # calc ratios for expected performance and append to lists
        r1 = sum_a1 / sum_mvc
        r2 = sum_a2 / sum_mvc
        r3 = sum_a3 / sum_mvc

        ratios1.append(r1)
        ratios2.append(r2)
        ratios3.append(r3)

    # Ploting
    plt.plot(m_values, ratios1, label="approx1 / MVC")
    plt.plot(m_values, ratios2, label="approx2 / MVC")
    plt.plot(m_values, ratios3, label="approx3 / MVC")
    plt.xlabel("Number of edges (m)")
    plt.ylabel("Expected performance ratio")
    plt.title("Number of edges vs Expected Performance")
    plt.grid(True)
    plt.legend()

    plt.savefig("experiment3")
    plt.show()

# in this experiment we test expected performance vs number of nodes, using a fixed density
def experiment4():
    trials = 1000             
    n_values = [5, 6, 7, 8, 9, 10]   # We have kept the n values small
    density = 0.5             # Here we use a fixed density of 0.5 meaning we want to have about half of the possible edges in the graph for each n

    # create ration lists
    ratios1 = []
    ratios2 = []
    ratios3 = []

    #for each node value
    for n in n_values:
        #we calculate maximum edges
        max_edges = n * (n - 1) // 2
        # we set m to be density * max edges, we convert to int because m has to be an integer
        # this is used to make sure we have consistent density
        m = int(density * max_edges)

        sum_mvc = 0
        sum_a1 = 0
        sum_a2 = 0
        sum_a3 = 0

        # for each trial
        for _ in range(trials):
            # create graph
            G = create_random_graph(n, m)

            # calculate approx and mvc
            mvc = MVC(G)
            a1 = approx1(G)
            a2 = approx2(G)
            a3 = approx3(G)

            #sum them up
            sum_mvc += len(mvc)
            sum_a1 += len(a1)
            sum_a2 += len(a2)
            sum_a3 += len(a3)

        # calculate ratios
        r1 = sum_a1 / sum_mvc
        r2 = sum_a2 / sum_mvc
        r3 = sum_a3 / sum_mvc

        #append ratios
        ratios1.append(r1)
        ratios2.append(r2)
        ratios3.append(r3)

    #plotting
    plt.plot(n_values, ratios1, label="approx1 / MVC")
    plt.plot(n_values, ratios2, label="approx2 / MVC")
    plt.plot(n_values, ratios3, label="approx3 / MVC")

    plt.xlabel("Number of nodes (n)")
    plt.ylabel("Expected performance ratio")
    plt.title(f"Vertex Cover Approximations vs Nodes (density={density})")
    plt.ylim(1.0, max(ratios1 + ratios2 + ratios3) + 0.1)
    plt.grid(True)
    plt.legend()

    plt.savefig("experiment4.png")
    plt.show()

# this is the experiment for worst case performance of approx1
# #we test all graphs with n = 5 
# #calculate the worst case ratio for each m value
def experiment5():
    #set n to 5
    n = 5

    # list of all possible edges
    edges = []
    for u in range(n):
        for v in range(u+1, n):
            edges.append((u, v))

    # here we get all subsets of edges using the power set function, this gives us all possible graphs with n = 5
    all_graphs = power_set(edges)   

    # here we calculate the worst case ratio for each m value
    # we initialize a list of worst ratios with 0.0 for each m value (from 0 to max edges)
    worst = [0.0] * (len(edges) + 1)

    # for each subset of edges per graph
    for edge_subset in all_graphs:
        #create new graph
        G = Graph(n)

        # build graph
        for (u, v) in edge_subset:
            G.add_edge(u, v)

        # set m to be the number of edges in the graph
        m = len(edge_subset)

        #calc mvc
        mvc = MVC(G)
        #check if mvc is empty
        # if it is we skip this graph because we cannot calculate a rati
        # this is divide by 0 error
        if len(mvc) == 0:
            continue

        #calc approx 1
        a1 = approx1(G)
        #calculate ratio
        ratio = len(a1) / len(mvc)

        # check if ratio is greater than the worst ratio
        # if it is we update the worst ratio for this m value
        if ratio > worst[m]:
            worst[m] = ratio

    # here the m values are just the number of edges from 0 to max edges
    m_values = list(range(1, len(edges) + 1))
    # here the y values are all the worst ratios for each m value
    y_values = [worst[m] for m in m_values]

    #plotting
    plt.plot(m_values, y_values)
    plt.xlabel("Number of edges (m)")
    plt.ylabel("Worst-case ratio")
    plt.title("Worst-case approx1 on all graphs with n=5")
    plt.grid(True)
    plt.savefig("experiment5.png")
    plt.show()


#---------------- MAXIMUM INDEPENDENT SET (MIS) + Experiment --------------

#helper function to check if verticy set is independent
#this means no vertices are adjacent
def independent_set(G, S):
    #create a set of verticies in s
    s_set = set(S)
    #check if any verticies are adjacent
    #if they are we return false
    for u in s_set:
        for v in G.adj[u]:
            if v in s_set:
                return False
    
    return True

# this is the function to calculate the maximum independent set
def MIS(G):
    # we start with getting list of nodes
    nodes = list(range(G.get_size()))
    # we get the subset of nodes using power set function given above
    subsets = power_set(nodes) 

    best = []
    # we check each subset
    for subset in subsets:
        # if the subset is bigger than best independant set
        # and it is an independant set
        # we set it to best
        # otherwise we search other subsets
        if len (subset) > len(best) and independent_set(G, subset):
            best = subset
    # return the best subset   
    return best

# this is for tesing mis vs mvc
def experiment6():
    trials = 10      # number of random graphs (keep it at 10)
    n = 8            # number of nodes (we change this to experiment)
    m = 10           # number of edges (we change this to experiment)

    
    # for each trial
    for t in range(trials):
        #create graph
        G = create_random_graph(n, m)
        # calc MVC and MIS
        mvc = MVC(G)
        mis = MIS(G)
        # find the size of both MVC and MIS
        size_mvc = len(mvc)
        size_mis = len(mis)

        # print results and the sum
        print(f"Trial {t+1}:")
        print(f"|MVC| = {size_mvc}")
        print(f"|MIS| = {size_mis}")
        print(f"Sum = {size_mvc + size_mis}")

#------------------------------------Running Experiments----------------

#below are the functions to run each experiment, you can uncomment the one you want to run
#then run it in terminal by typing python graph.py or python3 graph.py

#experiment1()
#experiment2()
#experiment3()
#experiment4()
#experiment5()
#experiment6()
