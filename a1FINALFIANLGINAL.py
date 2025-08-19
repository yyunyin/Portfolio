import math

class MinHeap:
    """
    A minheap implementation for comparable items.

    This code is adapted from:
      - Rosetta Code "Binary heap" (https://rosettacode.org/wiki/Binary_heap)
      - Python's built in heapq module for method conventions. (https://github.com/python/cpython/blob/3.13/Lib/heapq.py)
    
    """

    __slots__ = ("_a",)

    def __init__(self):
        """
        Initialise an empty heap.

        Time Complexity:  O(1)
        Auxiliary Space Complexity: O(1)
        """
        self._a: list[tuple] = []

    def push(self, item):
        """
        Insert `item` into the heap.

        Args:
            item: A value thats often a tuple.
        Returns:
            None

        Time Complexity:  O(log n), where n is the heap size after insertion.
        Auxiliary Space Complexity: O(1) 
        """
        a = self._a
        a.append(item)
        i = len(a) - 1
        # Bubble up until the heap property is restored
        while i and item < a[(i - 1) // 2]:
            a[i] = a[(i - 1) // 2]
            i = (i - 1) // 2
        a[i] = item

    def pop(self):
        """
        Remove and return the smallest item from the heap.
        Returns:
            The heap's minimum element.
        Raises:
            IndexError: if the heap is empty.

        Time Complexity:  O(log n), where n is the heap size before removal.
        Auxiliary Space Complexity: O(1) 
        """
        a = self._a
        if not a:
            raise IndexError("pop from empty heap")
        top = a[0]
        last = a.pop()  # Remove the last element
        if a:
            # Move last element to root and sink it down
            i = 0
            while 2 * i + 1 < len(a):
                child = 2 * i + 1
                # Choose the smaller of the two children
                if child + 1 < len(a) and a[child + 1] < a[child]:
                    child += 1
                # If the heap property holds, break
                if a[child] >= last:
                    break
                a[i] = a[child]
                i = child
            a[i] = last
        return top

    def __len__(self):
        """
        Return the number of items in the heap.

        Time Complexity:  O(1)
        Auxiliary Space Complexity: O(1)
        """
        return len(self._a)
    
    

def getting_number_of_locations (roads, stations):
    """
    Function Description: 
    Getting the number of unique locations in the map, including both train stations and road only points

    Approach Description: 
    Iterating through all the road only points and train stations to find the highest numbered index.
    Adding a 1 to the highest number index due to indexing starting at 0
    This approach is  as assignment specifications mentioned every location is represented by an integer from 0 to |L|-1, where L is the total locations, 
    thus implying a dense set of indices, no skipping values.

    Input:
    roads: a list of all roads represented as tuples (road_start, road_end, c, t), representing a direct road from road_start to road_end with c cost and t time
    stations: a list of train stations where each station is represented as a tuple (station_number, t), representing the train_stations in the train loop and time 
    needed to travel from current train_station to the next in loop. 

    Output: 
    int: total_locations which is the total number of unique locations on the map.

    Time Complexity:
    O(R), where R is the number of roads

    Time Complexity Analysis: 
    The function loops through all roads and stations to compute the maximum index, thus making it O(R + T).
    However, as mentioned in the specification T is bounded by 2<=T<=20, thus making it a constant, reducing the time complexity to O(R)

    Space Complexity:
    Input Space Complexity: O(R)
    Auxiliary Space Complexity: O(1)

    Space Complexity Analysis:
    Input Space Complexity:
    roads is a list of R tuples (O(R)), and stations is a list of T tuples (O(T)), making it O(R + T). However T is a bounded constant so O(R)
    Auxiliary Space Complexity:
    The function only uses a constant size integer variable (total_locations) to track the maximum of location indexes. No additional memory is used. 

    """
    total_locations = 0
    for (road_start, road_end, _,__) in roads: 
        total_locations = max(total_locations, road_start, road_end)
    for (station_number, _) in stations: 
        total_locations = max(total_locations, station_number)
    total_locations += 1 #due to index starting from 0

    return total_locations 

def calculating_station_offset(stations, friendStart, total_locations):
    """
    Function Description:
    Computes when the friend's train first arrives at each location on a circular loop from friendStart.

    Approach Description:
    The function first calculates cumulative travel times between stations to get the total loop duration. Then for each station:
      - If it appears at or after the start in loop order, the arrival offset is the direct
        difference in total loop time.
      - If it appears before the start, the function wraps around by subtracting that
        difference from the total loop time.
    It only records the earliest offset for any repeated stations and sets the friendStart station offset to zero.
    Returns both the per location arrival list (with `None` for non stations) and the total loop time.

    Input:
    stations: a list of train stations where each station is represented as a tuple (station_number, t), representing the train_stations in the train loop and time 
              needed to travel from current train_station to the next in loop. 
    friendStart (int): the location index of where the friend begins on the loop 
    total_locations (int): a  integer containing the number of unique locations on the map

    Output:
    Returns a tuple of (train_sync_time, loop_time), provided friendStart is found and exists on train loop.
    train_sync_time[i]: earliest minute the friend will first arrive at location i or None if i is not a station
    loop_time (int): the total time needed for the train to complete once full round of the loop.

    Time Complexity:
    O(L), where L is the total number of locations

    Time Complexity Analysis:
    The function finds the friend_loop position by iterating through all the train station positions = O(T)
    Building the prefix array iterates through all T once, making it O(T + 1)
    Initialising output array makes a list with length of total locations = O(L)
    computing offsets iterates through stations = O(T)
    assigning the 0 value to friendStart location = O(1)
    Hence a total of O(3T + L)

    However, since T is bounded between 2 and 20, O(T) work becomes constant time and thus the complexity then reduces to O(L).

    Space Complexity:

    Input Space Complexity: 
    O(T), where T is the number of stations
    Reduced to O(1) due to T being bounded between 2 and 20

    Auxiliary Space Complexity:
    O(L), where L is the number of locations

    Space Compexity Analysis:

    Input Space Complexity: 
    Function takes in stations, a list of length T = O(T)
    friendStart = an integer = O(1)
    total_locations = an integer = O(1)
    Overall = O(T), however T is bounded between 2 and 20, making it constant and reducing input space to O(1)

    Auxiliary Space Complexity:
    prefix list = O(T + 1) -> O(T)
    train_sync_time = a list the size of total locations = O(L)
    Overall = O(T + L), however as T is bounded 2<=T<=20, the auxiliary space complexity reduces to O(L)

    """
    friend_loop_position = next((i for i,(loc,_) in enumerate(stations) if loc == friendStart), None)
    if friend_loop_position is None:          
        return None
    
    T = len(stations)

    prefix = [0]*(T+1)
    for k in range(T):
        prefix[k+1] = prefix[k] + stations[k][1]
    loop_time = prefix[T]

    train_sync_time = [None]*total_locations 
    for i in range(T):
        off = (prefix[i] - prefix[friend_loop_position]) if i>=friend_loop_position else (loop_time - (prefix[friend_loop_position]-prefix[i]))
        loc = stations[i][0]
        if train_sync_time[loc] is None or off < train_sync_time[loc]:
            train_sync_time[loc] = off
    train_sync_time[friendStart] = 0

    return train_sync_time, loop_time


def building_adjacency_list(roads, total_locations):
    """
    Function Description:
    Builds a directed adjacency list representation of the map network. 

    Approach Description:
    Initialises an empty list for each location. Then for each road described by a tuples of (start, end, cost, time),append a tuple (end, cost, time) to the start location. 
    Thus making a directed edge from the start point to end point alongside the travel cost.

    Input:
    roads: A list of tuples, where each tuple (road_start, road_end, c, t) represents a road from location road_start to road_end with cost c and travel time t.
    total_locations (int): The total number of unique locations in the map.

    Output:
    adjacency (List[List[Tuple[int, int, int]]]):
    The adjacency list where each index road_start contains a list of tuples (road_end, cost, time), each representing outgoing
    routes from road_start.

    Time Complexity:
    O(L + R)

    Time Complexity Analysis:
    Creating an empty list for each of L locations takes O(L), processing each of the R roads takes O(R) resulting in the total 
    of O(L + R).

    Space Complexity: 
    Input Space Complexity: O(R)
    Auxiliary Space Complexity: O(L + R)

    Space Compexity Analysis:
    Input Space Complexity: 
    Stores roads, which is a list or R tuples thus making it O(R). Storage of total_locations is a single integer which is O(1)

    Auxiliary Space Complexity:
    The adjacency list contains L outer lists (one per location) and a total of R tuples,
    resulting in O(L + R) space usage.
    
    """
    # Build the road map as an adjacency list (using lists only).
    # adjacency[road_start] will be a list of tuples (road_end, cost, time) for all roads from u.
    adjacency = [[] for _ in range(total_locations)]
    for (road_start, road_end, c, t) in roads:
        adjacency[road_start].append((road_end, c , t))
    return adjacency

def intercept (roads, stations, start, friendStart):
    """
    Function Description: 
    Determine the least cost and, among equal cost routes, the least time driving path from a starting location to intercept a friend who rides a circular train loop given a road and train station network map.
    The friend begins at station friendStart and travels continuously along the loop .
    A valid interception occurs if the driver arrives at a station exactly when (or later on the same loop cycle) the train arrives.

    Approach Description: 
        1. Compute the total number of locations and, for each train station, the first-minute arrival offset from friendStart, plus the full loop time L_total.
        2. Build a directed adjacency list of the road network.
        3. Run a modified Dijkstra's algorithm over states (node, time_mod), where time_mod = (total driving time) % L_total.
           - Use a min heap ordered by (total_cost, total_time) so the cheapest, then quickest, routes are explored first.  
           - When you pop a state, relax all its outgoing edges:
               - Compute new_cost = cost + edge_cost
               - Compute new_time = time + edge_time  
               - Compute new_mod  = new_time % loop_time  
             If this pair '(new_cost, new_time)' is better than the current best record for (next_node, new_mod), update it and push the new state into the heap.
        4. For each popped state at a train station, check for two conditions:
             - time_mod == F  (total_time % L_total == station_offset) (you and train line up in cycle)
             - total_time ≥ F (you dont arrive too early)
           Together, it allows for catching the friend on the first or any subsequent loop pass.
        5. On the first valid interception, backtrack through the stored predecessor pointers and reconstruct the optimal route
        6. Returns the tuple (totalCost, totalTime, route).

    Input:
    roads: list of tuples(road_start, road_end, cost, time) describing a directed road from road_start to road_end with cost c and time t
    stations: list of tuples(train_station_id, time_to_next_station) given in loop order
    start: integer location index of where driver begins
    friendStart: integer station index of where friend begins on train loop.

    Output:
    Returns a tuple (totalCost, totalTime, route) if interception point exist
    - totalCost is the total cost of the journey along the optimal valid route
    - totalTime is the total time of the journey along the optimal valid route
    - route is a list of integers that represent the locations you travel along the route, ending at interception station

    Time Complexity:
    O(|R| log |L|), where |R| is number of roads and |L| in total number of unique locations

    Time Complexity Analysis: 
    total locations function = O(|R|) scans each road
    calculating_station_offset function = O(|L|)
    building_adjacency_list function = O(|R| + |L|)
    buidling prev and best 
        - each builds an |L| x (total_loop) table, making it O(|L| x total_loop)
        - however, total_loop is bounded to be <= 100 minutes as the maximum train stations is 20 and maximum time between each is 5 mintues, making its' work to be constant time
        - Thus reducing complexity of this to O(|L|)
    creating and pushing onto heap = O(1)
    In Loop:
        - There are O(|L|+|R|) heap operations in total (one pop per state, one push per successful relaxation)
        - Each heap operation is O(log |L|)
    Overall = O((|L| + |R|) (log |L|))

    Total = O(|R|) + O(|L|) + O(|R| + |L|) + O(1) + O((|L| + |R|) (log |L|))
    O(|L| + |R| (log |L|)) dominates this complexity, as it grows faster than the other linear terms.
    However, as stated in the specifications, all locations need at least one outgoing route to another location.
    This makes that even in the worse case |L| equals to |R|. Thus even in worse case of |L| = |R|, the complexity will be O((|R| + |R|) (log |L|))
    Simplifiying to O(|R| log |L|)
    
    Space Complexity:

    Input Space Complexity: 
    O(|R|), where |R| is the number of roads

    Auxiliary Space Complexity:
    O(|L| + |R|), where |L| is the number of unique locations and |R| is the number of roads

    Space Complexity Analysis: 

    Input Space Complexity: 
    roads list: stores R tuples = O(|R|)
    stations list: stores T tuples = O(T)
    start and friendStart (int) = O(1)
    Total = O(T + |R|), T is bounded by constant 2<=T<=20 thus simplifiying to O(R)

    Auxiliary Space Complexity: 
    train_sync_time and prefix array = O(|L|)
    Adjacency List = O(|L| + |R|)
    Best and Prev tables = O(|L| x loop_time) with loop_time being bounded to <=100 as train stations are bounded between 2<=T<=20 and maximum time between each station is 5 minutes, making loop_time work to be constant time.
                           Thus simplifiying to O(|L|)
    Priority Queue (heap) = O(|L| + |R|) (As worst case is holding one entry per state)
    Route reconstruction = O(|L|) (a list that is maximum at |L| entries)

    Total = O(|L|) + O(|L| + |R|) + O(|L|) + O(|L| + |R|) + O(|L|)
    simplifies to O(|L| + |R|)

    """
    total_locations = getting_number_of_locations(roads, stations) 
    train_sync_time, loop_time = calculating_station_offset(stations, friendStart, total_locations) 
    adj = building_adjacency_list(roads, total_locations) 

    # Initialise 2D array "best" for states (vertex, time_mod) where time_mod = (total driving time) mod L_total.
    # best[node][m] holds the best (cost, time) tuple found so far reaching node with total_time mod L_total = m.
    best = [[(math.inf, math.inf) for _ in range(loop_time)] for _ in range(total_locations)]
    best[start][0] = (0, 0)
    
    # prev[node][m] stores the predecessor state (prev_node, prev_mod) to reconstruct the route.
    prev = [[None for _ in range(loop_time)] for _ in range(total_locations)]
    
    # Priority queue: entries are (total_cost, total_time, node, current_mod)
    # The queue is ordered lexicographically by (total_cost, total_time).
    pq = MinHeap()
    pq.push((0, 0, start, 0))
    
    while len(pq):
        curr_cost, curr_time, node, curr_mod = pq.pop()
        # Skip if this state is not the best known.
        if (curr_cost, curr_time) != best[node][curr_mod]:
            continue
        
        # Check if this state is a valid interception:
        # It must be at a train station and the current mod equals the required offset.
        if train_sync_time[node] is not None and curr_mod == train_sync_time[node]:
            if curr_time >= train_sync_time[node]:
                # A valid interception is found.
                # Reconstruct the route from start to this node using the prev pointers.
                route = []
                cur_node = node
                cur_mod = curr_mod
                while True:
                    route.append(cur_node)
                    prev_state = prev[cur_node][cur_mod]
                    if prev_state is None:
                        break
                    cur_node, cur_mod = prev_state
                route.reverse()
                return (curr_cost, curr_time, route)
        
        # Relax all outgoing edges.
        for (nbr, edge_cost, edge_time) in adj[node]:
            new_cost = curr_cost + edge_cost
            new_time = curr_time + edge_time
            new_mod = new_time % loop_time
            # If a better (cost, time) is found for state (nbr, new_mod), update.
            if (new_cost, new_time) < best[nbr][new_mod]:
                best[nbr][new_mod] = (new_cost, new_time)
                prev[nbr][new_mod] = (node, curr_mod)
                pq.push((new_cost, new_time, nbr, new_mod))
    
    # If no valid interception route is found, return None.
    return None


#References for MinHeap implementation
# Code, R. (2025, April 13). Sorting algorithms/Heapsort - Rosetta Code. Rosetta Code. https://rosettacode.org/wiki/Sorting_algorithms/Heapsort
# Python. (n.d.). cpython/Lib/heapq.py at 3.13 · python/cpython. GitHub. https://github.com/python/cpython/blob/3.13/Lib/heapq.py


