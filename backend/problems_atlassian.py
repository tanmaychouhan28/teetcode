from .problem_builder import make_problem

ATLASSIAN_PROBLEMS = [
    # --- EASY (3) ---
    make_problem(
        359,
        "Atlassian",
        "logger-rate-limiter",
        "Logger Rate Limiter",
        "Easy",
        ["Hash Table", "Design", "Data Stream"],
        "Design a logger system that receives a stream of messages along with their timestamps. Each **unique** message should only be printed at most every 10 seconds (i.e. a message printed at timestamp `t` will prevent other identical messages from being printed until timestamp `t + 10`).\n\nAll messages will come in chronological order. Several messages may arrive at the same timestamp.\n\nImplement the `Logger` class:\n- `Logger()` Initializes the logger object.\n- `bool shouldPrintMessage(int timestamp, string message)` Returns `true` if the `message` should be printed in the given `timestamp`, otherwise returns `false`.",
        [
            "0 <= timestamp <= 10^9",
            "Every `timestamp` will be passed in non-decreasing order (chronological order).",
            "1 <= message.length <= 30",
            "At most `10^4` calls will be made to `shouldPrintMessage`.",
        ],
        [
            {"input": '["Logger","shouldPrintMessage","shouldPrintMessage","shouldPrintMessage"]\n[[],[1,"foo"],[2,"bar"],[11,"foo"]]', "output": "[null,true,true,true]"},
        ],
        {
            "python": "class Logger:\n\n    def __init__(self):\n        \n\n    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:\n        ",
            "javascript": "var Logger = function() {\n    \n};\n\n/** \n * @param {number} timestamp \n * @param {string} message\n * @return {boolean}\n */\nLogger.prototype.shouldPrintMessage = function(timestamp, message) {\n    \n};",
        },
        [
            {
                "input": {
                    "ops": ["Logger", "shouldPrintMessage", "shouldPrintMessage", "shouldPrintMessage", "shouldPrintMessage", "shouldPrintMessage", "shouldPrintMessage"],
                    "args": [[], [1, "foo"], [2, "bar"], [3, "foo"], [8, "bar"], [10, "foo"], [11, "foo"]],
                },
                "expected_output": [None, True, True, False, False, False, True],
            },
            {
                "input": {
                    "ops": ["Logger", "shouldPrintMessage", "shouldPrintMessage"],
                    "args": [[], [0, "a"], [10, "a"]],
                },
                "expected_output": [None, True, True],
            },
        ],
        [
            "Store the next timestamp at which each message is allowed to print again.",
            "Keep a dictionary `next_allowed[message] = timestamp + 10` whenever printed.",
            "On `shouldPrintMessage(timestamp, message)`, check if `timestamp < next_allowed.get(message, 0)`.",
            "Notice non-printed calls must NOT update the cooldown timestamp.",
        ],
        """class Logger:

    def __init__(self):
        self.next_ok = {}

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if timestamp < self.next_ok.get(message, 0):
            return False
        self.next_ok[message] = timestamp + 10
        return True""",
        "Track the earliest allowed timestamp (`timestamp + 10`) per message in a hash map.",
        "O(1) per call",
        "O(M)",
        estimated_time="12 min",
        acceptance_rate=76.1,
    ),
    make_problem(
        136,
        "Atlassian",
        "single-number",
        "Single Number",
        "Easy",
        ["Array", "Bit Manipulation"],
        "Given a **non-empty** array of integers `nums`, every element appears *twice* except for one. Find that single one.\n\nYou must implement a solution with a linear runtime complexity and use only constant extra space.",
        [
            "1 <= nums.length <= 3 * 10^4",
            "-3 * 10^4 <= nums[i] <= 3 * 10^4",
            "Each element in the array appears twice except for one element which appears only once.",
        ],
        [
            {"input": "nums = [2,2,1]", "output": "1"},
            {"input": "nums = [4,1,2,1,2]", "output": "4"},
        ],
        {
            "python": "class Solution:\n    def singleNumber(self, nums: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar singleNumber = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [2, 2, 1]}, "expected_output": 1},
            {"input": {"nums": [4, 1, 2, 1, 2]}, "expected_output": 4},
            {"input": {"nums": [1]}, "expected_output": 1},
        ],
        [
            "XOR has two helpful properties: `a ^ a = 0` and `a ^ 0 = a`.",
            "XOR is also commutative and associative.",
            "XORing all elements cancels every duplicate pair.",
            "Return the accumulated XOR of `nums`.",
        ],
        """class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        acc = 0
        for x in nums:
            acc ^= x
        return acc""",
        "XOR every element together so paired numbers cancel to zero, leaving the unique number.",
        "O(n)",
        "O(1)",
        estimated_time="10 min",
        acceptance_rate=74.2,
    ),
    make_problem(
        441,
        "Atlassian",
        "arranging-coins",
        "Arranging Coins",
        "Easy",
        ["Math", "Binary Search"],
        "You have `n` coins and you want to build a staircase with these coins. The staircase consists of `k` rows where the `i`-th row has exactly `i` coins. The last row of the staircase **may be** incomplete.\n\nGiven the integer `n`, return *the number of **complete rows** of the staircase you will build*.",
        ["1 <= n <= 2^31 - 1"],
        [
            {"input": "n = 5", "output": "2"},
            {"input": "n = 8", "output": "3"},
        ],
        {
            "python": "class Solution:\n    def arrangeCoins(self, n: int) -> int:\n        ",
            "javascript": "/**\n * @param {number} n\n * @return {number}\n */\nvar arrangeCoins = function(n) {\n    \n};",
        },
        [
            {"input": {"n": 5}, "expected_output": 2},
            {"input": {"n": 8}, "expected_output": 3},
            {"input": {"n": 1}, "expected_output": 1},
        ],
        [
            "Building `k` complete rows requires `k * (k + 1) / 2` coins.",
            "Find the largest integer `k` such that `k * (k + 1) // 2 <= n`.",
            "You can binary search `k` in `[0, n]`.",
            "Alternatively solve directly via quadratic formula with integer square root.",
        ],
        """class Solution:
    def arrangeCoins(self, n: int) -> int:
        lo, hi = 0, n
        while lo <= hi:
            mid = (lo + hi) // 2
            need = mid * (mid + 1) // 2
            if need <= n:
                lo = mid + 1
            else:
                hi = mid - 1
        return hi""",
        "Binary search the largest `k` whose triangular number `k*(k+1)//2` does not exceed `n`.",
        "O(log n)",
        "O(1)",
        estimated_time="10 min",
        acceptance_rate=47.0,
    ),

    # --- MEDIUM (13) ---
    make_problem(
        1817,
        "Atlassian",
        "finding-the-users-active-minutes",
        "Finding the Users Active Minutes",
        "Medium",
        ["Array", "Hash Table"],
        "You are given the logs for users' actions on LeetCode, and an integer `k`. The logs are represented by a 2D integer array `logs` where each `logs[i] = [ID_i, time_i]` indicates that the user with `ID_i` performed an action at the minute `time_i`.\n\n**Multiple users** can perform actions simultaneously, and a single user can perform **multiple actions** in the same minute.\n\nThe **user active minutes (UAM)** for a given user is defined as the **number of unique minutes** in which the user performed an action on LeetCode. A minute can only be counted once, even if multiple actions occur during it.\n\nYou are to calculate a **1-indexed** array `answer` of size `k` such that, for each `j` (`1 <= j <= k`), `answer[j]` is the **number of users** whose **UAM** equals `j`.",
        [
            "1 <= logs.length <= 10^4",
            "0 <= ID_i <= 10^9",
            "1 <= time_i <= 10^5",
            "k <= 10^5",
        ],
        [
            {"input": "logs = [[0,5],[1,2],[0,2],[0,5],[1,3]], k = 5", "output": "[0,2,0,0,0]"},
            {"input": "logs = [[1,1],[2,2],[2,3]], k = 4", "output": "[1,1,0,0]"},
        ],
        {
            "python": "class Solution:\n    def findingUsersActiveMinutes(self, logs: List[List[int]], k: int) -> List[int]:\n        ",
            "javascript": "/**\n * @param {number[][]} logs\n * @param {number} k\n * @return {number[]}\n */\nvar findingUsersActiveMinutes = function(logs, k) {\n    \n};",
        },
        [
            {"input": {"logs": [[0, 5], [1, 2], [0, 2], [0, 5], [1, 3]], "k": 5}, "expected_output": [0, 2, 0, 0, 0]},
            {"input": {"logs": [[1, 1], [2, 2], [2, 3]], "k": 4}, "expected_output": [1, 1, 0, 0]},
        ],
        [
            "Group unique active minutes per user ID using a dictionary mapping `uid -> set()`.",
            "Each user's UAM is simply `len(minutes_set)`.",
            "Create `ans = [0] * k`.",
            "For each user's set size `u`, increment `ans[u - 1]` if `1 <= u <= k`.",
        ],
        """class Solution:
    def findingUsersActiveMinutes(self, logs: List[List[int]], k: int) -> List[int]:
        from collections import defaultdict
        users = defaultdict(set)
        for uid, t in logs:
            users[uid].add(t)
        ans = [0] * k
        for mins in users.values():
            u = len(mins)
            if 1 <= u <= k:
                ans[u - 1] += 1
        return ans""",
        "Collect distinct minute sets per user ID and bucket counts into a length-`k` histogram.",
        "O(n + k)",
        "O(n)",
        estimated_time="15 min",
        acceptance_rate=80.6,
    ),
    make_problem(
        1381,
        "Atlassian",
        "design-a-stack-with-increment-operation",
        "Design a Stack With Increment Operation",
        "Medium",
        ["Array", "Stack", "Design"],
        "Design a stack that supports increment operations on its elements.\n\nImplement the `CustomStack` class:\n- `CustomStack(int maxSize)` Initializes the object with `maxSize` which is the maximum number of elements in the stack.\n- `void push(int x)` Adds `x` to the top of the stack if the stack has not reached the `maxSize`.\n- `int pop()` Pops and returns the top of the stack or `-1` if the stack is empty.\n- `void inc(int k, int val)` Increments the bottom `k` elements of the stack by `val`. If there are less than `k` elements in the stack, increment all the elements in the stack.",
        [
            "1 <= maxSize, x, k <= 1000",
            "0 <= val <= 100",
            "At most `1000` calls will be made to each method of `increment`, `push` and `pop` each separately.",
        ],
        [
            {"input": '["CustomStack","push","push","pop","push","push","push","increment","increment","pop","pop","pop","pop"]\n[[3],[1],[2],[],[2],[3],[4],[5,100],[2,100],[],[],[],[]]', "output": "[null,null,null,2,null,null,null,null,null,103,202,201,-1]"},
        ],
        {
            "python": "class CustomStack:\n\n    def __init__(self, maxSize: int):\n        \n\n    def push(self, x: int) -> None:\n        \n\n    def pop(self) -> int:\n        \n\n    def increment(self, k: int, val: int) -> None:\n        ",
            "javascript": "/**\n * @param {number} maxSize\n */\nvar CustomStack = function(maxSize) {\n    \n};\n\n/** \n * @param {number} x\n * @return {void}\n */\nCustomStack.prototype.push = function(x) {\n    \n};\n\n/**\n * @return {number}\n */\nCustomStack.prototype.pop = function() {\n    \n};\n\n/** \n * @param {number} k \n * @param {number} val\n * @return {void}\n */\nCustomStack.prototype.increment = function(k, val) {\n    \n};",
        },
        [
            {
                "input": {
                    "ops": ["CustomStack", "push", "push", "pop", "push", "push", "push", "increment", "increment", "pop", "pop", "pop", "pop"],
                    "args": [[3], [1], [2], [], [2], [3], [4], [5, 100], [2, 100], [], [], [], []],
                },
                "expected_output": [None, None, None, 2, None, None, None, None, None, 103, 202, 201, -1],
            },
        ],
        [
            "Can `increment` run in `O(1)` time instead of `O(k)`?",
            "Keep a lazy `inc` array alongside `stack`, where `inc[i]` stores pending additions for indices `0..i`.",
            "On `increment(k, val)`, add `val` to `inc[min(k, len(stack)) - 1]` if the stack is non-empty.",
            "On `pop()` at index `i`, add `inc[i]` to the popped value and propagate `inc[i]` down to `inc[i - 1]`.",
        ],
        """class CustomStack:

    def __init__(self, maxSize: int):
        self.max_size = maxSize
        self.stack = []
        self.inc = []

    def push(self, x: int) -> None:
        if len(self.stack) < self.max_size:
            self.stack.append(x)
            self.inc.append(0)

    def pop(self) -> int:
        if not self.stack:
            return -1
        delta = self.inc.pop()
        if self.inc:
            self.inc[-1] += delta
        return self.stack.pop() + delta

    def increment(self, k: int, val: int) -> None:
        idx = min(k, len(self.stack)) - 1
        if idx >= 0:
            self.inc[idx] += val""",
        "Use a lazy-propagation offset array so push, pop, and bottom-k increment all execute in `O(1)` time.",
        "O(1) per operation",
        "O(maxSize)",
        estimated_time="20 min",
        acceptance_rate=77.5,
    ),
    make_problem(
        362,
        "Atlassian",
        "design-hit-counter",
        "Design Hit Counter",
        "Medium",
        ["Array", "Binary Search", "Design", "Queue", "Data Stream"],
        "Design a hit counter which counts the number of hits received in the past `5` minutes (i.e., the past `300` seconds).\n\nYour system should accept a `timestamp` parameter (**in seconds granularity**), and you may assume that calls are being made to the system in chronological order (i.e., `timestamp` is monotonically increasing). Several hits may arrive roughly at the same timestamp.\n\nImplement the `HitCounter` class:\n- `HitCounter()` Initializes the object of the hit counter system.\n- `void hit(int timestamp)` Records a hit that happened at `timestamp` (**in seconds**).\n- `int getHits(int timestamp)` Returns the number of hits in the past 5 minutes from `timestamp` (i.e., the past `300` seconds).",
        [
            "1 <= timestamp <= 2 * 10^9",
            "All the calls are being made to the system in chronological order.",
            "At most `300` calls will be made to `hit` and `getHits`.",
        ],
        [
            {"input": '["HitCounter","hit","hit","hit","getHits","hit","getHits","getHits"]\n[[],[1],[2],[3],[4],[300],[300],[301]]', "output": "[null,null,null,null,3,null,4,3]"},
        ],
        {
            "python": "class HitCounter:\n\n    def __init__(self):\n        \n\n    def hit(self, timestamp: int) -> None:\n        \n\n    def getHits(self, timestamp: int) -> int:\n        ",
            "javascript": "var HitCounter = function() {\n    \n};\n\n/** \n * @param {number} timestamp\n * @return {void}\n */\nHitCounter.prototype.hit = function(timestamp) {\n    \n};\n\n/** \n * @param {number} timestamp\n * @return {number}\n */\nHitCounter.prototype.getHits = function(timestamp) {\n    \n};",
        },
        [
            {
                "input": {
                    "ops": ["HitCounter", "hit", "hit", "hit", "getHits", "hit", "getHits", "getHits"],
                    "args": [[], [1], [2], [3], [4], [300], [300], [301]],
                },
                "expected_output": [None, None, None, None, 3, None, 4, 3],
            },
        ],
        [
            "Maintain a queue (`deque`) of hit timestamps or `(timestamp, count)` pairs.",
            "Alternatively, a fixed circular buffer of size `300` buckets (`timestamp % 300`) uses `O(1)` memory.",
            "When `getHits(timestamp)` runs, discard or ignore entries older than `timestamp - 300` (inclusive cutoff is `<= timestamp - 300`).",
            "Sum hits whose timestamps fall strictly within `(timestamp - 300, timestamp]`.",
        ],
        """from collections import deque
class HitCounter:

    def __init__(self):
        self.q = deque()

    def hit(self, timestamp: int) -> None:
        self.q.append(timestamp)

    def getHits(self, timestamp: int) -> int:
        while self.q and self.q[0] <= timestamp - 300:
            self.q.popleft()
        return len(self.q)""",
        "Maintain a sliding window deque of hit timestamps and evict expired entries older than 300 seconds.",
        "O(1) amortized",
        "O(W)",
        estimated_time="15 min",
        acceptance_rate=68.9,
    ),
    make_problem(
        1334,
        "Atlassian",
        "find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance",
        "Find the City With the Smallest Number of Neighbors at a Threshold Distance",
        "Medium",
        ["Dynamic Programming", "Graph", "Shortest Path"],
        "There are `n` cities numbered from `0` to `n-1`. Given the array `edges` where `edges[i] = [from_i, to_i, weight_i]` represents a bidirectional and weighted edge between cities `from_i` and `to_i`, and given the integer `distanceThreshold`.\n\nReturn the city with the smallest number of cities that are reachable through some path and whose distance is **at most** `distanceThreshold`. If there are multiple such cities, return the city with the **greatest** number.",
        [
            "2 <= n <= 100",
            "1 <= edges.length <= n * (n - 1) / 2",
            "1 <= weight_i, distanceThreshold <= 10^4",
        ],
        [
            {"input": "n = 4, edges = [[0,1,3],[1,2,1],[1,3,4],[2,3,1]], distanceThreshold = 4", "output": "3"},
            {"input": "n = 5, edges = [[0,1,2],[0,4,8],[1,2,3],[1,4,2],[2,3,1],[3,4,1]], distanceThreshold = 2", "output": "0"},
        ],
        {
            "python": "class Solution:\n    def findTheCity(self, n: int, edges: List[List[int]], distanceThreshold: int) -> int:\n        ",
            "javascript": "/**\n * @param {number} n\n * @param {number[][]} edges\n * @param {number} distanceThreshold\n * @return {number}\n */\nvar findTheCity = function(n, edges, distanceThreshold) {\n    \n};",
        },
        [
            {"input": {"n": 4, "edges": [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]], "distanceThreshold": 4}, "expected_output": 3},
            {"input": {"n": 5, "edges": [[0, 1, 2], [0, 4, 8], [1, 2, 3], [1, 4, 2], [2, 3, 1], [3, 4, 1]], "distanceThreshold": 2}, "expected_output": 0},
        ],
        [
            "`n <= 100`, making Floyd-Warshall (`O(n^3)`) clean and fast.",
            "Initialize `dist[u][v] = inf`, `dist[i][i] = 0`, and fill both directions of every edge.",
            "Update `dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])` for all `k, i, j`.",
            "For each city `i`, count `j != i` with `dist[i][j] <= distanceThreshold`; tie-break toward larger city index `i`.",
        ],
        """class Solution:
    def findTheCity(self, n: int, edges: List[List[int]], distanceThreshold: int) -> int:
        INF = 10**9
        dist = [[INF] * n for _ in range(n)]
        for i in range(n):
            dist[i][i] = 0
        for u, v, w in edges:
            dist[u][v] = dist[v][u] = w
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
        best_city, best_cnt = 0, n + 1
        for i in range(n):
            cnt = sum(1 for j in range(n) if i != j and dist[i][j] <= distanceThreshold)
            if cnt <= best_cnt:
                best_cnt = cnt
                best_city = i
        return best_city""",
        "Run Floyd-Warshall for all-pairs shortest paths and select the highest-indexed city with minimum reachable count.",
        "O(n^3)",
        "O(n^2)",
        estimated_time="25 min",
        acceptance_rate=68.5,
    ),
    make_problem(
        1166,
        "Atlassian",
        "design-file-system",
        "Design File System",
        "Medium",
        ["Hash Table", "String", "Design", "Trie"],
        "You are asked to design a file system that allows you to create new paths and associate them with different values.\n\nThe format of a path is one or more concatenated strings of the form: `/` followed by one or more lowercase English letters. For example, `\"/leetcode\"` and `\"/leetcode/problems\"` are valid paths while an empty string `\"\"` and `\"/\"` are not.\n\nImplement the `FileSystem` class:\n- `bool createPath(string path, int value)` Creates a new `path` and associates a `value` to it if possible and returns `true`. Returns `false` if the path **already exists** or its parent path **doesn't exist**.\n- `int get(string path)` Returns the value associated with `path` or returns `-1` if the path doesn't exist.",
        [
            "2 <= path.length <= 100",
            "1 <= value <= 10^9",
            "Total calls to `createPath` and `get` will not exceed `10^4`.",
        ],
        [
            {"input": '["FileSystem","createPath","createPath","get","createPath","get"]\n[[],["/leet",1],["/leet/code",2],["/leet/code"],["/c/d",1],["/c"]]', "output": "[null,true,true,2,false,-1]"},
        ],
        {
            "python": "class FileSystem:\n\n    def __init__(self):\n        \n\n    def createPath(self, path: str, value: int) -> bool:\n        \n\n    def get(self, path: str) -> int:\n        ",
            "javascript": "var FileSystem = function() {\n    \n};\n\n/** \n * @param {string} path \n * @param {number} value\n * @return {boolean}\n */\nFileSystem.prototype.createPath = function(path, value) {\n    \n};\n\n/** \n * @param {string} path\n * @return {number}\n */\nFileSystem.prototype.get = function(path) {\n    \n};",
        },
        [
            {
                "input": {
                    "ops": ["FileSystem", "createPath", "createPath", "get", "createPath", "get"],
                    "args": [[], ["/leet", 1], ["/leet/code", 2], ["/leet/code"], ["/c/d", 1], ["/c"]],
                },
                "expected_output": [None, True, True, 2, False, -1],
            },
            {
                "input": {
                    "ops": ["FileSystem", "createPath", "createPath", "get"],
                    "args": [[], ["/a", 1], ["/a", 2], ["/a"]],
                },
                "expected_output": [None, True, False, 1],
            },
        ],
        [
            "Store created paths in a hash map seeded with `\"\": -1` (representing the implicit root).",
            "For any valid `path`, extract `parent = path[:path.rfind('/')]`.",
            "Reject if `path in self.paths` or `parent not in self.paths`.",
            "Otherwise store `self.paths[path] = value` and return `True`.",
        ],
        """class FileSystem:

    def __init__(self):
        self.paths = {"": -1}

    def createPath(self, path: str, value: int) -> bool:
        if not path or path == "/" or path in self.paths:
            return False
        parent = path[:path.rfind("/")]
        if parent not in self.paths:
            return False
        self.paths[path] = value
        return True

    def get(self, path: str) -> int:
        return self.paths.get(path, -1)""",
        "Use a hash map seeded with empty root prefix `\"\"` so parent existence checks take `O(L)` string slicing.",
        "O(L) per operation",
        "O(total paths length)",
        estimated_time="18 min",
        acceptance_rate=63.2,
    ),
    make_problem(
        934,
        "Atlassian",
        "shortest-bridge",
        "Shortest Bridge",
        "Medium",
        ["Array", "Depth-First Search", "Breadth-First Search", "Matrix"],
        "You are given an `n x n` binary matrix `grid` where `1` represents land and `0` represents water.\n\nAn **island** is a 4-directionally connected group of `1`'s not connected to any other `1`'s. There are **exactly two islands** in `grid`.\n\nYou may change `0`'s to `1`'s to connect the two islands to form **one island**. Return *the smallest number of `0`'s you must flip to connect the two islands*.",
        [
            "n == grid.length == grid[i].length",
            "2 <= n <= 100",
            "`grid[i][j]` is either `0` or `1`.",
            "There are exactly two islands in `grid`.",
        ],
        [
            {"input": "grid = [[0,1],[1,0]]", "output": "1"},
            {"input": "grid = [[0,1,0],[0,0,0],[0,0,1]]", "output": "2"},
        ],
        {
            "python": "class Solution:\n    def shortestBridge(self, grid: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} grid\n * @return {number}\n */\nvar shortestBridge = function(grid) {\n    \n};",
        },
        [
            {"input": {"grid": [[0, 1], [1, 0]]}, "expected_output": 1},
            {"input": {"grid": [[0, 1, 0], [0, 0, 0], [0, 0, 1]]}, "expected_output": 2},
            {"input": {"grid": [[1, 1, 1, 1, 1], [1, 0, 0, 0, 1], [1, 0, 1, 0, 1], [1, 0, 0, 0, 1], [1, 1, 1, 1, 1]]}, "expected_output": 1},
        ],
        [
            "Find any `1` cell to locate the first island.",
            "Run DFS/BFS to collect all cells of the first island into a queue and mark them as `2`.",
            "Run a multi-source BFS outward through `0` cells level by level.",
            "The first time you reach a `1` cell (the second island), return the current water distance.",
        ],
        """from collections import deque
class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        n = len(grid)
        q = deque()
        def dfs(r, c):
            if r < 0 or r >= n or c < 0 or c >= n or grid[r][c] != 1:
                return
            grid[r][c] = 2
            q.append((r, c))
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                dfs(r + dr, c + dc)
        found = False
        for r in range(n):
            if found:
                break
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r, c)
                    found = True
                    break
        steps = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n:
                        if grid[nr][nc] == 1:
                            return steps
                        if grid[nr][nc] == 0:
                            grid[nr][nc] = 2
                            q.append((nr, nc))
            steps += 1
        return -1""",
        "Flood-fill the first island via DFS, then expand a multi-source BFS over water until touching the second island.",
        "O(n^2)",
        "O(n^2)",
        estimated_time="25 min",
        acceptance_rate=58.0,
    ),
    make_problem(
        1366,
        "Atlassian",
        "rank-teams-by-votes",
        "Rank Teams by Votes",
        "Medium",
        ["Array", "Hash Table", "String", "Sorting", "Counting"],
        "In a special ranking system, each voter gives a rank from highest to lowest to all teams participating in the competition.\n\nThe ordering of teams is decided by who received the most position-one votes. If two or more teams tie in the first position, we consider the second position to resolve the conflict, if they tie again, we continue this process until the ties are resolved. If two or more teams are still tied after considering all positions, we rank them alphabetically based on their team letter.\n\nGiven an array of strings `votes` which is the votes of all voters in the ranking systems. Sort all teams according to the ranking system described above and return *a string of all teams* **sorted**.",
        [
            "1 <= votes.length <= 1000",
            "1 <= votes[i].length <= 26",
            "`votes[i].length == votes[j].length`",
            "All characters of `votes[0]` are unique uppercase English letters.",
        ],
        [
            {"input": 'votes = ["ABC","ACB","ABC","ACB","ACB"]', "output": '"ACB"'},
            {"input": 'votes = ["WXYZ","XYZW"]', "output": '"XWYZ"'},
        ],
        {
            "python": "class Solution:\n    def rankTeams(self, votes: List[str]) -> str:\n        ",
            "javascript": "/**\n * @param {string[]} votes\n * @return {string}\n */\nvar rankTeams = function(votes) {\n    \n};",
        },
        [
            {"input": {"votes": ["ABC", "ACB", "ABC", "ACB", "ACB"]}, "expected_output": "ACB"},
            {"input": {"votes": ["WXYZ", "XYZW"]}, "expected_output": "XWYZ"},
            {"input": {"votes": ["ZMNAGUEDSJYLBOPHRQICWFXTVK"]}, "expected_output": "ZMNAGUEDSJYLBOPHRQICWFXTVK"},
        ],
        [
            "Let `m = len(votes[0])` be the number of teams.",
            "For each team `ch`, build a frequency vector of size `m` counting votes at positions `0..m-1`.",
            "Sort the team characters by negated rank frequencies `[-count[pos] for pos in range(m)]` then alphabetically `ch`.",
            "Join the sorted characters into the final ranking string.",
        ],
        """class Solution:
    def rankTeams(self, votes: List[str]) -> str:
        m = len(votes[0])
        counts = {ch: [0] * m for ch in votes[0]}
        for v in votes:
            for pos, ch in enumerate(v):
                counts[ch][pos] += 1
        teams = sorted(votes[0], key=lambda ch: ([-c for c in counts[ch]], ch))
        return "".join(teams)""",
        "Tally positional vote histograms per team and sort by descending rank counts with alphabetical tie-breaking.",
        "O(n * m + m^2 log m)",
        "O(m^2)",
        estimated_time="20 min",
        acceptance_rate=59.1,
    ),
    make_problem(
        692,
        "Atlassian",
        "top-k-frequent-words",
        "Top K Frequent Words",
        "Medium",
        ["Hash Table", "String", "Trie", "Sorting", "Heap (Priority Queue)"],
        "Given an array of strings `words` and an integer `k`, return *the `k` most frequent strings*.\n\nReturn the answer **sorted** by **the frequency** from highest to lowest. Sort the words with the same frequency by their **lexicographical order**.",
        [
            "1 <= words.length <= 500",
            "1 <= words[i].length <= 10",
            "`words[i]` consists of lowercase English letters.",
            "`k` is in the range `[1, The number of unique words[i]]`",
        ],
        [
            {"input": 'words = ["i","love","leetcode","i","love","coding"], k = 2', "output": '["i","love"]'},
            {"input": 'words = ["the","day","is","sunny","the","the","the","sunny","is","is"], k = 4', "output": '["the","is","sunny","day"]'},
        ],
        {
            "python": "class Solution:\n    def topKFrequent(self, words: List[str], k: int) -> List[str]:\n        ",
            "javascript": "/**\n * @param {string[]} words\n * @param {number} k\n * @return {string[]}\n */\nvar topKFrequent = function(words, k) {\n    \n};",
        },
        [
            {"input": {"words": ["i", "love", "leetcode", "i", "love", "coding"], "k": 2}, "expected_output": ["i", "love"]},
            {"input": {"words": ["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"], "k": 4}, "expected_output": ["the", "is", "sunny", "day"]},
        ],
        [
            "Count word frequencies with `Counter(words)`.",
            "Sort distinct words by key `(-freq[w], w)` so higher frequency comes first and alphabetical breaks ties.",
            "Take the first `k` items.",
            "A size-k min-heap with inverted string ordering achieves `O(n log k)` if `n` is large.",
        ],
        """from collections import Counter
class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        freq = Counter(words)
        return sorted(freq.keys(), key=lambda w: (-freq[w], w))[:k]""",
        "Count occurrences and sort unique words by descending frequency then lexicographical order.",
        "O(n log n)",
        "O(n)",
        estimated_time="18 min",
        acceptance_rate=58.4,
    ),
    make_problem(
        911,
        "Atlassian",
        "online-election",
        "Online Election",
        "Medium",
        ["Array", "Hash Table", "Binary Search", "Design"],
        "You are given two integer arrays `persons` and `times`. In an election, the `i`-th vote was cast for `persons[i]` at time `times[i]`.\n\nFor each query at a time `t`, find the person that was leading the election at time `t`. Votes cast at time `t` will count towards our query. In the case of a tie, the most recent vote (among tied candidates) wins.\n\nImplement the `TopVotedCandidate` class:\n- `TopVotedCandidate(int[] persons, int[] times)` Initializes the object with the `persons` and `times` arrays.\n- `int q(int t)` Returns the number of the person that was leading the election at time `t`.",
        [
            "1 <= persons.length <= 5000",
            "times.length == persons.length",
            "0 <= persons[i] < persons.length",
            "0 <= times[i] <= 10^9",
            "`times` is sorted in a strictly increasing order.",
        ],
        [
            {"input": '["TopVotedCandidate","q","q","q","q","q","q"]\n[[[0,1,1,0,0,1,0],[0,5,10,15,20,25,30]],[3],[12],[25],[15],[24],[8]]', "output": "[null,0,1,1,0,0,1]"},
        ],
        {
            "python": "class TopVotedCandidate:\n\n    def __init__(self, persons: List[int], times: List[int]):\n        \n\n    def q(self, t: int) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} persons\n * @param {number[]} times\n */\nvar TopVotedCandidate = function(persons, times) {\n    \n};\n\n/** \n * @param {number} t\n * @return {number}\n */\nTopVotedCandidate.prototype.q = function(t) {\n    \n};",
        },
        [
            {
                "input": {
                    "ops": ["TopVotedCandidate", "q", "q", "q", "q", "q", "q"],
                    "args": [[[0, 1, 1, 0, 0, 1, 0], [0, 5, 10, 15, 20, 25, 30]], [3], [12], [25], [15], [24], [8]],
                },
                "expected_output": [None, 0, 1, 1, 0, 0, 1],
            },
        ],
        [
            "Precompute the running election leader at each vote timestamp `times[i]`.",
            "Maintain `counts[p]` and update `leader = p` whenever `counts[p] >= counts[leader]` (most recent tie wins!).",
            "Store `self.leaders[i]` aligned with `self.times[i]`.",
            "On `q(t)`, binary search (`bisect_right(times, t) - 1`) to return the leader at that time.",
        ],
        """from bisect import bisect_right
from collections import defaultdict
class TopVotedCandidate:

    def __init__(self, persons: List[int], times: List[int]):
        self.times = times
        self.leaders = []
        counts = defaultdict(int)
        leader = -1
        for p in persons:
            counts[p] += 1
            if leader == -1 or counts[p] >= counts[leader]:
                leader = p
            self.leaders.append(leader)

    def q(self, t: int) -> int:
        idx = bisect_right(self.times, t) - 1
        return self.leaders[idx]""",
        "Precompute the running leader at each timestamp using `>=` for recent-tie priority, then query via binary search.",
        "O(n) init, O(log n) query",
        "O(n)",
        estimated_time="22 min",
        acceptance_rate=52.3,
    ),
    make_problem(
        1297,
        "Atlassian",
        "maximum-number-of-occurrences-of-a-substring",
        "Maximum Number of Occurrences of a Substring",
        "Medium",
        ["Hash Table", "String", "Sliding Window"],
        "Given a string `s`, return the maximum number of occurrences of **any** substring under the following rules:\n- The number of unique characters in the substring must be less than or equal to `maxLetters`.\n- The substring size must be between `minSize` and `maxSize` inclusive.",
        [
            "1 <= s.length <= 10^5",
            "1 <= maxLetters <= 26",
            "1 <= minSize <= maxSize <= min(26, s.length)",
            "`s` consists of only lowercase English letters.",
        ],
        [
            {"input": 's = "aababcaab", maxLetters = 2, minSize = 3, maxSize = 4', "output": "2"},
            {"input": 's = "aaaa", maxLetters = 1, minSize = 3, maxSize = 3', "output": "2"},
        ],
        {
            "python": "class Solution:\n    def maxFreq(self, s: str, maxLetters: int, minSize: int, maxSize: int) -> int:\n        ",
            "javascript": "/**\n * @param {string} s\n * @param {number} maxLetters\n * @param {number} minSize\n * @param {number} maxSize\n * @return {number}\n */\nvar maxFreq = function(s, maxLetters, minSize, maxSize) {\n    \n};",
        },
        [
            {"input": {"s": "aababcaab", "maxLetters": 2, "minSize": 3, "maxSize": 4}, "expected_output": 2},
            {"input": {"s": "aaaa", "maxLetters": 1, "minSize": 3, "maxSize": 3}, "expected_output": 2},
        ],
        [
            "Every longer valid substring contains at least one valid prefix substring of length `minSize`.",
            "Therefore, the most frequent valid substring always has length `minSize`!",
            "Slide a fixed window of length `minSize` over `s`.",
            "Count occurrences of windows having `len(set(sub)) <= maxLetters` and return the max frequency.",
        ],
        """from collections import Counter
class Solution:
    def maxFreq(self, s: str, maxLetters: int, minSize: int, maxSize: int) -> int:
        freq = Counter()
        for i in range(len(s) - minSize + 1):
            sub = s[i:i + minSize]
            if len(set(sub)) <= maxLetters:
                freq[sub] += 1
        return max(freq.values(), default=0)""",
        "Observe that shorter substrings occur at least as often as extensions, so only fixed `minSize` windows need counting.",
        "O(n * minSize)",
        "O(n * minSize)",
        estimated_time="22 min",
        acceptance_rate=53.1,
    ),
    make_problem(
        153,
        "Atlassian",
        "find-minimum-in-rotated-sorted-array",
        "Find Minimum in Rotated Sorted Array",
        "Medium",
        ["Array", "Binary Search"],
        "Suppose an array of length `n` sorted in ascending order is **rotated** between `1` and `n` times.\n\nGiven the sorted rotated array `nums` of **unique** elements, return *the minimum element of this array*.\n\nYou must write an algorithm that runs in `O(log n)` time.",
        [
            "n == nums.length",
            "1 <= n <= 5000",
            "-5000 <= nums[i] <= 5000",
            "All the integers of `nums` are **unique**.",
        ],
        [
            {"input": "nums = [3,4,5,1,2]", "output": "1"},
            {"input": "nums = [4,5,6,7,0,1,2]", "output": "0"},
        ],
        {
            "python": "class Solution:\n    def findMin(self, nums: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar findMin = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [3, 4, 5, 1, 2]}, "expected_output": 1},
            {"input": {"nums": [4, 5, 6, 7, 0, 1, 2]}, "expected_output": 0},
            {"input": {"nums": [11, 13, 15, 17]}, "expected_output": 11},
        ],
        [
            "Compare `nums[mid]` with `nums[hi]`.",
            "If `nums[mid] > nums[hi]`, the pivot minimum lies strictly to the right (`lo = mid + 1`).",
            "Otherwise the minimum is at `mid` or to the left (`hi = mid`).",
            "When `lo == hi`, return `nums[lo]`.",
        ],
        """class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]""",
        "Use binary search comparing midpoint against the right boundary to narrow down the rotation pivot.",
        "O(log n)",
        "O(1)",
        estimated_time="15 min",
        acceptance_rate=51.4,
    ),
    make_problem(
        63,
        "Atlassian",
        "unique-paths-ii",
        "Unique Paths II",
        "Medium",
        ["Array", "Dynamic Programming", "Matrix"],
        "You are given an `m x n` integer array `grid`. There is a robot initially located at the **top-left corner** (`grid[0][0]`). The robot tries to move to the **bottom-right corner** (`grid[m - 1][n - 1]`). The robot can only move either down or right at any point in time.\n\nAn obstacle and space are marked as `1` or `0` respectively in `grid`. A path that the robot takes cannot include **any** square that is an obstacle.\n\nReturn *the number of possible unique paths that the robot can take to reach the bottom-right corner*.",
        [
            "m == obstacleGrid.length, n == obstacleGrid[i].length",
            "1 <= m, n <= 100",
            "`obstacleGrid[i][j]` is `0` or `1`.",
        ],
        [
            {"input": "obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]", "output": "2"},
            {"input": "obstacleGrid = [[0,1],[0,0]]", "output": "1"},
        ],
        {
            "python": "class Solution:\n    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} obstacleGrid\n * @return {number}\n */\nvar uniquePathsWithObstacles = function(obstacleGrid) {\n    \n};",
        },
        [
            {"input": {"obstacleGrid": [[0, 0, 0], [0, 1, 0], [0, 0, 0]]}, "expected_output": 2},
            {"input": {"obstacleGrid": [[0, 1], [0, 0]]}, "expected_output": 1},
            {"input": {"obstacleGrid": [[1]]}, "expected_output": 0},
        ],
        [
            "If `obstacleGrid[0][0] == 1`, zero paths exist.",
            "Maintain a 1D DP row `dp[c]` representing ways to reach column `c`.",
            "If `obstacleGrid[r][c] == 1`, reset `dp[c] = 0`.",
            "Otherwise for `c > 0`, add `dp[c] += dp[c - 1]`.",
        ],
        """class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        if not obstacleGrid or obstacleGrid[0][0] == 1:
            return 0
        cols = len(obstacleGrid[0])
        dp = [0] * cols
        dp[0] = 1
        for row in obstacleGrid:
            for c in range(cols):
                if row[c] == 1:
                    dp[c] = 0
                elif c > 0:
                    dp[c] += dp[c - 1]
        return dp[-1]""",
        "Use rolling 1D DP resetting path counts to zero on obstacle cells.",
        "O(m * n)",
        "O(n)",
        estimated_time="18 min",
        acceptance_rate=42.2,
    ),
    make_problem(
        2598,
        "Atlassian",
        "smallest-missing-non-negative-integer-after-operations",
        "Smallest Missing Non-negative Integer After Operations",
        "Medium",
        ["Array", "Hash Table", "Math", "Greedy"],
        "You are given a **0-indexed** integer array `nums` and an integer `value`.\n\nIn one operation, you can add or subtract `value` from any element of `nums`.\n\nThe **MEX** (minimum excluded) of an array is the smallest missing **non-negative** integer in it. Return *the maximum MEX of `nums` after applying the mentioned operation any number of times*.",
        [
            "1 <= nums.length, value <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        [
            {"input": "nums = [1,-10,7,13,6,8], value = 5", "output": "4"},
            {"input": "nums = [1,-10,7,13,6,8], value = 7", "output": "2"},
        ],
        {
            "python": "class Solution:\n    def findSmallestInteger(self, nums: List[int], value: int) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @param {number} value\n * @return {number}\n */\nvar findSmallestInteger = function(nums, value) {\n    \n};",
        },
        [
            {"input": {"nums": [1, -10, 7, 13, 6, 8], "value": 5}, "expected_output": 4},
            {"input": {"nums": [1, -10, 7, 13, 6, 8], "value": 7}, "expected_output": 2},
        ],
        [
            "Adding or subtracting `value` arbitrarily leaves `x % value` invariant.",
            "So each number `x` can become any non-negative integer congruent to `x % value`.",
            "Count occurrences of each remainder `r = ((x % value) + value) % value`.",
            "Try `mex = 0, 1, 2, ...`; consume one token from `count[mex % value]` until `0` remains.",
        ],
        """from collections import Counter
class Solution:
    def findSmallestInteger(self, nums: List[int], value: int) -> int:
        rem = Counter(x % value for x in nums)
        mex = 0
        while rem[mex % value] > 0:
            rem[mex % value] -= 1
            mex += 1
        return mex""",
        "Group numbers by residue modulo `value` and greedily satisfy consecutive non-negative integers from 0 upward.",
        "O(n)",
        "O(min(n, value))",
        estimated_time="22 min",
        acceptance_rate=40.1,
    ),

    # --- HARD (7) ---
    make_problem(
        1235,
        "Atlassian",
        "maximum-profit-in-job-scheduling",
        "Maximum Profit in Job Scheduling",
        "Hard",
        ["Array", "Binary Search", "Dynamic Programming", "Sorting"],
        "We have `n` jobs, where every job is scheduled to be done from `startTime[i]` to `endTime[i]`, obtaining a profit of `profit[i]`.\n\nYou're given the `startTime`, `endTime` and `profit` arrays, return the maximum profit you can take such that there are no two jobs in the subset with overlapping time range.",
        [
            "1 <= startTime.length == endTime.length == profit.length <= 5 * 10^4",
            "1 <= startTime[i] < endTime[i] <= 10^9",
            "1 <= profit[i] <= 10^4",
        ],
        [
            {"input": "startTime = [1,2,3,3], endTime = [3,4,5,6], profit = [50,10,40,70]", "output": "120"},
            {"input": "startTime = [1,2,3,4,6], endTime = [3,5,10,6,9], profit = [20,20,100,70,60]", "output": "150"},
        ],
        {
            "python": "class Solution:\n    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} startTime\n * @param {number[]} endTime\n * @param {number[]} profit\n * @return {number}\n */\nvar jobScheduling = function(startTime, endTime, profit) {\n    \n};",
        },
        [
            {"input": {"startTime": [1, 2, 3, 3], "endTime": [3, 4, 5, 6], "profit": [50, 10, 40, 70]}, "expected_output": 120},
            {"input": {"startTime": [1, 2, 3, 4, 6], "endTime": [3, 5, 10, 6, 9], "profit": [20, 20, 100, 70, 60]}, "expected_output": 150},
        ],
        [
            "Sort jobs by `endTime` (or `startTime`).",
            "With jobs sorted by end time, let `dp[i]` be max profit considering the first `i` jobs.",
            "For job `i = (s, e, p)`, binary search the latest prior job whose `end <= s`.",
            "Transition `dp[i + 1] = max(dp[i], p + dp[prev_idx])`.",
        ],
        """from bisect import bisect_right
class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        jobs = sorted(zip(endTime, startTime, profit))
        ends = [j[0] for j in jobs]
        dp = [0] * (len(jobs) + 1)
        for i, (e, s, p) in enumerate(jobs):
            prev = bisect_right(ends, s)
            dp[i + 1] = max(dp[i], p + dp[prev])
        return dp[-1]""",
        "Sort intervals by end time and use DP with binary search to transition from the latest non-overlapping job.",
        "O(n log n)",
        "O(n)",
        estimated_time="30 min",
        acceptance_rate=54.3,
    ),
    make_problem(
        239,
        "Atlassian",
        "sliding-window-maximum",
        "Sliding Window Maximum",
        "Hard",
        ["Array", "Queue", "Sliding Window", "Heap (Priority Queue)", "Monotonic Queue"],
        "You are given an array of integers `nums`, there is a sliding window of size `k` which is moving from the very left of the array to the very right. You can only see the `k` numbers in the window. Each time the sliding window moves right by one position.\n\nReturn *the max sliding window*.",
        [
            "1 <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
            "1 <= k <= nums.length",
        ],
        [
            {"input": "nums = [1,3,-1,-3,5,3,6,7], k = 3", "output": "[3,3,5,5,6,7]"},
            {"input": "nums = [1], k = 1", "output": "[1]"},
        ],
        {
            "python": "class Solution:\n    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @param {number} k\n * @return {number[]}\n */\nvar maxSlidingWindow = function(nums, k) {\n    \n};",
        },
        [
            {"input": {"nums": [1, 3, -1, -3, 5, 3, 6, 7], "k": 3}, "expected_output": [3, 3, 5, 5, 6, 7]},
            {"input": {"nums": [1], "k": 1}, "expected_output": [1]},
            {"input": {"nums": [9, 10, 9, -7, -4, -8, 2, -6], "k": 5}, "expected_output": [10, 10, 9, 2]},
        ],
        [
            "Keep a deque of indices whose values are strictly decreasing.",
            "Pop smaller or equal values from the right before pushing index `i`.",
            "Pop from the left if `dq[0] <= i - k` (expired out of window).",
            "Once `i >= k - 1`, append `nums[dq[0]]` to the result.",
        ],
        """from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()
        res = []
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res""",
        "Maintain a monotonic decreasing deque of indices so each window maximum is at the front in `O(1)` amortized time.",
        "O(n)",
        "O(k)",
        estimated_time="28 min",
        acceptance_rate=46.9,
    ),
    make_problem(
        2577,
        "Atlassian",
        "minimum-time-to-visit-a-cell-in-a-grid",
        "Minimum Time to Visit a Cell In a Grid",
        "Hard",
        ["Array", "Breadth-First Search", "Graph", "Heap (Priority Queue)", "Matrix", "Shortest Path"],
        "You are given a `m x n` matrix `grid` consisting of **non-negative** integers where `grid[row][col]` represents the **minimum** time required to be able to visit the cell `(row, col)`, which means you can visit the cell `(row, col)` only when the time you visit it is greater than or equal to `grid[row][col]`.\n\nYou are standing in the **top-left** cell `(0, 0)` in the `0`-th second, and you must move to **any** adjacent cell in the four directions: up, down, left, and right. Each move takes `1` second.\n\nReturn *the **minimum** time required in which you can visit the bottom-right cell of the matrix*. If you cannot visit the bottom-right cell, then return `-1`.",
        [
            "m == grid.length, n == grid[i].length",
            "2 <= m, n <= 1000",
            "0 <= grid[i][j] <= 10^5",
            "grid[0][0] == 0",
        ],
        [
            {"input": "grid = [[0,1,3,2],[5,1,2,5],[4,3,8,6]]", "output": "7"},
            {"input": "grid = [[0,2,4],[3,2,1],[1,0,4]]", "output": "-1"},
        ],
        {
            "python": "class Solution:\n    def minimumTime(self, grid: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} grid\n * @return {number}\n */\nvar minimumTime = function(grid) {\n    \n};",
        },
        [
            {"input": {"grid": [[0, 1, 3, 2], [5, 1, 2, 5], [4, 3, 8, 6]]}, "expected_output": 7},
            {"input": {"grid": [[0, 2, 4], [3, 2, 1], [1, 0, 4]]}, "expected_output": -1},
        ],
        [
            "If both `grid[0][1] > 1` and `grid[1][0] > 1`, you are trapped at `(0, 0)` -> return `-1`.",
            "Otherwise, you can stall time by bouncing back and forth (`+2` seconds per round trip).",
            "Thus reaching a neighbor at `grid[nr][nc]` starting from time `t` takes `max(t + 1, grid[nr][nc] + parity_wait)`, where `parity_wait = 1` if `(grid[nr][nc] - t) % 2 == 0` else `0`.",
            "Use Dijkstra's algorithm with a min-heap `(time, r, c)`.",
        ],
        """import heapq
class Solution:
    def minimumTime(self, grid: List[List[int]]) -> int:
        if grid[0][1] > 1 and grid[1][0] > 1:
            return -1
        m, n = len(grid), len(grid[0])
        dist = [[10**18] * n for _ in range(m)]
        dist[0][0] = 0
        pq = [(0, 0, 0)]
        while pq:
            t, r, c = heapq.heappop(pq)
            if r == m - 1 and c == n - 1:
                return t
            if t > dist[r][c]:
                continue
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    wait = 1 if (grid[nr][nc] - t) % 2 == 0 else 0
                    nt = max(t + 1, grid[nr][nc] + wait)
                    if nt < dist[nr][nc]:
                        dist[nr][nc] = nt
                        heapq.heappush(pq, (nt, nr, nc))
        return -1""",
        "Run Dijkstra where bouncing adds even time offsets to respect cell opening thresholds and parity.",
        "O(m * n * log(m * n))",
        "O(m * n)",
        estimated_time="35 min",
        acceptance_rate=59.3,
    ),
    make_problem(
        1639,
        "Atlassian",
        "number-of-ways-to-form-a-target-string-given-a-dictionary",
        "Number of Ways to Form a Target String Given a Dictionary",
        "Hard",
        ["Array", "String", "Dynamic Programming"],
        "You are given a list of strings of the **same length** `words` and a string `target`.\n\nYour task is to form `target` using the given `words` under the following rules:\n- `target` should be formed from left to right.\n- To form the `i`-th character of `target`, you can choose the `k`-th character of the `j`-th string in `words` if `target[i] == words[j][k]`.\n- Once you use the `k`-th character of the `j`-th string of `words`, you **can no longer use** the `x`-th character of any string in `words` where `x <= k`.\n\nReturn *the number of ways to form `target` from `words`*. Since the answer may be too large, return it **modulo** `10^9 + 7`.",
        [
            "1 <= words.length <= 1000",
            "1 <= words[i].length <= 1000",
            "All strings in `words` have the same length.",
            "1 <= target.length <= 1000",
        ],
        [
            {"input": 'words = ["acca","bbbb","caca"], target = "aba"', "output": "6"},
            {"input": 'words = ["abba","baab"], target = "bab"', "output": "4"},
        ],
        {
            "python": "class Solution:\n    def numWays(self, words: List[str], target: str) -> int:\n        ",
            "javascript": "/**\n * @param {string[]} words\n * @param {string} target\n * @return {number}\n */\nvar numWays = function(words, target) {\n    \n};",
        },
        [
            {"input": {"words": ["acca", "bbbb", "caca"], "target": "aba"}, "expected_output": 6},
            {"input": {"words": ["abba", "baab"], "target": "bab"}, "expected_output": 4},
        ],
        [
            "Notice only column index `k` matters, not which word `j` supplied the character.",
            "Precompute `freq[k][ch]` for each column `k` across all words.",
            "Iterate column `k` from `0` to `W - 1` and update `dp[i]` backward from `len(target)` down to `1`.",
            "`dp[i] += dp[i - 1] * freq[k][target[i - 1]]` mod `10^9 + 7`.",
        ],
        """class Solution:
    def numWays(self, words: List[str], target: str) -> int:
        MOD = 10**9 + 7
        W, T = len(words[0]), len(target)
        freq = [[0] * 26 for _ in range(W)]
        for w in words:
            for k, ch in enumerate(w):
                freq[k][ord(ch) - 97] += 1
        dp = [0] * (T + 1)
        dp[0] = 1
        for k in range(W):
            for i in range(T, 0, -1):
                c = freq[k][ord(target[i - 1]) - 97]
                if c:
                    dp[i] = (dp[i] + dp[i - 1] * c) % MOD
        return dp[T]""",
        "Aggregate character counts per column and run 1D column-by-column DP over `target` prefixes.",
        "O(W * N + W * T)",
        "O(W + T)",
        estimated_time="35 min",
        acceptance_rate=56.4,
    ),
    make_problem(
        2484,
        "Atlassian",
        "count-palindromic-subsequences",
        "Count Palindromic Subsequences",
        "Hard",
        ["String", "Dynamic Programming"],
        "Given a string of digits `s`, return *the number of **palindromic subsequences** of `s` having length `5`*. Since the answer may be very large, return it **modulo** `10^9 + 7`.",
        [
            "1 <= s.length <= 10^4",
            "`s` consists of digits.",
        ],
        [
            {"input": 's = "103301"', "output": "2"},
            {"input": 's = "0000000"', "output": "21"},
        ],
        {
            "python": "class Solution:\n    def countPalindromes(self, s: str) -> int:\n        ",
            "javascript": "/**\n * @param {string} s\n * @return {number}\n */\nvar countPalindromes = function(s) {\n    \n};",
        },
        [
            {"input": {"s": "103301"}, "expected_output": 2},
            {"input": {"s": "0000000"}, "expected_output": 21},
            {"input": {"s": "9999900000"}, "expected_output": 2},
        ],
        [
            "Every length-5 palindrome has the shape `a b c b a` around a middle digit `c` at index `i`.",
            "Since digits are only `0..9`, there are only `10 * 10 = 100` possible pairs `(a, b)`!",
            "Precompute `pre[i]` (counts of pair `(a, b)` strictly before `i`) and `suf[i]` (counts of `(b, a)` strictly after `i`).",
            "At each center `i`, add `sum(pre_pairs[a][b] * suf_pairs[a][b])` over all `100` digit pairs.",
        ],
        """class Solution:
    def countPalindromes(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)
        digits = [int(ch) for ch in s]
        pre = [[0] * 100 for _ in range(n)]
        cnt = [0] * 10
        pairs = [0] * 100
        for i, d in enumerate(digits):
            pre[i] = pairs[:]
            for prev_d in range(10):
                pairs[prev_d * 10 + d] += cnt[prev_d]
            cnt[d] += 1
        cnt = [0] * 10
        pairs = [0] * 100
        ans = 0
        for i in range(n - 1, -1, -1):
            for p in range(100):
                ans = (ans + pre[i][p] * pairs[p]) % MOD
            d = digits[i]
            for next_d in range(10):
                pairs[next_d * 10 + d] += cnt[next_d]
            cnt[d] += 1
        return ans""",
        "Count left/right 2-digit subsequence patterns `(a, b)` around each center index across all 100 digit pairs.",
        "O(100 * n)",
        "O(100 * n)",
        estimated_time="40 min",
        acceptance_rate=39.1,
    ),
    make_problem(
        1220,
        "Atlassian",
        "count-vowels-permutation",
        "Count Vowels Permutation",
        "Hard",
        ["Dynamic Programming"],
        "Given an integer `n`, your task is to count how many strings of length `n` can be formed under the following rules:\n- Each character is a lower case vowel (`'a'`, `'e'`, `'i'`, `'o'`, `'u'`)\n- Each vowel `'a'` may only be followed by an `'e'`.\n- Each vowel `'e'` may only be followed by an `'a'` or an `'i'`.\n- Each vowel `'i'` **may not** be followed by another `'i'`.\n- Each vowel `'o'` may only be followed by an `'i'` or a `'u'`.\n- Each vowel `'u'` may only be followed by an `'a'`.\n\nSince the answer may be too large, return it modulo `10^9 + 7`.",
        ["1 <= n <= 2 * 10^4"],
        [
            {"input": "n = 1", "output": "5"},
            {"input": "n = 2", "output": "10"},
        ],
        {
            "python": "class Solution:\n    def countVowelPermutation(self, n: int) -> int:\n        ",
            "javascript": "/**\n * @param {number} n\n * @return {number}\n */\nvar countVowelPermutation = function(n) {\n    \n};",
        },
        [
            {"input": {"n": 1}, "expected_output": 5},
            {"input": {"n": 2}, "expected_output": 10},
            {"input": {"n": 5}, "expected_output": 68},
        ],
        [
            "Track five state counts `(a, e, i, o, u)` representing strings of current length ending in each vowel.",
            "Invert the transition graph to see which vowels can precede each vowel:",
            "`a <- e + i + u`, `e <- a + i`, `i <- e + o`, `o <- i`, `u <- i + o`.",
            "Iterate `n - 1` steps modulo `10^9 + 7` and sum all five counts.",
        ],
        """class Solution:
    def countVowelPermutation(self, n: int) -> int:
        MOD = 10**9 + 7
        a = e = i = o = u = 1
        for _ in range(n - 1):
            a, e, i, o, u = (
                (e + i + u) % MOD,
                (a + i) % MOD,
                (e + o) % MOD,
                i % MOD,
                (i + o) % MOD,
            )
        return (a + e + i + o + u) % MOD""",
        "Track the 5 vowel-ending DP states using constant-space transitions over `n - 1` steps.",
        "O(n)",
        "O(1)",
        estimated_time="20 min",
        acceptance_rate=61.4,
    ),
    make_problem(
        829,
        "Atlassian",
        "consecutive-numbers-sum",
        "Consecutive Numbers Sum",
        "Hard",
        ["Math", "Enumeration"],
        "Given an integer `n`, return *the number of ways you can write `n` as the sum of consecutive positive integers*.",
        ["1 <= n <= 10^9"],
        [
            {"input": "n = 5", "output": "2"},
            {"input": "n = 9", "output": "3"},
            {"input": "n = 15", "output": "4"},
        ],
        {
            "python": "class Solution:\n    def consecutiveNumbersSum(self, n: int) -> int:\n        ",
            "javascript": "/**\n * @param {number} n\n * @return {number}\n */\nvar consecutiveNumbersSum = function(n) {\n    \n};",
        },
        [
            {"input": {"n": 5}, "expected_output": 2},
            {"input": {"n": 9}, "expected_output": 3},
            {"input": {"n": 15}, "expected_output": 4},
        ],
        [
            "If `k` consecutive integers starting at `x >= 1` sum to `n`, then `k*x + k*(k - 1)/2 = n`.",
            "Rearrange: `n - k*(k - 1)/2 = k*x`, so `n - k*(k - 1)//2` must be positive and divisible by `k`.",
            "Notice `k*(k - 1)/2 < n` limits `k` to roughly `sqrt(2*n)`.",
            "Loop `k = 1, 2, ...` while `k*(k - 1)//2 < n` and count valid `k`.",
        ],
        """class Solution:
    def consecutiveNumbersSum(self, n: int) -> int:
        ans = 0
        k = 1
        while k * (k - 1) // 2 < n:
            if (n - k * (k - 1) // 2) % k == 0:
                ans += 1
            k += 1
        return ans""",
        "Enumerate valid sequence lengths `k` up to `sqrt(2n)` checking whether `n - k(k-1)/2` divides evenly by `k`.",
        "O(sqrt(n))",
        "O(1)",
        estimated_time="25 min",
        acceptance_rate=41.5,
    ),
]
