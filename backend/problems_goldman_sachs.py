from .problem_builder import make_problem

GOLDMAN_SACHS_PROBLEMS = [
    # --- EASY (6) ---
    make_problem(
        387,
        "Goldman Sachs",
        "first-unique-character-in-a-string",
        "First Unique Character in a String",
        "Easy",
        ["Hash Table", "String", "Queue", "Counting"],
        "Given a string `s`, find the first non-repeating character in it and return its index. If it does not exist, return `-1`.",
        [
            "1 <= s.length <= 10^5",
            "`s` consists of only lowercase English letters.",
        ],
        [
            {"input": 's = "leetcode"', "output": "0"},
            {"input": 's = "loveleetcode"', "output": "2"},
            {"input": 's = "aabb"', "output": "-1"},
        ],
        {
            "python": "class Solution:\n    def firstUniqChar(self, s: str) -> int:\n        ",
            "javascript": "/**\n * @param {string} s\n * @return {number}\n */\nvar firstUniqChar = function(s) {\n    \n};",
        },
        [
            {"input": {"s": "leetcode"}, "expected_output": 0},
            {"input": {"s": "loveleetcode"}, "expected_output": 2},
            {"input": {"s": "aabb"}, "expected_output": -1},
        ],
        [
            "Count the frequency of every character in `s`.",
            "Iterate through `s` a second time from left to right.",
            "Return the first index `i` where `count[s[i]] == 1`.",
            "Return `-1` if no unique character exists.",
        ],
        """from collections import Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = Counter(s)
        for i, ch in enumerate(s):
            if freq[ch] == 1:
                return i
        return -1""",
        "Count character frequencies and scan left-to-right for the first index with count 1.",
        "O(n)",
        "O(1)",
        estimated_time="10 min",
        acceptance_rate=62.5,
    ),
    make_problem(
        724,
        "Goldman Sachs",
        "find-pivot-index",
        "Find Pivot Index",
        "Easy",
        ["Array", "Prefix Sum"],
        "Given an array of integers `nums`, calculate the **pivot index** of this array.\n\nThe **pivot index** is the index where the sum of all the numbers **strictly** to the left of the index is equal to the sum of all the numbers **strictly** to the index's right.\n\nReturn *the **leftmost pivot index***. If no such index exists, return `-1`.",
        [
            "1 <= nums.length <= 10^4",
            "-1000 <= nums[i] <= 1000",
        ],
        [
            {"input": "nums = [1,7,3,6,5,6]", "output": "3"},
            {"input": "nums = [1,2,3]", "output": "-1"},
            {"input": "nums = [2,1,-1]", "output": "0"},
        ],
        {
            "python": "class Solution:\n    def pivotIndex(self, nums: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar pivotIndex = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [1, 7, 3, 6, 5, 6]}, "expected_output": 3},
            {"input": {"nums": [1, 2, 3]}, "expected_output": -1},
            {"input": {"nums": [2, 1, -1]}, "expected_output": 0},
        ],
        [
            "Compute `total = sum(nums)` first.",
            "Maintain `left_sum` as you scan index `i`.",
            "The right sum equals `total - left_sum - nums[i]`.",
            "Return `i` at the first index where `left_sum == total - left_sum - nums[i]`.",
        ],
        """class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums)
        left = 0
        for i, x in enumerate(nums):
            if left == total - left - x:
                return i
            left += x
        return -1""",
        "Track running left prefix sum against `total - left - nums[i]` in a single pass.",
        "O(n)",
        "O(1)",
        estimated_time="10 min",
        acceptance_rate=58.6,
    ),
    make_problem(
        326,
        "Goldman Sachs",
        "power-of-three",
        "Power of Three",
        "Easy",
        ["Math", "Recursion"],
        "Given an integer `n`, return *`true` if it is a power of three. Otherwise, return `false`*.\n\nAn integer `n` is a power of three, if there exists an integer `x` such that `n == 3^x`.",
        ["-2^31 <= n <= 2^31 - 1"],
        [
            {"input": "n = 27", "output": "true"},
            {"input": "n = 0", "output": "false"},
            {"input": "n = -1", "output": "false"},
        ],
        {
            "python": "class Solution:\n    def isPowerOfThree(self, n: int) -> bool:\n        ",
            "javascript": "/**\n * @param {number} n\n * @return {boolean}\n */\nvar isPowerOfThree = function(n) {\n    \n};",
        },
        [
            {"input": {"n": 27}, "expected_output": True},
            {"input": {"n": 0}, "expected_output": False},
            {"input": {"n": 9}, "expected_output": True},
            {"input": {"n": 45}, "expected_output": False},
        ],
        [
            "Non-positive integers (`n <= 0`) can never be powers of 3.",
            "Repeatedly divide `n` by `3` while `n % 3 == 0`.",
            "Check whether the reduced value equals `1`.",
            "Loop-free trick: in signed 32-bit integers, the largest power of 3 is `3^19 = 1162261467`, so `1162261467 % n == 0` also works.",
        ],
        """class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        return n > 0 and 1162261467 % n == 0""",
        "Exploit 3 being prime so any 32-bit power of 3 divides `3^19 = 1162261467` cleanly.",
        "O(1)",
        "O(1)",
        estimated_time="8 min",
        acceptance_rate=47.0,
    ),
    make_problem(
        283,
        "Goldman Sachs",
        "move-zeroes",
        "Move Zeroes",
        "Easy",
        ["Array", "Two Pointers"],
        "Given an integer array `nums`, move all `0`'s to the end of it while maintaining the relative order of the non-zero elements.\n\n**Note** that you must do this in-place without making a copy of the array.",
        [
            "1 <= nums.length <= 10^4",
            "-2^31 <= nums[i] <= 2^31 - 1",
        ],
        [
            {"input": "nums = [0,1,0,3,12]", "output": "[1,3,12,0,0]"},
            {"input": "nums = [0]", "output": "[0]"},
        ],
        {
            "python": "class Solution:\n    def moveZeroes(self, nums: List[int]) -> None:\n        \"\"\"\n        Do not return anything, modify nums in-place instead.\n        \"\"\"\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {void} Do not return anything, modify nums in-place instead.\n */\nvar moveZeroes = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [0, 1, 0, 3, 12]}, "expected_output": [1, 3, 12, 0, 0]},
            {"input": {"nums": [0]}, "expected_output": [0]},
            {"input": {"nums": [1, 0, 2, 0, 3]}, "expected_output": [1, 2, 3, 0, 0]},
        ],
        [
            "Keep a `write` pointer initialized to `0` tracking where the next non-zero should land.",
            "Scan `read` from `0` to `len(nums) - 1`.",
            "Whenever `nums[read] != 0`, swap `nums[write]` and `nums[read]` and increment `write`.",
            "Relative order of all non-zero elements stays preserved in-place.",
        ],
        """class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        w = 0
        for r in range(len(nums)):
            if nums[r] != 0:
                nums[w], nums[r] = nums[r], nums[w]
                w += 1""",
        "Use a slow write pointer to partition non-zero values to the front in-place while preserving relative order.",
        "O(n)",
        "O(1)",
        estimated_time="10 min",
        acceptance_rate=62.1,
    ),
    make_problem(
        657,
        "Goldman Sachs",
        "robot-return-to-origin",
        "Robot Return to Origin",
        "Easy",
        ["String", "Simulation"],
        "There is a robot starting at the position `(0, 0)`, the origin, on a 2D plane. Given a sequence of its moves, judge if this robot **ends up at `(0, 0)`** after it completes its moves.\n\nYou are given a string `moves` that represents the move sequence of the robot where `moves[i]` represents its `i`-th move. Valid moves are `'R'` (right), `'L'` (left), `'U'` (up), and `'D'` (down).\n\nReturn `true` *if the robot returns to the origin after it finishes all of its moves, or `false` otherwise*.",
        [
            "1 <= moves.length <= 2 * 10^4",
            "`moves` only contains the characters `'U'`, `'D'`, `'L'` and `'R'`.",
        ],
        [
            {"input": 'moves = "UD"', "output": "true"},
            {"input": 'moves = "LL"', "output": "false"},
        ],
        {
            "python": "class Solution:\n    def judgeCircle(self, moves: str) -> bool:\n        ",
            "javascript": "/**\n * @param {string} moves\n * @return {boolean}\n */\nvar judgeCircle = function(moves) {\n    \n};",
        },
        [
            {"input": {"moves": "UD"}, "expected_output": True},
            {"input": {"moves": "LL"}, "expected_output": False},
            {"input": {"moves": "UDLR"}, "expected_output": True},
        ],
        [
            "Track `(x, y)` coordinates starting from `(0, 0)`.",
            "Every `'U'` cancels `'D'`, and every `'L'` cancels `'R'`.",
            "Return `True` iff `#U == #D` and `#L == #R`.",
        ],
        """class Solution:
    def judgeCircle(self, moves: str) -> bool:
        return moves.count("U") == moves.count("D") and moves.count("L") == moves.count("R")""",
        "Verify opposing horizontal and vertical move counts balance out.",
        "O(n)",
        "O(1)",
        estimated_time="8 min",
        acceptance_rate=76.0,
    ),
    make_problem(
        532,
        "Goldman Sachs",
        "k-diff-pairs-in-an-array",
        "K-diff Pairs in an Array",
        "Easy",
        ["Array", "Hash Table", "Two Pointers", "Binary Search", "Sorting"],
        "Given an array of integers `nums` and an integer `k`, return *the number of **unique** k-diff pairs in the array*.\n\nA **k-diff** pair is an integer pair `(nums[i], nums[j])`, where `0 <= i, j < nums.length`, `i != j`, and `|nums[i] - nums[j]| == k`.",
        [
            "1 <= nums.length <= 10^4",
            "-10^7 <= nums[i] <= 10^7",
            "0 <= k <= 10^7",
        ],
        [
            {"input": "nums = [3,1,4,1,5], k = 2", "output": "2"},
            {"input": "nums = [1,2,3,4,5], k = 1", "output": "4"},
            {"input": "nums = [1,3,1,5,4], k = 0", "output": "1"},
        ],
        {
            "python": "class Solution:\n    def findPairs(self, nums: List[int], k: int) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @param {number} k\n * @return {number}\n */\nvar findPairs = function(nums, k) {\n    \n};",
        },
        [
            {"input": {"nums": [3, 1, 4, 1, 5], "k": 2}, "expected_output": 2},
            {"input": {"nums": [1, 2, 3, 4, 5], "k": 1}, "expected_output": 4},
            {"input": {"nums": [1, 3, 1, 5, 4], "k": 0}, "expected_output": 1},
        ],
        [
            "Count frequencies of each distinct value using `Counter(nums)`.",
            "Special case `k == 0`: count values with frequency `>= 2`.",
            "For `k > 0`: count unique `x` such that `x + k` also appears in the frequency map.",
        ],
        """from collections import Counter
class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        freq = Counter(nums)
        if k == 0:
            return sum(1 for v in freq.values() if v >= 2)
        return sum(1 for x in freq if (x + k) in freq)""",
        "Use a frequency counter to count distinct pairs `(x, x + k)` for `k > 0` or duplicates for `k == 0`.",
        "O(n)",
        "O(n)",
        estimated_time="15 min",
        acceptance_rate=42.8,
    ),

    # --- MEDIUM (12) ---
    make_problem(
        526,
        "Goldman Sachs",
        "beautiful-arrangement",
        "Beautiful Arrangement",
        "Medium",
        ["Array", "Dynamic Programming", "Backtracking", "Bit Manipulation", "Bitmask"],
        "Suppose you have `n` integers labeled `1` through `n`. A permutation of those `n` integers `perm` (**1-indexed**) is considered a **beautiful arrangement** if for every `i` (`1 <= i <= n`), **either** of the following is true:\n- `perm[i]` is divisible by `i`.\n- `i` is divisible by `perm[i]`.\n\nGiven an integer `n`, return *the **number** of the **beautiful arrangements** that you can construct*.",
        ["1 <= n <= 15"],
        [
            {"input": "n = 2", "output": "2"},
            {"input": "n = 1", "output": "1"},
        ],
        {
            "python": "class Solution:\n    def countArrangement(self, n: int) -> int:\n        ",
            "javascript": "/**\n * @param {number} n\n * @return {number}\n */\nvar countArrangement = function(n) {\n    \n};",
        },
        [
            {"input": {"n": 2}, "expected_output": 2},
            {"input": {"n": 1}, "expected_output": 1},
            {"input": {"n": 4}, "expected_output": 8},
        ],
        [
            "`n <= 15`, so memoized bitmask DFS or backtracking works well.",
            "Try placing numbers starting from position `n` down to `1` (more constrained first) or `1` to `n`.",
            "Only place unused number `x` at index `pos` if `x % pos == 0 or pos % x == 0`.",
            "Memoize on `mask` since `pos = mask.bit_count() + 1` is determined by `mask`.",
        ],
        """class Solution:
    def countArrangement(self, n: int) -> int:
        from functools import lru_cache
        @lru_cache(None)
        def dfs(pos, mask):
            if pos == 0:
                return 1
            total = 0
            for x in range(1, n + 1):
                if not (mask >> x) & 1 and (x % pos == 0 or pos % x == 0):
                    total += dfs(pos - 1, mask | (1 << x))
            return total
        return dfs(n, 0)""",
        "Run top-down bitmask DP assigning each position from `n` down to `1` using divisibility constraints.",
        "O(n * 2^n)",
        "O(2^n)",
        estimated_time="22 min",
        acceptance_rate=64.4,
    ),
    make_problem(
        939,
        "Goldman Sachs",
        "minimum-area-rectangle",
        "Minimum Area Rectangle",
        "Medium",
        ["Array", "Hash Table", "Math", "Geometry", "Sorting"],
        "You are given an array of points in the **X-Y** plane `points` where `points[i] = [x_i, y_i]`.\n\nReturn *the minimum area of a rectangle formed from these points, with sides parallel to the X and Y axes*. If there is not any such rectangle, return `0`.",
        [
            "1 <= points.length <= 500",
            "0 <= x_i, y_i <= 4 * 10^4",
            "All the given points are **unique**.",
        ],
        [
            {"input": "points = [[1,1],[1,3],[3,1],[3,3],[2,2]]", "output": "4"},
            {"input": "points = [[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]]", "output": "2"},
        ],
        {
            "python": "class Solution:\n    def minAreaRect(self, points: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} points\n * @return {number}\n */\nvar minAreaRect = function(points) {\n    \n};",
        },
        [
            {"input": {"points": [[1, 1], [1, 3], [3, 1], [3, 3], [2, 2]]}, "expected_output": 4},
            {"input": {"points": [[1, 1], [1, 3], [3, 1], [3, 3], [4, 1], [4, 3]]}, "expected_output": 2},
            {"input": {"points": [[1, 1], [2, 2]]}, "expected_output": 0},
        ],
        [
            "Store all points `(x, y)` in a set for O(1) lookup.",
            "Any axis-aligned rectangle is uniquely determined by two diagonal corners `(x1, y1)` and `(x2, y2)` with `x1 != x2` and `y1 != y2`.",
            "Check if the other two corners `(x1, y2)` and `(x2, y1)` exist in the set.",
            "Minimize `abs(x1 - x2) * abs(y1 - y2)` over all valid diagonal pairs.",
        ],
        """class Solution:
    def minAreaRect(self, points: List[List[int]]) -> int:
        pts = {(x, y) for x, y in points}
        n = len(points)
        best = float("inf")
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                if x1 != x2 and y1 != y2:
                    if (x1, y2) in pts and (x2, y1) in pts:
                        area = abs(x1 - x2) * abs(y1 - y2)
                        if area < best:
                            best = area
        return 0 if best == float("inf") else best""",
        "Iterate over pairs of diagonal corners and test O(1) membership of the remaining two rectangle vertices.",
        "O(n^2)",
        "O(n)",
        estimated_time="22 min",
        acceptance_rate=54.3,
    ),
    make_problem(
        134,
        "Goldman Sachs",
        "gas-station",
        "Gas Station",
        "Medium",
        ["Array", "Greedy"],
        "There are `n` gas stations along a circular route, where the amount of gas at the `i`-th station is `gas[i]`.\n\nYou have a car with an unlimited gas tank and it costs `cost[i]` of gas to travel from the `i`-th station to its next `(i + 1)`-th station. You begin the journey with an empty tank at one of the gas stations.\n\nGiven two integer arrays `gas` and `cost`, return *the starting gas station's index if you can travel around the circuit once in the clockwise direction, otherwise return `-1`*.",
        [
            "n == gas.length == cost.length",
            "1 <= n <= 10^5",
            "0 <= gas[i], cost[i] <= 10^4",
        ],
        [
            {"input": "gas = [1,2,3,4,5], cost = [3,4,5,1,2]", "output": "3"},
            {"input": "gas = [2,3,4], cost = [3,4,3]", "output": "-1"},
        ],
        {
            "python": "class Solution:\n    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} gas\n * @param {number[]} cost\n * @return {number}\n */\nvar canCompleteCircuit = function(gas, cost) {\n    \n};",
        },
        [
            {"input": {"gas": [1, 2, 3, 4, 5], "cost": [3, 4, 5, 1, 2]}, "expected_output": 3},
            {"input": {"gas": [2, 3, 4], "cost": [3, 4, 3]}, "expected_output": -1},
        ],
        [
            "If `sum(gas) < sum(cost)`, no full circuit is ever possible.",
            "Track `total_tank` and `cur_tank` with `start = 0`.",
            "Whenever `cur_tank < 0` after station `i`, no station in `[start..i]` can finish the loop, so reset `start = i + 1` and `cur_tank = 0`.",
            "If `total_tank >= 0` at the end, return `start`.",
        ],
        """class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        tank = start = 0
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            if tank < 0:
                start = i + 1
                tank = 0
        return start""",
        "Use a single greedy pass resetting the candidate starting station whenever the running tank dips negative.",
        "O(n)",
        "O(1)",
        estimated_time="20 min",
        acceptance_rate=45.9,
    ),
    make_problem(
        64,
        "Goldman Sachs",
        "minimum-path-sum",
        "Minimum Path Sum",
        "Medium",
        ["Array", "Dynamic Programming", "Matrix"],
        "Given a `m x n` `grid` filled with non-negative numbers, find a path from top left to bottom right, which minimizes the sum of all numbers along its path.\n\n**Note:** You can only move either down or right at any point in time.",
        [
            "m == grid.length, n == grid[i].length",
            "1 <= m, n <= 200",
            "0 <= grid[i][j] <= 200",
        ],
        [
            {"input": "grid = [[1,3,1],[1,5,1],[4,2,1]]", "output": "7"},
            {"input": "grid = [[1,2,3],[4,5,6]]", "output": "12"},
        ],
        {
            "python": "class Solution:\n    def minPathSum(self, grid: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} grid\n * @return {number}\n */\nvar minPathSum = function(grid) {\n    \n};",
        },
        [
            {"input": {"grid": [[1, 3, 1], [1, 5, 1], [4, 2, 1]]}, "expected_output": 7},
            {"input": {"grid": [[1, 2, 3], [4, 5, 6]]}, "expected_output": 12},
        ],
        [
            "Only moving right or down means cell `(r, c)` comes from `(r - 1, c)` or `(r, c - 1)`.",
            "Maintain a 1D DP row `dp[c]` initialized from row 0 prefix sums.",
            "For each subsequent row `r`, set `dp[0] += grid[r][0]` and `dp[c] = grid[r][c] + min(dp[c], dp[c - 1])`.",
        ],
        """class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [0] * n
        dp[0] = grid[0][0]
        for c in range(1, n):
            dp[c] = dp[c - 1] + grid[0][c]
        for r in range(1, m):
            dp[0] += grid[r][0]
            for c in range(1, n):
                dp[c] = grid[r][c] + min(dp[c], dp[c - 1])
        return dp[-1]""",
        "Apply 1D rolling dynamic programming taking the cheaper of top and left incoming paths.",
        "O(m * n)",
        "O(n)",
        estimated_time="15 min",
        acceptance_rate=64.9,
    ),
    make_problem(
        238,
        "Goldman Sachs",
        "product-of-array-except-self",
        "Product of Array Except Self",
        "Medium",
        ["Array", "Prefix Sum"],
        "Given an integer array `nums`, return *an array `answer` such that `answer[i]` is equal to the product of all the elements of `nums` except `nums[i]`*.\n\nYou must write an algorithm that runs in `O(n)` time and without using the division operation.",
        [
            "2 <= nums.length <= 10^5",
            "-30 <= nums[i] <= 30",
        ],
        [
            {"input": "nums = [1,2,3,4]", "output": "[24,12,8,6]"},
            {"input": "nums = [-1,1,0,-3,3]", "output": "[0,0,9,0,0]"},
        ],
        {
            "python": "class Solution:\n    def productExceptSelf(self, nums: List[int]) -> List[int]:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {number[]}\n */\nvar productExceptSelf = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [1, 2, 3, 4]}, "expected_output": [24, 12, 8, 6]},
            {"input": {"nums": [-1, 1, 0, -3, 3]}, "expected_output": [0, 0, 9, 0, 0]},
        ],
        [
            "Decompose `answer[i]` into `(product left of i) * (product right of i)`.",
            "First sweep left-to-right storing prefix products in `ans[i]`.",
            "Second sweep right-to-left multiplying `ans[i]` by a running suffix product.",
        ],
        """class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [1] * n
        pref = 1
        for i in range(n):
            ans[i] = pref
            pref *= nums[i]
        suf = 1
        for i in range(n - 1, -1, -1):
            ans[i] *= suf
            suf *= nums[i]
        return ans""",
        "Multiply prefix products on a forward pass and suffix products on a backward pass without division.",
        "O(n)",
        "O(1) extra",
        estimated_time="15 min",
        acceptance_rate=66.7,
    ),
    make_problem(
        76,
        "Goldman Sachs",
        "minimum-window-substring",
        "Minimum Window Substring",
        "Medium",
        ["Hash Table", "String", "Sliding Window"],
        "Given two strings `s` and `t` of lengths `m` and `n` respectively, return *the **minimum window substring** of `s` such that every character in `t` (**including duplicates**) is included in the window*. If there is no such substring, return *the empty string `\"\"`*.",
        [
            "1 <= m, n <= 10^5",
            "`s` and `t` consist of uppercase and lowercase English letters.",
        ],
        [
            {"input": 's = "ADOBECODEBANC", t = "ABC"', "output": '"BANC"'},
            {"input": 's = "a", t = "a"', "output": '"a"'},
            {"input": 's = "a", t = "aa"', "output": '""'},
        ],
        {
            "python": "class Solution:\n    def minWindow(self, s: str, t: str) -> str:\n        ",
            "javascript": "/**\n * @param {string} s\n * @param {string} t\n * @return {string}\n */\nvar minWindow = function(s, t) {\n    \n};",
        },
        [
            {"input": {"s": "ADOBECODEBANC", "t": "ABC"}, "expected_output": "BANC"},
            {"input": {"s": "a", "t": "a"}, "expected_output": "a"},
            {"input": {"s": "a", "t": "aa"}, "expected_output": ""},
        ],
        [
            "Count required character frequencies from `t`.",
            "Expand the right pointer `r` to include characters; track how many distinct required characters have met their target count.",
            "Once all required characters are satisfied (`have == need`), shrink `l` from the left to tighten the window while updating the shortest span.",
        ],
        """from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(s) < len(t):
            return ""
        need = Counter(t)
        window = {}
        have, required = 0, len(need)
        best_len, best_span = float("inf"), (0, 0)
        l = 0
        for r, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1
            if ch in need and window[ch] == need[ch]:
                have += 1
            while have == required:
                if r - l + 1 < best_len:
                    best_len = r - l + 1
                    best_span = (l, r + 1)
                left_ch = s[l]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    have -= 1
                l += 1
        return "" if best_len == float("inf") else s[best_span[0]:best_span[1]]""",
        "Use a two-pointer sliding window tracking satisfied distinct character counts against `Counter(t)`.",
        "O(|s| + |t|)",
        "O(|s| + |t|)",
        estimated_time="30 min",
        acceptance_rate=43.8,
    ),
    make_problem(
        1395,
        "Goldman Sachs",
        "count-number-of-teams",
        "Count Number of Teams",
        "Medium",
        ["Array", "Dynamic Programming", "Binary Indexed Tree"],
        "There are `n` soldiers standing in a line. Each soldier is assigned a **unique** `rating` value.\n\nYou have to form a team of 3 soldiers amongst them under the following rules:\n- Choose 3 soldiers with index `(i, j, k)` with rating `(rating[i], rating[j], rating[k])`.\n- A team is valid if: `(rating[i] < rating[j] < rating[k])` or `(rating[i] > rating[j] > rating[k])` where `(0 <= i < j < k < n)`.\n\nReturn the number of teams you can form given the conditions.",
        [
            "n == rating.length",
            "3 <= n <= 1000",
            "1 <= rating[i] <= 10^5",
            "All the integers in `rating` are **unique**.",
        ],
        [
            {"input": "rating = [2,5,3,4,1]", "output": "3"},
            {"input": "rating = [2,1,3]", "output": "0"},
            {"input": "rating = [1,2,3,4]", "output": "4"},
        ],
        {
            "python": "class Solution:\n    def numTeams(self, rating: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} rating\n * @return {number}\n */\nvar numTeams = function(rating) {\n    \n};",
        },
        [
            {"input": {"rating": [2, 5, 3, 4, 1]}, "expected_output": 3},
            {"input": {"rating": [2, 1, 3]}, "expected_output": 0},
            {"input": {"rating": [1, 2, 3, 4]}, "expected_output": 4},
        ],
        [
            "Fix the middle soldier `j` (`1 <= j <= n - 2`).",
            "Count `left_less` (elements `i < j` smaller than `rating[j]`) and `left_greater`.",
            "Count `right_greater` and `right_less` similarly.",
            "Add `left_less * right_greater + left_greater * right_less`.",
        ],
        """class Solution:
    def numTeams(self, rating: List[int]) -> int:
        n = len(rating)
        ans = 0
        for j in range(1, n - 1):
            mid = rating[j]
            ll = sum(1 for i in range(j) if rating[i] < mid)
            lg = j - ll
            rg = sum(1 for k in range(j + 1, n) if rating[k] > mid)
            rl = (n - 1 - j) - rg
            ans += ll * rg + lg * rl
        return ans""",
        "Fix each middle index `j` and multiply smaller/greater counts on its left and right sides.",
        "O(n^2)",
        "O(1)",
        estimated_time="18 min",
        acceptance_rate=69.8,
    ),
    make_problem(
        1041,
        "Goldman Sachs",
        "robot-bounded-in-circle",
        "Robot Bounded In Circle",
        "Medium",
        ["Math", "String", "Simulation"],
        "On an infinite plane, a robot initially stands at `(0, 0)` and faces north. Note that:\n- The **north direction** is the positive direction of the y-axis.\n- The **south direction** is the negative direction of the y-axis.\n- The **east direction** is the positive direction of the x-axis.\n- The **west direction** is the negative direction of the x-axis.\n\nThe robot can receive one of three instructions:\n- `\"G\"`: go straight 1 unit.\n- `\"L\"`: turn 90 degrees to the left (i.e., anti-clockwise direction).\n- `\"R\"`: turn 90 degrees to the right (i.e., clockwise direction).\n\nThe robot performs the `instructions` given in order, and repeats them forever.\n\nReturn `true` if and only if there exists a circle in the plane such that the robot never leaves the circle.",
        [
            "1 <= instructions.length <= 100",
            "`instructions[i]` is `'G'`, `'L'` or `'R'`.",
        ],
        [
            {"input": 'instructions = "GGLLGG"', "output": "true"},
            {"input": 'instructions = "GG"', "output": "false"},
            {"input": 'instructions = "GL"', "output": "true"},
        ],
        {
            "python": "class Solution:\n    def isRobotBounded(self, instructions: str) -> bool:\n        ",
            "javascript": "/**\n * @param {string} instructions\n * @return {boolean}\n */\nvar isRobotBounded = function(instructions) {\n    \n};",
        },
        [
            {"input": {"instructions": "GGLLGG"}, "expected_output": True},
            {"input": {"instructions": "GG"}, "expected_output": False},
            {"input": {"instructions": "GL"}, "expected_output": True},
        ],
        [
            "Simulate one full pass of `instructions` starting at `(0, 0)` facing North (`dx=0, dy=1`).",
            "After one cycle, if the robot returned to `(0, 0)`, it repeats the exact loop forever.",
            "Even if it isn't at `(0, 0)`, if its direction is NO LONGER North, rotating 2 or 4 times cancels displacement cleanly.",
            "So return `(x == 0 and y == 0) or dir_idx != 0`.",
        ],
        """class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        x = y = d = 0
        for ch in instructions:
            if ch == "G":
                x += dirs[d][0]
                y += dirs[d][1]
            elif ch == "L":
                d = (d - 1) % 4
            else:
                d = (d + 1) % 4
        return (x == 0 and y == 0) or d != 0""",
        "Simulate one cycle and verify either zero net displacement or a non-North final heading.",
        "O(n)",
        "O(1)",
        estimated_time="15 min",
        acceptance_rate=55.8,
    ),
    make_problem(
        54,
        "Goldman Sachs",
        "spiral-matrix",
        "Spiral Matrix",
        "Medium",
        ["Array", "Matrix", "Simulation"],
        "Given an `m x n` `matrix`, return *all elements of the `matrix` in spiral order*.",
        [
            "m == matrix.length, n == matrix[i].length",
            "1 <= m, n <= 10",
            "-100 <= matrix[i][j] <= 100",
        ],
        [
            {"input": "matrix = [[1,2,3],[4,5,6],[7,8,9]]", "output": "[1,2,3,6,9,8,7,4,5]"},
            {"input": "matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]", "output": "[1,2,3,4,8,12,11,10,9,5,6,7]"},
        ],
        {
            "python": "class Solution:\n    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:\n        ",
            "javascript": "/**\n * @param {number[][]} matrix\n * @return {number[]}\n */\nvar spiralOrder = function(matrix) {\n    \n};",
        },
        [
            {"input": {"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]}, "expected_output": [1, 2, 3, 6, 9, 8, 7, 4, 5]},
            {"input": {"matrix": [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]}, "expected_output": [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]},
        ],
        [
            "Maintain four boundaries: `top`, `bottom`, `left`, `right`.",
            "Traverse top row (left->right), right column (top->bottom), then check bounds before bottom row (right->left) and left column (bottom->top).",
            "Shrink each boundary after its traversal completes.",
        ],
        """class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        res = []
        while top <= bottom and left <= right:
            for c in range(left, right + 1):
                res.append(matrix[top][c])
            top += 1
            for r in range(top, bottom + 1):
                res.append(matrix[r][right])
            right -= 1
            if top <= bottom:
                for c in range(right, left - 1, -1):
                    res.append(matrix[bottom][c])
                bottom -= 1
            if left <= right:
                for r in range(bottom, top - 1, -1):
                    res.append(matrix[r][left])
                left += 1
        return res""",
        "Peel layers clockwise by contracting four wall boundaries with guard checks on thin strips.",
        "O(m * n)",
        "O(1) extra",
        estimated_time="15 min",
        acceptance_rate=51.4,
    ),
    make_problem(
        524,
        "Goldman Sachs",
        "longest-word-in-dictionary-through-deleting",
        "Longest Word in Dictionary through Deleting",
        "Medium",
        ["Array", "Two Pointers", "String", "Sorting"],
        "Given a string `s` and a string array `dictionary`, return *the longest string in the dictionary that can be formed by deleting some of the given string characters*. If there is more than one possible result, return the longest word with the smallest lexicographical order. If there is no possible result, return the empty string.",
        [
            "1 <= s.length <= 1000",
            "1 <= dictionary.length <= 1000",
            "1 <= dictionary[i].length <= 1000",
            "`s` and `dictionary[i]` consist of lowercase English letters.",
        ],
        [
            {"input": 's = "abpcplea", dictionary = ["ale","apple","monkey","plea"]', "output": '"apple"'},
            {"input": 's = "abpcplea", dictionary = ["a","b","c"]', "output": '"a"'},
        ],
        {
            "python": "class Solution:\n    def findLongestWord(self, s: str, dictionary: List[str]) -> str:\n        ",
            "javascript": "/**\n * @param {string} s\n * @param {string[]} dictionary\n * @return {string}\n */\nvar findLongestWord = function(s, dictionary) {\n    \n};",
        },
        [
            {"input": {"s": "abpcplea", "dictionary": ["ale", "apple", "monkey", "plea"]}, "expected_output": "apple"},
            {"input": {"s": "abpcplea", "dictionary": ["a", "b", "c"]}, "expected_output": "a"},
            {"input": {"s": "abc", "dictionary": ["xyz"]}, "expected_output": ""},
        ],
        [
            "A word `w` can be formed from `s` by deletions iff `w` is a subsequence of `s`.",
            "Test subsequence check greedily with two pointers or an iterator `it = iter(s); all(ch in it for ch in w)`.",
            "Keep the candidate minimizing `(-len(w), w)` among valid subsequences.",
        ],
        """class Solution:
    def findLongestWord(self, s: str, dictionary: List[str]) -> str:
        best = ""
        for w in dictionary:
            it = iter(s)
            if all(ch in it for ch in w):
                if len(w) > len(best) or (len(w) == len(best) and w < best):
                    best = w
        return best""",
        "Verify each candidate word is a subsequence of `s` and keep the longest, lexicographically smallest match.",
        "O(d * |s|)",
        "O(1)",
        estimated_time="18 min",
        acceptance_rate=51.4,
    ),
    make_problem(
        688,
        "Goldman Sachs",
        "knight-probability-in-chessboard",
        "Knight Probability in Chessboard",
        "Medium",
        ["Dynamic Programming"],
        "On an `n x n` chessboard, a knight starts at the cell `(row, column)` and attempts to make exactly `k` moves. The rows and columns are **0-indexed**, so the top-left cell is `(0, 0)`, and the bottom-right cell is `(n - 1, n - 1)`.\n\nEach time the knight is to move, it chooses one of eight possible moves uniformly at random (even if the piece would go off the chessboard) and moves there.\n\nThe knight continues moving until it has made exactly `k` moves or has moved off the chessboard. Return *the probability that the knight remains on the board after it has stopped moving*.",
        [
            "1 <= n <= 25",
            "0 <= k <= 100",
            "0 <= row, column <= n - 1",
        ],
        [
            {"input": "n = 3, k = 2, row = 0, column = 0", "output": "0.0625"},
            {"input": "n = 1, k = 0, row = 0, column = 0", "output": "1.0"},
        ],
        {
            "python": "class Solution:\n    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:\n        ",
            "javascript": "/**\n * @param {number} n\n * @param {number} k\n * @param {number} row\n * @param {number} column\n * @return {number}\n */\nvar knightProbability = function(n, k, row, column) {\n    \n};",
        },
        [
            {"input": {"n": 3, "k": 2, "row": 0, "column": 0}, "expected_output": 0.0625},
            {"input": {"n": 1, "k": 0, "row": 0, "column": 0}, "expected_output": 1.0},
        ],
        [
            "Let `dp[r][c]` be the probability the knight is at cell `(r, c)` after the current step.",
            "Initialize `dp[row][column] = 1.0`.",
            "For each of `k` steps, build `nxt[nr][nc] += dp[r][c] / 8.0` for all in-bounds knight jumps.",
            "After `k` iterations, sum all values inside `dp`.",
        ],
        """class Solution:
    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:
        dp = [[0.0] * n for _ in range(n)]
        dp[row][column] = 1.0
        moves = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]
        for _ in range(k):
            nxt = [[0.0] * n for _ in range(n)]
            for r in range(n):
                for c in range(n):
                    p = dp[r][c]
                    if p > 0:
                        for dr, dc in moves:
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < n and 0 <= nc < n:
                                nxt[nr][nc] += p / 8.0
            dp = nxt
        return sum(sum(r) for r in dp)""",
        "Propagate on-board state probabilities across `k` discrete steps and sum surviving board cells.",
        "O(k * n^2)",
        "O(n^2)",
        estimated_time="25 min",
        acceptance_rate=56.2,
    ),
    make_problem(
        166,
        "Goldman Sachs",
        "fraction-to-recurring-decimal",
        "Fraction to Recurring Decimal",
        "Medium",
        ["Hash Table", "Math", "String"],
        "Given two integers representing the `numerator` and `denominator` of a fraction, return *the fraction in string format*.\n\nIf the fractional part is repeating, enclose the repeating part in parentheses.",
        [
            "-2^31 <= numerator, denominator <= 2^31 - 1",
            "denominator != 0",
        ],
        [
            {"input": "numerator = 1, denominator = 2", "output": '"0.5"'},
            {"input": "numerator = 2, denominator = 1", "output": '"2"'},
            {"input": "numerator = 4, denominator = 333", "output": '"0.(012)"'},
        ],
        {
            "python": "class Solution:\n    def fractionToDecimal(self, numerator: int, denominator: int) -> str:\n        ",
            "javascript": "/**\n * @param {number} numerator\n * @param {number} denominator\n * @return {string}\n */\nvar fractionToDecimal = function(numerator, denominator) {\n    \n};",
        },
        [
            {"input": {"numerator": 1, "denominator": 2}, "expected_output": "0.5"},
            {"input": {"numerator": 2, "denominator": 1}, "expected_output": "2"},
            {"input": {"numerator": 4, "denominator": 333}, "expected_output": "0.(012)"},
            {"input": {"numerator": -50, "denominator": 8}, "expected_output": "-6.25"},
        ],
        [
            "Handle `numerator == 0` -> `'0'`, and determine the sign `(numerator < 0) ^ (denominator < 0)`.",
            "Take `abs` values, append `str(num // den)`, and check `rem = num % den`.",
            "If `rem == 0`, return immediately.",
            "Otherwise append `'.'` and track `seen[rem] = len(res)` during long division; when `rem` repeats, insert `'('` and append `')'`.",
        ],
        """class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"
        res = []
        if (numerator < 0) ^ (denominator < 0):
            res.append("-")
        num, den = abs(numerator), abs(denominator)
        res.append(str(num // den))
        rem = num % den
        if rem == 0:
            return "".join(res)
        res.append(".")
        seen = {}
        while rem:
            if rem in seen:
                res.insert(seen[rem], "(")
                res.append(")")
                break
            seen[rem] = len(res)
            rem *= 10
            res.append(str(rem // den))
            rem %= den
        return "".join(res)""",
        "Simulate grade-school long division and store remainder indices in a hash map to detect repeating cycles.",
        "O(den)",
        "O(den)",
        estimated_time="25 min",
        acceptance_rate=25.6,
    ),

    # --- HARD (4) ---
    make_problem(
        862,
        "Goldman Sachs",
        "shortest-subarray-with-sum-at-least-k",
        "Shortest Subarray with Sum at Least K",
        "Hard",
        ["Array", "Binary Search", "Queue", "Sliding Window", "Heap (Priority Queue)", "Prefix Sum", "Monotonic Queue"],
        "Given an integer array `nums` and an integer `k`, return *the length of the shortest non-empty **subarray** of `nums` with a sum of at least `k`*. If there is no such **subarray**, return `-1`.\n\nA **subarray** is a **contiguous** part of an array.",
        [
            "1 <= nums.length <= 10^5",
            "-10^5 <= nums[i] <= 10^5",
            "1 <= k <= 10^9",
        ],
        [
            {"input": "nums = [1], k = 1", "output": "1"},
            {"input": "nums = [1,2], k = 4", "output": "-1"},
            {"input": "nums = [2,-1,2], k = 3", "output": "3"},
        ],
        {
            "python": "class Solution:\n    def shortestSubarray(self, nums: List[int], k: int) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @param {number} k\n * @return {number}\n */\nvar shortestSubarray = function(nums, k) {\n    \n};",
        },
        [
            {"input": {"nums": [1], "k": 1}, "expected_output": 1},
            {"input": {"nums": [1, 2], "k": 4}, "expected_output": -1},
            {"input": {"nums": [2, -1, 2], "k": 3}, "expected_output": 3},
            {"input": {"nums": [84, -37, 32, 40, 95], "k": 167}, "expected_output": 3},
        ],
        [
            "Negative numbers break standard two pointers, so start with prefix sums `P[0..n]`.",
            "We want smallest `j - i` where `P[j] - P[i] >= k`.",
            "Maintain a monotonic increasing deque of indices `i` with increasing `P[i]`:",
            "Pop front while `P[j] - P[dq[0]] >= k` (recording `j - dq[0]`), and pop back while `P[dq[-1]] >= P[j]`.",
        ],
        """from collections import deque
class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        dq = deque()
        best = n + 1
        for j in range(n + 1):
            while dq and pref[j] - pref[dq[0]] >= k:
                best = min(best, j - dq.popleft())
            while dq and pref[dq[-1]] >= pref[j]:
                dq.pop()
            dq.append(j)
        return best if best <= n else -1""",
        "Combine prefix sums with a monotonic increasing deque to handle negative numbers in `O(n)` time.",
        "O(n)",
        "O(n)",
        estimated_time="35 min",
        acceptance_rate=26.9,
    ),
    make_problem(
        780,
        "Goldman Sachs",
        "reaching-points",
        "Reaching Points",
        "Hard",
        ["Math"],
        "Given four integers `sx`, `sy`, `tx`, and `ty`, return `true` *if it is possible to convert the point `(sx, sy)` to the point `(tx, ty)` through some operations, or `false` otherwise*.\n\nThe allowed operation on some point `(x, y)` is to convert it to either `(x, x + y)` or `(x + y, y)`.",
        ["1 <= sx, sy, tx, ty <= 10^9"],
        [
            {"input": "sx = 1, sy = 1, tx = 3, ty = 5", "output": "true"},
            {"input": "sx = 1, sy = 1, tx = 2, ty = 2", "output": "false"},
            {"input": "sx = 1, sy = 1, tx = 1, ty = 1", "output": "true"},
        ],
        {
            "python": "class Solution:\n    def reachingPoints(self, sx: int, sy: int, tx: int, ty: int) -> bool:\n        ",
            "javascript": "/**\n * @param {number} sx\n * @param {number} sy\n * @param {number} tx\n * @param {number} ty\n * @return {boolean}\n */\nvar reachingPoints = function(sx, sy, tx, ty) {\n    \n};",
        },
        [
            {"input": {"sx": 1, "sy": 1, "tx": 3, "ty": 5}, "expected_output": True},
            {"input": {"sx": 1, "sy": 1, "tx": 2, "ty": 2}, "expected_output": False},
            {"input": {"sx": 1, "sy": 1, "tx": 1, "ty": 1}, "expected_output": True},
        ],
        [
            "Moving forward branches into 2 choices, but moving BACKWARD from `(tx, ty)` is unique because coordinates stay positive!",
            "If `tx > ty`, the previous point must have been `(tx - ty, ty)`; fast-forward repeated subtractions via `tx %= ty`.",
            "Stop as soon as `tx <= sx` or `ty <= sy`.",
            "Check exact match or single-axis alignment (`tx == sx and ty >= sy and (ty - sy) % tx == 0`, etc.).",
        ],
        """class Solution:
    def reachingPoints(self, sx: int, sy: int, tx: int, ty: int) -> bool:
        while tx > sx and ty > sy:
            if tx > ty:
                tx %= ty
            else:
                ty %= tx
        if tx == sx and ty >= sy:
            return (ty - sy) % sx == 0
        if ty == sy and tx >= sx:
            return (tx - sx) % sy == 0
        return False""",
        "Invert operations from target `(tx, ty)` using Euclidean modulo reduction until hitting a start coordinate boundary.",
        "O(log(max(tx, ty)))",
        "O(1)",
        estimated_time="30 min",
        acceptance_rate=33.2,
    ),
    make_problem(
        1163,
        "Goldman Sachs",
        "last-substring-in-lexicographical-order",
        "Last Substring in Lexicographical Order",
        "Hard",
        ["Two Pointers", "String"],
        "Given a string `s`, return *the last substring of `s` in lexicographical order*.",
        [
            "1 <= s.length <= 4 * 10^5",
            "`s` contains only lowercase English letters.",
        ],
        [
            {"input": 's = "abab"', "output": '"bab"'},
            {"input": 's = "leetcode"', "output": '"tcode"'},
        ],
        {
            "python": "class Solution:\n    def lastSubstring(self, s: str) -> str:\n        ",
            "javascript": "/**\n * @param {string} s\n * @return {string}\n */\nvar lastSubstring = function(s) {\n    \n};",
        },
        [
            {"input": {"s": "abab"}, "expected_output": "bab"},
            {"input": {"s": "leetcode"}, "expected_output": "tcode"},
            {"input": {"s": "cacacb"}, "expected_output": "cb"},
        ],
        [
            "The lexicographically largest substring is always a suffix `s[i:]`.",
            "Compare candidate start `i = 0`, challenger `j = 1`, and match offset `k = 0`.",
            "While `s[i + k] == s[j + k]`, increment `k`.",
            "At the first mismatch, advance whichever start lost by `k + 1` (ensuring `j` stays strictly ahead of `i`).",
        ],
        """class Solution:
    def lastSubstring(self, s: str) -> str:
        i, j, k = 0, 1, 0
        n = len(s)
        while j + k < n:
            if s[i + k] == s[j + k]:
                k += 1
            elif s[i + k] < s[j + k]:
                i = max(i + k + 1, j)
                j = i + 1
                k = 0
            else:
                j += k + 1
                k = 0
        return s[i:]""",
        "Find the lexicographically largest suffix using two-pointer Duval-style comparison skipping matched prefixes.",
        "O(n)",
        "O(1)",
        estimated_time="35 min",
        acceptance_rate=34.5,
    ),
    make_problem(
        887,
        "Goldman Sachs",
        "super-egg-drop",
        "Super Egg Drop",
        "Hard",
        ["Math", "Binary Search", "Dynamic Programming"],
        "You are given `k` identical eggs and you have access to a building with `n` floors labeled from `1` to `n`.\n\nYou know that there exists a floor `f` where `0 <= f <= n` such that any egg dropped at a floor **higher** than `f` will **break**, and any egg dropped at or **below** floor `f` will **not break**.\n\nEach move, you may take an unbroken egg and drop it from any floor `x` (`1 <= x <= n`). Your goal is to know **with certainty** what the value of `f` is.\n\nReturn *the minimum number of moves that you need to determine with certainty what the value of `f` is*.",
        [
            "1 <= k <= 100",
            "1 <= n <= 10^4",
        ],
        [
            {"input": "k = 1, n = 2", "output": "2"},
            {"input": "k = 2, n = 6", "output": "3"},
            {"input": "k = 3, n = 14", "output": "4"},
        ],
        {
            "python": "class Solution:\n    def superEggDrop(self, k: int, n: int) -> int:\n        ",
            "javascript": "/**\n * @param {number} k\n * @param {number} n\n * @return {number}\n */\nvar superEggDrop = function(k, n) {\n    \n};",
        },
        [
            {"input": {"k": 1, "n": 2}, "expected_output": 2},
            {"input": {"k": 2, "n": 6}, "expected_output": 3},
            {"input": {"k": 3, "n": 14}, "expected_output": 4},
        ],
        [
            "Flip the DP question: with `m` moves and `e` eggs, how many floors `dp[e]` can we resolve?",
            "If an egg breaks on a move, we resolve `dp[e - 1]` floors below; if it survives, `dp[e]` floors above.",
            "So per move `m`, update backward from `e = k` down to `1`: `dp[e] += dp[e - 1] + 1`.",
            "Stop as soon as `dp[k] >= n` and return `m`.",
        ],
        """class Solution:
    def superEggDrop(self, k: int, n: int) -> int:
        dp = [0] * (k + 1)
        moves = 0
        while dp[k] < n:
            moves += 1
            for e in range(k, 0, -1):
                dp[e] = dp[e] + dp[e - 1] + 1
        return moves""",
        "Invert the state to track maximum certifiably testable floors given `(moves, eggs)` until reaching `n`.",
        "O(k * log n)",
        "O(k)",
        estimated_time="35 min",
        acceptance_rate=28.3,
    ),
]
