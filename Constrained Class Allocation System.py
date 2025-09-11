

from collections import deque

class Edge:

    """
    Represents a directed edge in a flow network with a capacity range
    and a current flow value. Includes a pointer to its reverse edge 
    for residual graph operations.

    This code is adapted from: 
    - https://www.geeksforgeeks.org/push-relabel-algorithm-set-2-implementation/
    
    """
    __slots__ = ("start", "end", "min_cap", "max_cap", "reverse", "flow")

    def __init__(self, start, end, min_cap, max_cap):
        """
        Function Description:
            Initialize a forward edge (start -> end) with specified lower and upper capacity bounds.
            Also prepares a reverse edge placeholder (flow = 0) for residual operations.

        Args:
            start (int): Node ID of the source (tail) of this edge.
            end (int): Node ID of the destination (head) of this edge.
            min_cap (int): Lower-bound capacity for the forward edge.
            max_cap (int): Upper-bound capacity for the forward edge.

        Returns:
            None

        Time Complexity: O(1)
            - Only constant-time attribute assignments occur.
        Auxiliary Space Complexity: O(1)
            - One new Edge object is allocated (reverse is set later).
        """
        self.start = start
        self.end = end
        self.min_cap = min_cap
        self.max_cap = max_cap
        self.reverse = None
        self.flow = 0

    @property
    def residual_capacity(self):

        """
        Function Description:
            Compute the remaining forward capacity on this edge.

        Args:
            None

        Returns:
            int: The value (max_cap - flow), the remaining capacity.

        Time Complexity: O(1)
            - Single arithmetic operation.
        Auxiliary Space Complexity: O(1)
            - No additional data structures allocated.

        """

        return self.max_cap - self.flow

    def push(self, delta):

        """
        Function Description:
            Push a specified amount of flow along this forward edge, and subtract the same from its reverse edge
            to maintain flow conservation in the residual graph.

        Args:
            delta (int): Amount of flow to send through this edge.

        Returns:
            None

        Time Complexity: O(1)
            - Only constant-time arithmetic updates on flow values.
        Auxiliary Space Complexity: O(1)
            - No additional data structures allocated.

        """

        self.flow += delta
        self.reverse.flow -= delta

class Node:

    """
    Represents a node in a flow network graph.

    """
    __slots__ = ("node_id", "data", "edges")

    NODE_COUNTER = 0

    def __init__(self, data=None, node_id=None):
        """
        Function Description:
            Initialize a Node with an optional data label and a unique ID.
            If node_id is not provided, one is assigned automatically.

        Args:
            data (Any, optional): Label or metadata to associate with this node.
            node_id (int, optional): Explicit integer ID for the node. If omitted, a new unique ID is generated.

        Returns:
            None

        Time Complexity: O(1)
            - Only constant-time attribute assignments and list creation.
        Auxiliary Space Complexity: O(1)
            - One new list (edges = []) is allocated.
        """

        if node_id is None:
            node_id = Node.NODE_COUNTER
            Node.NODE_COUNTER += 1
        self.node_id = node_id
        self.data = data
        self.edges = []

    def add_edge(self, dest_node, min_cap, max_cap):

        """
        Creates a forward edge from this node to dest_node, and a reverse edge from dest_node back to this node.

        This method is used to build the residual graph used in max-flow algorithms.

        Args:
            dest_node (Node): The destination node to connect to.
            min_cap (int): The minimum capacity of the forward edge (used for lower-bound flows).
            max_cap (int): The maximum capacity of the forward edge.

        Returns:
            Edge: The forward edge created from this node to dest_node.

        Time Complexity: O(1)
        - function only performs constant time object creation and list appending which are both O(1)

        Auxiliary Space Complexity: O(1)
        - two edge objects are created and stored, using constant memory.
        """

        fwd = Edge(self.node_id, dest_node.node_id, min_cap, max_cap)
        rev = Edge(dest_node.node_id, self.node_id, 0, 0)
        fwd.reverse = rev
        rev.reverse = fwd
        self.edges.append(fwd)
        dest_node.edges.append(rev)
        return fwd

class Graph:
    """
    Represents a flow network for computing maximum flow using the Edmonds-Karp algorithm.

    This Edmonds-Karp algorithm is adapted from:
    - https://www.w3schools.com/dsa/dsa_algo_graphs_edmondskarp.php
    """
    def __init__(self, nodes):

        """
        Function Description:
            Construct a Graph by storing a list of Node objects.

        Args:
            nodes (List[Node]): List of all nodes (by index) in the flow network.

        Returns:
            None

        Time Complexity: O(1)
            - Only assignment of the reference to self.nodes.
        Auxiliary Space Complexity: O(1)
            - No additional data structures allocated.
        """

        self.nodes = nodes

    def bfs(self, source, sink, parent):
        """
        Function Description:
            Run a breadth-first search from the source node to find any path to the sink node
            in the residual graph (edges with positive residual capacity). Record the parent edge of
            each visited node to reconstruct the augmenting path if found.

        Args:
            source (int): Index of the source node.
            sink (int): Index of the sink node.
            parent (List[Edge or None]): List to store, for each node index, the Edge used to reach it.
                                          Initialized externally (e.g. all None or -1).

        Returns:
            bool: True if a path from source to sink exists in the residual graph; False otherwise.

        Time Complexity: O(V + E)
            - V = number of nodes, E = total edges across all nodes.
            - We mark each node once and traverse each outgoing edge at most once.
        Auxiliary Space Complexity: O(V)
            - One boolean list (visited) of length V.
            - One queue (deque) that in the worst case may hold up to V node indices.
        """

        visited = [False] * len(self.nodes)
        queue = deque([source])
        visited[source] = True
        while queue:
            u = queue.popleft()
            for e in self.nodes[u].edges:
                v = e.end
                if not visited[v] and e.residual_capacity > 0:
                    visited[v] = True
                    parent[v] = e
                    if v == sink:
                        return True
                    queue.append(v)
        return False

    def edmonds_karp(self, source, sink):

        """
        Repeatedly finds augmenting paths from source to sink and pushes as much flow as possible.

        Function Description:
            - Repeatedly runs BFS to find paths
            - On each path, finds bottleneck capacity
            - Pushes flow along that path
            - Continues until no path exists

        Time Complexity:
            - General: O(V * E^2)
                - where V = number of nodes and E = number of edges

        Auxiliary Space:
            - O(V)
                - where V = number of nodes
                - we only store a few lists like parent, visited, and queue, and we reuse them each time.
        """

        parent = [-1] * len(self.nodes)
        max_flow = 0

        while self.bfs(source, sink, parent):
            path_flow = float("inf")
            v = sink
            while v != source:
                e = parent[v]
                path_flow = min(path_flow, e.residual_capacity)
                v = e.reverse.end
            v = sink
            while v != source:
                e = parent[v]
                e.push(path_flow)
                v = e.reverse.end
            max_flow += path_flow

        return max_flow

    def augment_once(self, source, sink):
        """
        Find exactly one augmenting path (if any) and push exactly 1 flow unit.
        Returns True if we managed to push 1 unit.

        Function Description
            - Uses BFS to find a valid path from source to sink.
            - If a path is found, pushes exactly 1 unit of flow through that path.
            - Useful when we only want to increase the total flow step-by-step (eg filling a small gap).

        Args:
            source (int): Index of the source node.
            sink (int): Index of the sink node.

        Returns:
            bool: True if one unit of flow was successfully pushed; False if no augmenting path exists.

        Time Complexity:
            - O(V + E), because it runs one BFS over the graph.
                - where V = number of nodes, E = number of edges

        Auxiliary Space:
            - O(V), for the visited list, queue, and parent tracking.
                - where V - number of nodes
        """

        parent = [None] * len(self.nodes)
        found = self.bfs(source, sink, parent)
        if not found:
            return False
        # push exactly 1 along the found path
        v = sink
        while v != source:
            e = parent[v]
            e.push(1)
            v = e.reverse.end
        return True



def setting_up_nodes(n, m):

    """
    Function Description: 
    Initialises and returns all the nodes required for building a flow network for the classroom allocation problem.
    These nodes represent the key entities in the graph: source, sink, students, timeslots, and classrooms.

    Approach Description:
    Constructs a layered graph based on the structure:
    Source -> Student -> Timeslot -> Classroom -> Sink

    It first creates a source node at index 0, which acts as the origin of flow in the graph.
    It then creates n student nodes, each representing a single student, and assigns them consecutive IDs starting from 1.
    After the students, 20 fixed timeslot nodes are created. These nodes are assigned consecutive IDs starting after the last student node.
    The function then creates m classroom nodes, each representing a class that must be scheduled, with IDs continuing from where the timeslot IDs left off.
    Finally, a single sink node is created to serve as the endpoint for all flow paths, with its ID placed immediately after the last classroom node.
    This structure ensures that node IDs are densely assigned in a layered order, which supports easier tracking and predictable indexing during later edge setup and graph traversal.

    Input: 
    n (int): The number of students to allocate.
    m (int): The number of classroom sessions (proposed classes) to allocate.

    Output:
    Tuple[Node, Node, List[Node], List[Node], List[Node], List[Node]]
        - source (Node): The source node.
        - sink (Node): The sink node.
        - students (List[Node]): A list of n student nodes.
        - timeslots (List[Node]): A list of 20 timeslot nodes.
        - classrooms (List[Node]): A list of m classroom nodes.
        - nodes (List[Node]): All nodes combined in the graph order specified above.

    Time Complexity: O(n + m)
    - where n is the number of students
    - where m is the number of proposed classes.

    Time Complexity Analysis: 
    Creating student nodes iterates through all students = O(n)
    Creating classroom nodes iterates through all proposed classes = O(m)
    Giving a total of O(n + m)

    Space Complexity:
    Input Space Complexity: O(1)
    Auxiliary Space Complexity: O(n + m)
    - where n is the number of students
    - where m is the number of proposed classes

    Space Complexity Analysis: 
    Input Space Complexity: 
    integers n and m are passed into the function, this results in constant space usage thus O(1).

    Auxiliary Space Complexity:
    The function creates and stores:
        - n student nodes (O(n)),
        - 20 timeslot nodes (O(1)),
        - m classroom nodes (O(m)),
        - 1 source and 1 sink node (O(1)),
    resulting in total auxiliary memory of O(n + m).

    """

    source = Node(data="source", node_id=0)
    students = [Node(data=f"student_{i}", node_id=i + 1) for i in range(n)]
    timeslots = [Node(data=f"timeslot_{t}", node_id=n + 1 + t) for t in range(20)]
    classrooms = [Node(data=f"classroom_{j}", node_id=n + 1 + 20 + j) for j in range(m)]
    sink = Node(data="sink", node_id=n + 1 + 20 + m)
    nodes = [source] + students + timeslots + classrooms + [sink]

    return source, sink, students, timeslots, classrooms, nodes

def setting_up_edges(source, sink, students, timeslots, classrooms, proposedClasses, timePreferences):
    """
    Function Description:
    Sets up and connects all the directed edges in the flow network graph between each layer:
    source -> students -> timeslots -> classrooms -> sink.

    Approach Description:
    Initialise two lists: capacity_edges to hold all capacity constrained edges and class_to_sink_edges to record each classroom to sink edge with its class index. 
    For each student, add a unit capacity edge from source so they can send exactly one unit of flow. 
    Then connect that student to each of their top five preferred timeslot nodes with unit capacity edges, forcing them into at most one of those slots. 
    Finally, for each proposed class, read its timeslot and (min, max) enrollment bounds; create a lower/upper bound edge from the timeslot node into the classroom node 
    and another from the classroom node into sink, both enforcing that class's min/max student counts. 
    Store both edges in capacity_edges, and save the classroom to sink edge in class_to_sink_edges for later capacity checks

    Input:
    source (Node): The source node from which all flow starts.
    sink (Node): The sink node where all flow is collected.
    students (List[Node]): A list of student nodes of each student to be allocated.
    timeslots (List[Node]): A list of N student preference lists, where each list contains 20 timeslot indices ordered by preference.
    classrooms (List[Node]): A list of classroom nodes, one for each proposed class.
    proposedClasses (List[Tuple[int, int, int]]): Each tuple contains (timeslot_index, min_enrolment, max_enrolment) for a class.
    timePreferences (List[List[int]]): A list where each element contains a student's preferred timeslot index.

    Output:
    Tuple:
    - capacity_edges (List[Edge]): A list of all edges (timeslot to classroom, classroom to sink) with capacity constraints 
    - class_to_sink_edges (List[Tuple[int, Edge]]): A list of (class_index, edge) pairs for classroom to sink edges. Used to check if capacities have been respected later.

    Time Complexity: O(n + m)
    - Where n is the number of students
    - where m is the number of proposed classes.

    Time Complexity Analysis: 
    - initialising [] = O(1)
    - source to student edges = O(n)
    - 5 student to timeslot edges per student = O(5n) = O(n)
    - 2 edges per class (timeslot to classroom and classroom to sink) = O(2m) = O(m)
    - .extend = O(k) where k is the number of items added, here 2 was added, thus O(2) = O(1)
    - append = O(1) 
    Final = O(1) + O(n) + O(n) + O(m) + O(1) + O(1)
    = 2 O(n) + O(m)
    = O(n + m)

    Space Complexity: 
    Input Space Complexity: O(n + m)
    Auxiliary Space Complexity: O(n + m)
    - where n is the number of students and m is the number of proposed classes.

    Space Complexity Analysis:
    Input Space Complexity: 
    - Students, timePreferences, classrooms, and proposedClasses all together require O(n + m) space.

    Auxiliary Space Complexity: 
    - Up to 6n + 2m calls to add_edge() are made, resulting in O(n + m) Edge objects.
        - n edges from source to students
        - up to 5n edges from students to timeslots
        - m edges from timeslot to classroom
        - m edges from classroom to sink
    - Additionally, two lists are created:
        - capacity_edges holds 2 references per class (O(m))
        - class_to_sink_edges holds 1 (index, edge) tuple per class (O(m))
    - All these contribute to total auxiliary memory use, which is O(n + m).

    """
    capacity_edges = []
    class_to_sink_edges  = []

    # Source to Student edge
    for stu in students:
        source.add_edge(stu, 0, 1)

    # Student to Timeslot edge (Top 5 preferences only)
    for student_idx, stu in enumerate(students):
        preferred_slots = timePreferences[student_idx][:5]
        for slot in preferred_slots:
            stu.add_edge(timeslots[slot], 0, 1)

    # Timeslot to Classroom and Classroom to Sink edges
    for class_idx, (slot, min_enrol, max_enrol) in enumerate(proposedClasses):
        edge_slot_class   = timeslots[slot].add_edge(classrooms[class_idx], min_enrol, max_enrol)
        edge_class_sink   = classrooms[class_idx].add_edge(sink, min_enrol, max_enrol)

        capacity_edges.extend([edge_slot_class, edge_class_sink])
        class_to_sink_edges.append((class_idx, edge_class_sink))

    return capacity_edges, class_to_sink_edges

def swap_min_max_cap(edges):
    """
    Function Description:
    Swaps the minimum and maximum capacity values for each edge in the provided list.

    Approach Description:
    The function iterates over all edges in the input list of edges and swaps the minimum and maximum capacity.
    This is used when trying to ensure that minimum enrollments are met, and validate feasibility.

    Input:
    edges (List[Edge]):
        A list of Edge objects representing capacity-constrained flow connections. Each edge must have 
        a min_cap and max_cap attribute that are integers.
    
    Output:
    None

    Time Complexity: O(m)
    - where m is the number of proposed classes

    Time Complexity Analysis:
    - The function iterates over capacity_edges, which is the edges between timeslot to class and class to sink
    - thus making the maximum number of edges passed O(2m)
    - resulting in O(m)

    Space Complexity:
    Input Space Complexity: O(m)
    - where m is the number of proposed classes.
    Auxiliary Space Complexity: O(1)

    Space Complexity Analysis:
    Input Space Complexity: 
    Input passed in is capacity_edges, thus having a maximum of O(m)
    Auxiliary Space Complexity:
    Swaps are done in place, no extra memory is allocated. 

    """
    for edge in edges:
        edge.max_cap, edge.min_cap = edge.min_cap, edge.max_cap

def get_deficit_and_unassigned(students, class_to_sink_edges, proposedClasses, n):
    """
    Function Description:
    Identifies which classes have not yet reached their minimum enrollment and which students have not been assigned 
    to any timeslot.

    Approach Description:
    - Iterates over each class's sink edge to check if the current flow is below the required minimum.
      If so, it records the class's ID, required minimum, and the edge object into a deque.
    - Also calculates total flow deficit across all non-minimum-capacity fulfilling classes.
    - Then iterates over all students to see if they are assigned to any timeslot. If not, their student index is added to a separate deque.

    Input:
    students (List[Node]):
        A list of n student Node objects. Each student has edges to timeslots.
    
    class_to_sink_edges (List[Tuple[int, Edge]]):
        A list of tuples of the form (class_id, edge_to_sink), where:
        - class_id (int): Index of the class
        - edge_to_sink (Edge): The edge from the classroom to the sink node, which tracks flow for that class.

    proposedClasses (List[Tuple[int, int, int]]):
        Each tuple contains (slot, min_enrol, max_enrol) for a class.
        Used to retrieve the required minimum enrollment.

    n (int):
        The number of students. Used to determine node index bounds.

    Output:
    Tuple[Deque[Tuple[int, int, Edge]], int, Deque[int]]:
        - unfilled_min: A deque of tuples for classes not meeting their min enrollment, in the form (class_id, required_min, edge).
        - total_deficit: Total number of students still needed to meet all classes minimum capacities.
        - not_assigned: A deque of student indices who have not been assigned to any timeslot.

    Time Complexity: O(n + m)
    - where n is the number of students
    - where m is the number of proposed classes

    Time Complexity Analysis:
    - First loop: iterates over m classes in class_to_sink_edges 
    - Second loop: iterates over n students. For each, scans their outgoing edges
    - So the overall complexity is O(n + m)

    Space Complexity:
    Input Space Complexity: O(n + m)
    Auxiliary Space Complexity: O(n + m)
    - where n is the number of students, m is the number of proposed classes.

    Space Complexity Analysis:
    Input Space Complexity:
    The function receives a list of N student nodes and data for m classes, including class-to-sink edge tuples and class requirements, 
    all of which together use linear space in terms of n and m.
    Auxiliary Space Complexity:
    Input data is reused from external structures, so only O(n + m) space is added for the deques and loop tracking.
    
    """

    unfilled_min = deque()
    total_deficit = 0

    for class_id, edge_class_sink in class_to_sink_edges:
        required_min = proposedClasses[class_id][1]
        if edge_class_sink.flow < required_min:
            unfilled_min.append((class_id, required_min, edge_class_sink))
            total_deficit += (required_min - edge_class_sink.flow)

    not_assigned = deque()
    for sid, student in enumerate(students):
        has_assignment = any(
            e.flow > 0 and (n + 1) <= e.end < (n + 1 + 20)
            for e in student.edges
        )
        if not has_assignment:
            not_assigned.append(sid)

    return unfilled_min, total_deficit, not_assigned

def build_final_allocation(n, students, class_to_sink_edges, proposedClasses):
    """
    Function Description:
    Constructs the final mapping of each student to a class, ensuring that each student is assigned
    to exactly one class that corresponds to the timeslot they were matched with via flow.

    Approach Description:
    - First, it determines which timeslot each student was matched to by checking their edge flows.
    - Then, it tries to assign each student to a class that occurs in that timeslot and still has capacity (remaining flow).
    - If all students are successfully mapped, it returns the full allocation and student-to-timeslot map.
    - If any student can't be assigned, it returns None.

    Input:
    n (int): Number of students.
    students (List[Node]): List of student nodes.
    class_to_sink_edges (List[Tuple[int, Edge]]): Contains flow for each class.
    proposedClasses (List[Tuple[int, int, int]]): Each tuple is (timeslot, min, max) per class.

    Output:
    Tuple[List[int], List[int]] or (None, None)
        - allocation: allocation[i] = class assigned to student i.
        - student_to_timeslot: list of timeslot index each student was assigned to.

    Time Complexity: O(n * m)
    - where n is the number of students and m is the number of proposed classes.

    Time Complexity Analysis:
    - O(n) to iterate through students.
    - O(m) worst-case scan of all classes per student.

    Space Complexity: 
    Input Space Complexity: O(n + m)
    Auxiliary Space Complexity: O(n)
    - where n is the number of students and m is the number of proposed classes.

    Space Complexity Analysis:
    Input Space Complexity:
        - students list holds n Node objects, each with up to 20 edges = O(n)
        - class_to_sink_edges is a list of m tuples (int, Edge) = O(m)
        - proposedClasses contains m class info tuples = O(m)
        Total input size = O(n + m)

    Auxiliary Space Complexity: 
        - allocation list of length n
        - student_to_timeslot list of length n
        Total extra memory used = O(n)
    
    """
    allocation = [None] * n
    student_to_timeslot = [None] * n
    timeslot_offset = n + 1

    for i, stu in enumerate(students):
        for e in stu.edges:
            if e.flow > 0 and timeslot_offset <= e.end < timeslot_offset + 20:
                student_to_timeslot[i] = e.end - timeslot_offset
                break

    final_class_flow = [edge_cs.flow for (_, edge_cs) in class_to_sink_edges]

    for i in range(n):
        timeslot = student_to_timeslot[i]
        if timeslot is None:
            return None, None

        assigned = False
        for j, (slot, _, _) in enumerate(proposedClasses):
            if slot == timeslot and final_class_flow[j] > 0:
                allocation[i] = j
                final_class_flow[j] -= 1
                assigned = True
                break

        if not assigned:
            return None, None

    return allocation, student_to_timeslot

def count_satisfied_students(student_to_timeslot, timePreferences):
    """
    Function Description:
    Counts how many students were assigned to one of their top 5 preferred timeslots.

    Approach Description:
    - Iterates through each student's assigned timeslot.
    - For each student, checks whether the assigned timeslot exists in their top 5 preferences.
    - Increments the count if the condition is met.
    - Returns the total number of students satisfied based on preferences.

    Input:

    student_to_timeslot (List[Optional[int]]): A list where each index represents a student,
        and the value is the timeslot assigned to that student.

    timePreferences (List[List[int]]): A list of N student preference lists, where each list contains 20 timeslot indices ordered by preference.

    Output:
    int: The number of students whose assigned timeslot is in their top 5 preferences.

    Time Complexity: O(n)
    - where n is the number of students

    Time Complexity Analysis:
    Iterates through n students, every other operation done is constant time.

    Space Complexity: 
    Input Space Complexity: O(n)
    - where n is the number of students
    Auxiliary Space Complexity: O(1)

    Space Complexity Analysis:
    Input Space Complexity:
        - student_to_timeslot is a list of n elements
        - timePreferences is a list of n sublists, each of size at most 20 -> O(20n) = O(n)

    Auxiliary Space Complexity: 
    - only stores a single integer counter of satisfied
    
    """
    satisfied = 0
    for i, timeslot in enumerate(student_to_timeslot):
        if timeslot is not None and timeslot in timePreferences[i][:5]:
            satisfied += 1
    return satisfied


def crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction):
    """
    Function Description:
    Determines a feasible allocation of students to classes across timeslots such that:
    - Each student attends exactly one class.
    - Each class meets its minimum and maximum enrollment constraints.
    - Students are prioritised based on their preferred timeslots.
    - The number of students satisfied with their assigned timeslot meets a minimum threshold.
    - satisfied meaning the student getting a timeslot in their top 5 preferences.

    Approach Description:
    1. Create nodes for the source, sink, students (n), timeslots (20 total) and classrooms (m).
       Assign id to each, and build the full list of nodes in order of source -> student -> timeslots -> classrooms -> sink.
    2. Set up directed edges between the nodes. 
        - Add edges from:
            - Source to Student (capacity 1)
            - Student to Top 5 preferred timeslots (capacity 1)
            - Timeslot to Classroom (with min and max class capacity)
            - Classroom to Sink (with same min and max capacity)
        - Track all capacity-constrained edges and class-to-sink edges.
    3. Check if minimum enrollment of all classes > total students. If yes, then return None and stop code. 
    4. Swap the minimum and maximum capacity of each edge, to try to fill all minimum capacities of classes with top 5 first. 
    5. Now that the maximum flow of the edge is actually the minimum capacity, run Edmond Karp to push as much flow as possible into each class to fill
       up as much minimum capacities of classes with top 5 as possible. 
    6. Identify the classes that didn't manage to fill up the minimum capacity and students that are still unassigned to classes.
    7. While classes have unmet minimums and unassigned students:
        - Select an underfilled class and pull a student from the unassigned queue.
        - If the student has no edge to the required timeslot, create one.
        - Augment exactly one flow unit to try assigning this student to that class.
        - Re-check class minimums; if unmet, return None.
        - In short, we are force assigning a student into a class which isnt in their top 5 to meet the minimum capacities of all classes.
    8. Swap back the minimum and maximum capacities, so they are back to the original state.
    9. Run Edmonds Karp a second time. This will push any additional possible flow—up to each class' existing Student to Timeslot edges. 
       Effectively, it fills out each class above the minimum if there are still preferred student paths available.
    10. After the second push, some students might remain unassigned (because they either never had a feasible top 5 path
        or were never forced in). To allow them to get any open seat, we now add, for each such student,
        a Student to Timeslot edge of capacity=1 for every timeslot. This ensures that, in the final matching, they can be slotted into any leftover capacity.
    11. Run Edmond Karp another time, to push the flow of any remaining unassigned students to any timeslots/class that still has spare capacity.
    12. Build the final assignment (build_final_allocation):
        - For each student i, look at which Student->Timeslot edge has flow > 0. That identifies the student's
          assigned timeslot t.
        - Among all classes j that occur in timeslot t, pick one whose Class -> Sink edge still has positive flow remaining.
          Assign student i to that class j and decrement that class's remaining flow count by 1.
        - If any student cannot be placed into a class in their matched timeslot (eg no class in that slot has leftover flow),
          return None. Otherwise, record allocation[i] = j.
    13. Count how many students ended up in one of their top-5 preferred timeslots.
        If that count < minimumSatisfaction, return None.
    14. If all checks pass, return the allocation list (length n), where allocation[i] is the index of the class assigned to student i (0 <= class index < m).

    Input:
      n (int):
        The total number of students to assign.

      m (int):
        The total number of proposed classes to schedule.

      timePreferences (List[List[int]]):
        A list of length n. Each element is a list of a permutation of the numbers 0 - 19 (total only 20 timeslots)
        representing that student's preferred timeslot indices (ranked from most to least preferred).

      proposedClasses (List[Tuple[int, int, int]]):
        A list of length m. Each element is a triple (timeslot_index, min_enrol, max_enrol), where:
          - timeslot_index (int 0 - 19): the timeslot in which this class meets.
          - min_enrol (int >= 0): the minimum number of students required for the class to run.
          - max_enrol (int >= min_enrol): the maximum capacity of the class.

      minimumSatisfaction (int):
        The minimum number of students that must receive one of their top-5 preferred timeslots.

    Output:
      List[int] or None:
        - If a feasible assignment exists, returns a list (allocation) of length n, where
          allocation[i] is the index of the class (0 <= class index < m) assigned to student i.
        - If no assignment can satisfy all constraints (class minima, class maxima, and minimumSatisfaction),
          returns None.

    Time Complexity: O(n^2)

    Time Complexity Analysis:
    setting_up_nodes = O(n + m)
    sum and comparison = O(1) constant time
    setting_up_edges = O(n + m)
    swap_min_max_cap = O(m)
    edmund_karp = O(V * E^2), where both V and E = n + m
    get_deficit_and_unassigned = O(n + m)
    code block from leftover_list = list(unfilled_min) to id = 0, including whole while loop:
    WC: Loop runs at most n times as each iteration assigns a student, inside each iteration, augment_once() = O(n+m)
      : Each time a class is filled, rebuild underfilled_classes, which at most = O(m)
    WC = O( n * (n + m)  +  m^2 )
    swap_min_max_cap = O(m)
    edmund_karp = O(V * E^2) where both V and E = n + m
    for sid, student_v in enumerate(students)...... = WC = O(n * m)
    edmund_karp = O(V * E^2) where both V and E = n + m
    building_final_allocation = O(n * m)
    count_satisfied_students = O(n)

    Total = O(n + m) + O(1) + O(n + m) + O(m) + O(V * E^2) + O(n + m) + O(n*(n + m) + m^2) + O(m) + O(V * E^2) + O(n * m) + O(V * E^2) + O(n * m) + O(n)
    - as state in the assignment brief, m must be a positive integer, thus in the worst case, one class can only have one student, in this case which m = n, any other case, n would dominate m
    Thus: O(n + n) + O(1) + O(n + n) + O(n) + 3 * O(V * E^2) + O(n + n) + O(n * (2n) + n^2) + O(n) + O(n^2) + O(n^2) + O(n)
    = 6 O(n) + 3 O(n^2) + O(V * E^2), here we can see that n^2 dominates n,
    = O(n^2) + O(V * E^2)
    O(V * E^2) would be taken as O((n + m) + (n + m)^2)

    However, in this graph, the number of nodes V and the number of forward capacity edges E both grow on the order of n (when m=n in worst case, V = 2n and E = O(n)).
    Each BFS inside Edmonds Karp must traverse all edges once, costing O(E)=O(n).
    Every time we find an augmenting path, at least one more unit of flow reaches the sink; since each student can only send one unit, there are at most n augmentations.
    Multiplying n possible augmentations by O(n) per BFS gives O(n^2) for a single Edmonds Karp run.
    Because we run Edmonds Karp three times (and each run is O(n^2)), we can replace O(V * E^2) with O(n^2) in all three phases.

    Thus, final time complexity will be O(n^2)

    Space Complexity: 
    Input Space Complexity: O(n + m)

    Auxiliary Space Complexity: O(n)

    Space Complexity Analysis:
    Input Space Complexity:
    - n and m are just integers= O(1)
    - timePreferences is a list of length n, each sublist up to length 20 = O(20n) = O(n)
    - proposedClasses is a list of length m, each tuple of size 3 = O(m)
    - minimumSatisfaction is a single integer= O(1)

    Auxiliary Space Complexity: 
    setting_up_nodes = O(n + m)
    setting_up_edges = O(n + m)
    swap_min_max_cap = O(m)
    Graph (nodes + edges) = O(n + m)
    BFS = O(n + m) 
    get_deficit_and_unassigned = O(n + m)
    leftover_list + loop = O(n + m)
    swap_min_max_cap = O(m)
    Second and third Edmond Karp runs = Only use BFS arrays again: O(n + m) each, but these are temporary reallocations, not permanent.
    “for sid, student_v in enumerate(students) …” = O(n + m)
    build_final_allocation = O(n + m)
    count_satisfied_students = Only a constant counter and loop indices: O(1) extra

    Total Auxiliary Space:
     - Node list + Edge objects: O(n + m)
     - capacity_edges, class_to_sink_edges, underfilled_min, not_assigned, leftover_list: O(n + m)
     - BFS arrays (three separate runs): O(n + m) each, but those are reused/temporary
     - build_final_allocation arrays: O(n + m)
     = O(n + m)

     Since m = n in the worst case as explained before, as m is stated to be a positive integer in the spec, the worst case would be that m = n and there is only 1 student per class,
     any other scenario would have n dominating m.
     Thus, total space = O(n).  
    
    """
    #creating graph nodes for source, sink, students, timeslots and classrooms.
    source, sink, students, timeslots, classrooms, nodes = setting_up_nodes(n, m)

    # feasibility check if there are enough students to meet minimum enrolment for all classes.
    total_min = sum(min_enrol for (_, min_enrol, _) in proposedClasses)
    if total_min > n:
        return None

    #setting up the edges between the nodes
    capacity_edges, class_to_sink_edges = setting_up_edges(source, sink, students, timeslots, classrooms, proposedClasses, timePreferences)
    
    #swapping the minimum and maximum capacity so we can force flow through the minimum bounds first
    swap_min_max_cap(capacity_edges)

    #first edmond karp run to try to fill up minimum class capacities with only top 5 preferences.
    graph = Graph(nodes)
    graph.edmonds_karp(source.node_id, sink.node_id)

    # getting underfilled classes and unassigned students
    unfilled_min, total_deficit, not_assigned = get_deficit_and_unassigned(students, class_to_sink_edges, proposedClasses, n)
    
    #feasibility check: if remaining total deficit of minimum class capacities is more than the remaining number of students, break and return none.
    if total_deficit > len(not_assigned):
        return None

    # force assign unassigned students to underfilled classes if needed
    underfilled_classes = list(unfilled_min)
    class_index = 0

    while class_index < len(underfilled_classes) and not_assigned:
        class_id, required_min, class_sink_edge = underfilled_classes[class_index]
        current_enrollment = class_sink_edge.flow
        deficit = required_min - current_enrollment

        # If this class is already filled to minimum, move to next
        if deficit <= 0:
            class_index += 1
            continue

        # Pull an unassigned student
        student_id = not_assigned.popleft()
        student_node = students[student_id]

        # Get the timeslot this class is scheduled in
        timeslot_index = proposedClasses[class_id][0]
        timeslot_node = timeslots[timeslot_index]

        # If the student doesn't already have an edge to this timeslot, add it
        if all(edge.end != timeslot_node.node_id for edge in student_node.edges):
            student_node.add_edge(timeslot_node, 0, 1)

        # Try pushing exactly 1 unit of flow for this student
        graph.augment_once(source.node_id, sink.node_id)

        # Recompute the class's deficit
        new_enrollment = class_sink_edge.flow
        new_deficit = required_min - new_enrollment

        # If we successfully filled this class, refresh the underfilled list and restart loop
        if new_deficit <= 0:
            underfilled_classes = [
                (cid, min_required, sink_edge)
                for (cid, min_required, sink_edge) in unfilled_min
                if sink_edge.flow < min_required
            ]
            class_index = 0  # Restart with the updated list

    # After attempting to fill all classes, check if any are still under-enrolled
    for class_id, required_min, class_sink_edge in unfilled_min:
        if class_sink_edge.flow < required_min:
            return None  # Cannot meet all minimums, allocation fails

    # swap min max again and push to fill any remaining capacities. 
    swap_min_max_cap(capacity_edges)

    graph.edmonds_karp(source.node_id, sink.node_id)

    # add fallback edges for any unassigned student.
    for sid, student_v in enumerate(students):
        for t, timeslot_v in enumerate(timeslots):
            if not any(e.end == timeslot_v.node_id for e in student_v.edges):
                student_v.add_edge(timeslot_v, 0, 1)

    graph.edmonds_karp(source.node_id, sink.node_id)

    # extracting final allocation
    allocation, student_to_timeslot = build_final_allocation(n, students, class_to_sink_edges, proposedClasses)
    if allocation is None:
        return None

    #checking satisfaction threshold
    satisfied = count_satisfied_students(student_to_timeslot, timePreferences)
    if satisfied < minimumSatisfaction:
        return None

    return allocation

