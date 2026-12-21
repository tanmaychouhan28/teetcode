from .problem_builder import make_problem

GOOGLE_PROBLEMS = [
    # --- EASY (5) ---
    make_problem(
        118,
        "Google",
        "pascals-triangle-google",
        "Pascal's Triangle",
        "Easy",
        ["Array", "Dynamic Programming"],
        "Given an integer `numRows`, return the first `numRows` of **Pascal's triangle**.\n\nIn **Pascal's triangle**, each number is the sum of the two numbers directly above it.",
        ["1 <= numRows <= 30"],
        [
            {"input": "numRows = 5", "output": "[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]"},
            {"input": "numRows = 1", "output": "[[1]]"},
        ],
        {
            "python": "class Solution:\n    def generate(self, numRows: int) -> List[List[int]]:\n        ",
            "javascript": "/**\n * @param {number} numRows\n * @return {number[][]}\n */\nvar generate = function(numRows) {\n    \n};",
        },
        [
            {"input": {"numRows": 5}, "expected_output": [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]},
            {"input": {"numRows": 1}, "expected_output": [[1]]},
            {"input": {"numRows": 3}, "expected_output": [[1], [1, 1], [1, 2, 1]]},
        ],
        [
            "Start with row 0 as `[1]`.",
            "Each new row begins and ends with `1`.",
            "Every interior element `row[j]` equals `prev[j - 1] + prev[j]`.",
            "Iterate `i` from `1` to `numRows - 1`, constructing each row from the previous row.",
        ],
        """class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = [[1]]
        for _ in range(1, numRows):
            prev = res[-1]
            row = [1] + [prev[j - 1] + prev[j] for j in range(1, len(prev))] + [1]
            res.append(row)
        return res""",
        "Build row by row using adjacent sums from the previous row.",
        "O(numRows^2)",
        "O(numRows^2)",
        estimated_time="12 min",
        acceptance_rate=74.8,
    ),
    make_problem(
        226,
        "Google",
        "invert-binary-tree",
        "Invert Binary Tree",
        "Easy",
        ["Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
        "Given the `root` of a binary tree, invert the tree, and return *its root*.",
        [
            "The number of nodes in the tree is in the range `[0, 100]`.",
            "-100 <= Node.val <= 100",
        ],
        [
            {"input": "root = [4,2,7,1,3,6,9]", "output": "[4,7,2,9,6,3,1]"},
            {"input": "root = [2,1,3]", "output": "[2,3,1]"},
        ],
        {
            "python": "class Solution:\n    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:\n        ",
            "javascript": "/**\n * @param {TreeNode} root\n * @return {TreeNode}\n */\nvar invertTree = function(root) {\n    \n};",
        },
        [
            {"input": {"root": [4, 2, 7, 1, 3, 6, 9]}, "expected_output": [4, 7, 2, 9, 6, 3, 1]},
            {"input": {"root": [2, 1, 3]}, "expected_output": [2, 3, 1]},
            {"input": {"root": []}, "expected_output": []},
        ],
        [
            "What does inverting a node mean locally?",
            "Swap `node.left` and `node.right`, then recursively invert both subtrees.",
            "Handle `root is None` as the base case returning `None`.",
            "A BFS queue works identically by swapping children before pushing them.",
        ],
        """class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root""",
        "Recursively swap the left and right children of every node in the binary tree.",
        "O(n)",
        "O(h)",
        estimated_time="10 min",
        acceptance_rate=77.5,
    ),
    make_problem(
        14,
        "Google",
        "longest-common-prefix",
        "Longest Common Prefix",
        "Easy",
        ["String", "Trie"],
        "Write a function to find the longest common prefix string amongst an array of strings.\n\nIf there is no common prefix, return an empty string `\"\"`.",
        [
            "1 <= strs.length <= 200",
            "0 <= strs[i].length <= 200",
            "`strs[i]` consists of only lowercase English letters if it is non-empty.",
        ],
        [
            {"input": 'strs = ["flower","flow","flight"]', "output": '"fl"'},
            {"input": 'strs = ["dog","racecar","car"]', "output": '""'},
        ],
        {
            "python": "class Solution:\n    def longestCommonPrefix(self, strs: List[str]) -> str:\n        ",
            "javascript": "/**\n * @param {string[]} strs\n * @return {string}\n */\nvar longestCommonPrefix = function(strs) {\n    \n};",
        },
        [
            {"input": {"strs": ["flower", "flow", "flight"]}, "expected_output": "fl"},
            {"input": {"strs": ["dog", "racecar", "car"]}, "expected_output": ""},
            {"input": {"strs": ["interspecies", "interstellar", "interstate"]}, "expected_output": "inters"},
        ],
        [
            "Any common prefix cannot be longer than the shortest string.",
            "Compare character index `i` vertically across all strings.",
            "Stop as soon as any string ends or mismatches `strs[0][i]`.",
            "Return `strs[0][:i]` at the first mismatch.",
        ],
        """class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        for i, ch in enumerate(strs[0]):
            for s in strs[1:]:
                if i >= len(s) or s[i] != ch:
                    return strs[0][:i]
        return strs[0]""",
        "Scan column by column across all strings until the first character mismatch or string end.",
        "O(S)",
        "O(1)",
        estimated_time="10 min",
        acceptance_rate=43.8,
    ),
    make_problem(
        1071,
        "Google",
        "greatest-common-divisor-of-strings",
        "Greatest Common Divisor of Strings",
        "Easy",
        ["Math", "String"],
        "For two strings `s` and `t`, we say \"`t` divides `s`\" if and only if `s = t + t + t + ... + t + t` (i.e., `t` is concatenated with itself one or more times).\n\nGiven two strings `str1` and `str2`, return *the largest string `x` such that `x` divides both `str1` and `str2`*.",
        [
            "1 <= str1.length, str2.length <= 1000",
            "`str1` and `str2` consist of English uppercase letters.",
        ],
        [
            {"input": 'str1 = "ABCABC", str2 = "ABC"', "output": '"ABC"'},
            {"input": 'str1 = "ABABAB", str2 = "ABAB"', "output": '"AB"'},
            {"input": 'str1 = "LEET", str2 = "CODE"', "output": '""'},
        ],
        {
            "python": "class Solution:\n    def gcdOfStrings(self, str1: str, str2: str) -> str:\n        ",
            "javascript": "/**\n * @param {string} str1\n * @param {string} str2\n * @return {string}\n */\nvar gcdOfStrings = function(str1, str2) {\n    \n};",
        },
        [
            {"input": {"str1": "ABCABC", "str2": "ABC"}, "expected_output": "ABC"},
            {"input": {"str1": "ABABAB", "str2": "ABAB"}, "expected_output": "AB"},
            {"input": {"str1": "LEET", "str2": "CODE"}, "expected_output": ""},
        ],
        [
            "If `str1` and `str2` share a common divisor string `x`, both are repetitions of `x`.",
            "That happens if and only if `str1 + str2 == str2 + str1`.",
            "When equal, the length of the greatest common divisor string is `gcd(len(str1), len(str2))`.",
            "Return `str1[:math.gcd(len(str1), len(str2))]` if `str1 + str2 == str2 + str1` else `\"\"`.",
        ],
        """import math
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        return str1[:math.gcd(len(str1), len(str2))]""",
        "Verify periodicity via `str1 + str2 == str2 + str1` and take the prefix of length `gcd(len(str1), len(str2))`.",
        "O(m + n)",
        "O(m + n)",
        estimated_time="12 min",
        acceptance_rate=52.1,
    ),
    make_problem(
        70,
        "Google",
        "climbing-stairs",
        "Climbing Stairs",
        "Easy",
        ["Math", "Dynamic Programming", "Memoization"],
        "You are climbing a staircase. It takes `n` steps to reach the top.\n\nEach time you can either climb `1` or `2` steps. In how many distinct ways can you climb to the top?",
        ["1 <= n <= 45"],
        [
            {"input": "n = 2", "output": "2"},
            {"input": "n = 3", "output": "3"},
        ],
        {
            "python": "class Solution:\n    def climbStairs(self, n: int) -> int:\n        ",
            "javascript": "/**\n * @param {number} n\n * @return {number}\n */\nvar climbStairs = function(n) {\n    \n};",
        },
        [
            {"input": {"n": 2}, "expected_output": 2},
            {"input": {"n": 3}, "expected_output": 3},
            {"input": {"n": 5}, "expected_output": 8},
        ],
        [
            "To reach step `i`, your last move came from step `i - 1` or step `i - 2`.",
            "So `dp[i] = dp[i - 1] + dp[i - 2]`, which is the Fibonacci recurrence.",
            "Base cases: 1 way for `n = 1`, 2 ways for `n = 2`.",
            "Track only the last two counts in `O(1)` space.",
        ],
        """class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        a, b = 1, 2
        for _ in range(3, n + 1):
            a, b = b, a + b
        return b""",
        "Compute the Fibonacci recurrence iteratively in constant space.",
        "O(n)",
        "O(1)",
        estimated_time="10 min",
        acceptance_rate=53.1,
    ),

    # --- MEDIUM (12) ---
    make_problem(
        131,
        "Google",
        "palindrome-partitioning",
        "Palindrome Partitioning",
        "Medium",
        ["String", "Dynamic Programming", "Backtracking"],
        "Given a string `s`, partition `s` such that every substring of the partition is a **palindrome**. Return *all possible palindrome partitioning of `s`*.",
        ["1 <= s.length <= 16", "`s` contains only lowercase English letters."],
        [
            {"input": 's = "aab"', "output": '[["a","a","b"],["aa","b"]]'},
            {"input": 's = "a"', "output": '[["a"]]'},
        ],
        {
            "python": "class Solution:\n    def partition(self, s: str) -> List[List[str]]:\n        ",
            "javascript": "/**\n * @param {string} s\n * @return {string[][]}\n */\nvar partition = function(s) {\n    \n};",
        },
        [
            {"input": {"s": "aab"}, "expected_output": [["a", "a", "b"], ["aa", "b"]]},
            {"input": {"s": "a"}, "expected_output": [["a"]]},
            {"input": {"s": "efe"}, "expected_output": [["e", "f", "e"], ["efe"]]},
        ],
        [
            "Use backtracking starting at index `start = 0`.",
            "Try every ending index `end` from `start` to `len(s) - 1`.",
            "If `s[start:end + 1]` is a palindrome, append it to the current path and recurse on `end + 1`.",
            "Optionally precompute palindrome substrings with DP for O(1) lookup.",
        ],
        """class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []
        def dfs(start):
            if start == len(s):
                res.append(path[:])
                return
            for end in range(start, len(s)):
                sub = s[start:end + 1]
                if sub == sub[::-1]:
                    path.append(sub)
                    dfs(end + 1)
                    path.pop()
        dfs(0)
        return res""",
        "Explore all cuts via DFS backtracking, pruning whenever a candidate prefix is not a palindrome.",
        "O(n * 2^n)",
        "O(n)",
        estimated_time="25 min",
        acceptance_rate=69.8,
    ),
    make_problem(
        48,
        "Google",
        "rotate-image",
        "Rotate Image",
        "Medium",
        ["Array", "Math", "Matrix"],
        "You are given an `n x n` 2D `matrix` representing an image, rotate the image by **90** degrees (clockwise).\n\nYou have to rotate the image **in-place**, which means you have to modify the input 2D matrix directly. **DO NOT** allocate another 2D matrix and do the rotation.",
        [
            "n == matrix.length == matrix[i].length",
            "1 <= n <= 20",
            "-1000 <= matrix[i][j] <= 1000",
        ],
        [
            {"input": "matrix = [[1,2,3],[4,5,6],[7,8,9]]", "output": "[[7,4,1],[8,5,2],[9,6,3]]"},
            {"input": "matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]", "output": "[[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]"},
        ],
        {
            "python": "class Solution:\n    def rotate(self, matrix: List[List[int]]) -> None:\n        \"\"\"\n        Do not return anything, modify matrix in-place instead.\n        \"\"\"\n        ",
            "javascript": "/**\n * @param {number[][]} matrix\n * @return {void} Do not return anything, modify matrix in-place instead.\n */\nvar rotate = function(matrix) {\n    \n};",
        },
        [
            {"input": {"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]}, "expected_output": [[7, 4, 1], [8, 5, 2], [9, 6, 3]]},
            {"input": {"matrix": [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]}, "expected_output": [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]},
            {"input": {"matrix": [[1]]}, "expected_output": [[1]]},
        ],
        [
            "A 90-degree clockwise rotation maps `(r, c)` to `(c, n - 1 - r)`.",
            "You can decompose this into two simple in-place operations.",
            "First, transpose the matrix by swapping `matrix[i][j]` with `matrix[j][i]` for `j > i`.",
            "Second, reverse each row of the transposed matrix.",
        ],
        """class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()""",
        "Transpose the matrix across its main diagonal and then reverse every row in-place.",
        "O(n^2)",
        "O(1)",
        estimated_time="15 min",
        acceptance_rate=75.9,
    ),
    make_problem(
        56,
        "Google",
        "merge-intervals",
        "Merge Intervals",
        "Medium",
        ["Array", "Sorting"],
        "Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals, and return *an array of the non-overlapping intervals that cover all the intervals in the input*.",
        [
            "1 <= intervals.length <= 10^4",
            "intervals[i].length == 2",
            "0 <= start_i <= end_i <= 10^4",
        ],
        [
            {"input": "intervals = [[1,3],[2,6],[8,10],[15,18]]", "output": "[[1,6],[8,10],[15,18]]"},
            {"input": "intervals = [[1,4],[4,5]]", "output": "[[1,5]]"},
        ],
        {
            "python": "class Solution:\n    def merge(self, intervals: List[List[int]]) -> List[List[int]]:\n        ",
            "javascript": "/**\n * @param {number[][]} intervals\n * @return {number[][]}\n */\nvar merge = function(intervals) {\n    \n};",
        },
        [
            {"input": {"intervals": [[1, 3], [2, 6], [8, 10], [15, 18]]}, "expected_output": [[1, 6], [8, 10], [15, 18]]},
            {"input": {"intervals": [[1, 4], [4, 5]]}, "expected_output": [[1, 5]]},
            {"input": {"intervals": [[1, 4], [0, 4]]}, "expected_output": [[0, 4]]},
        ],
        [
            "Sort intervals by start time.",
            "Maintain a list of merged intervals.",
            "If the current interval starts after `merged[-1][1]`, append it.",
            "Otherwise, extend `merged[-1][1] = max(merged[-1][1], cur[1])`.",
        ],
        """class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0][:]]
        for s, e in intervals[1:]:
            if s <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], e)
            else:
                merged.append([s, e])
        return merged""",
        "Sort by start boundary and greedily merge any overlapping adjacent intervals.",
        "O(n log n)",
        "O(n)",
        estimated_time="15 min",
        acceptance_rate=47.9,
    ),
    make_problem(
        79,
        "Google",
        "word-search",
        "Word Search",
        "Medium",
        ["Array", "String", "Backtracking", "Matrix"],
        "Given an `m x n` grid of characters `board` and a string `word`, return `true` *if `word` exists in the grid*.\n\nThe word can be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may not be used more than once.",
        [
            "m == board.length, n = board[i].length",
            "1 <= m, n <= 6",
            "1 <= word.length <= 15",
            "`board` and `word` consists of only lowercase and uppercase English letters.",
        ],
        [
            {"input": 'board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"', "output": "true"},
            {"input": 'board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"', "output": "false"},
        ],
        {
            "python": "class Solution:\n    def exist(self, board: List[List[str]], word: str) -> bool:\n        ",
            "javascript": "/**\n * @param {character[][]} board\n * @param {string} word\n * @return {boolean}\n */\nvar exist = function(board, word) {\n    \n};",
        },
        [
            {"input": {"board": [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "word": "ABCCED"}, "expected_output": True},
            {"input": {"board": [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "word": "SEE"}, "expected_output": True},
            {"input": {"board": [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "word": "ABCB"}, "expected_output": False},
        ],
        [
            "Try starting a DFS from every cell matching `word[0]`.",
            "Mark visited cells temporarily (e.g., `'#'`) to prevent reuse on the current path.",
            "Explore 4 orthogonal neighbors for `word[idx + 1]`.",
            "Restore the cell character on backtrack.",
        ],
        """class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        def dfs(r, c, idx):
            if idx == len(word):
                return True
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[idx]:
                return False
            ch = board[r][c]
            board[r][c] = "#"
            found = (
                dfs(r + 1, c, idx + 1)
                or dfs(r - 1, c, idx + 1)
                or dfs(r, c + 1, idx + 1)
                or dfs(r, c - 1, idx + 1)
            )
            board[r][c] = ch
            return found
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False""",
        "Run 4-directional backtracking DFS from each matching starting cell, marking cells in-place during traversal.",
        "O(m * n * 3^L)",
        "O(L)",
        estimated_time="25 min",
        acceptance_rate=43.5,
    ),
    make_problem(
        31,
        "Google",
        "next-permutation-google",
        "Next Permutation",
        "Medium",
        ["Array", "Two Pointers"],
        "A **permutation** of an array of integers is an arrangement of its members into a sequence or linear order.\n\nThe **next permutation** of an array of integers is the next lexicographically greater permutation of its integer. If such arrangement is not possible, the array must be rearranged as the lowest possible order (i.e., sorted in ascending order).\n\nThe replacement must be **in place** and use only constant extra memory.",
        [
            "1 <= nums.length <= 100",
            "0 <= nums[i] <= 100",
        ],
        [
            {"input": "nums = [1,2,3]", "output": "[1,3,2]"},
            {"input": "nums = [3,2,1]", "output": "[1,2,3]"},
            {"input": "nums = [1,1,5]", "output": "[1,5,1]"},
        ],
        {
            "python": "class Solution:\n    def nextPermutation(self, nums: List[int]) -> None:\n        \"\"\"\n        Do not return anything, modify nums in-place instead.\n        \"\"\"\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {void} Do not return anything, modify nums in-place instead.\n */\nvar nextPermutation = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [1, 2, 3]}, "expected_output": [1, 3, 2]},
            {"input": {"nums": [3, 2, 1]}, "expected_output": [1, 2, 3]},
            {"input": {"nums": [1, 1, 5]}, "expected_output": [1, 5, 1]},
        ],
        [
            "Find the rightmost index `i` where `nums[i] < nums[i + 1]`.",
            "If found, find the rightmost index `j > i` with `nums[j] > nums[i]` and swap `nums[i]` and `nums[j]`.",
            "Reverse the suffix `nums[i + 1:]` so it becomes ascending.",
            "If no such `i` exists, reverse the entire array.",
        ],
        """class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        l, r = i + 1, len(nums) - 1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1""",
        "Locate the rightmost ascending pair, swap with the smallest larger suffix element, and reverse the suffix.",
        "O(n)",
        "O(1)",
        estimated_time="25 min",
        acceptance_rate=40.8,
    ),
    make_problem(
        129,
        "Google",
        "sum-root-to-leaf-numbers",
        "Sum Root to Leaf Numbers",
        "Medium",
        ["Tree", "Depth-First Search", "Binary Tree"],
        "You are given the `root` of a binary tree containing digits from `0` to `9` only.\n\nEach root-to-leaf path in the tree represents a number.\n- For example, the root-to-leaf path `1 -> 2 -> 3` represents the number `123`.\n\nReturn *the total sum of all root-to-leaf numbers*. Test cases are generated so that the answer will fit in a **32-bit** integer.",
        [
            "The number of nodes in the tree is in the range `[1, 1000]`.",
            "0 <= Node.val <= 9",
            "The depth of the tree will not exceed `10`.",
        ],
        [
            {"input": "root = [1,2,3]", "output": "25"},
            {"input": "root = [4,9,0,5,1]", "output": "1026"},
        ],
        {
            "python": "class Solution:\n    def sumNumbers(self, root: Optional[TreeNode]) -> int:\n        ",
            "javascript": "/**\n * @param {TreeNode} root\n * @return {number}\n */\nvar sumNumbers = function(root) {\n    \n};",
        },
        [
            {"input": {"root": [1, 2, 3]}, "expected_output": 25},
            {"input": {"root": [4, 9, 0, 5, 1]}, "expected_output": 1026},
            {"input": {"root": [9]}, "expected_output": 9},
        ],
        [
            "Pass the accumulated integer prefix `cur` down each DFS call.",
            "At each node, update `cur = cur * 10 + node.val`.",
            "If the node is a leaf (`not node.left and not node.right`), return `cur`.",
            "Otherwise return `dfs(node.left, cur) + dfs(node.right, cur)`.",
        ],
        """class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        def dfs(node, cur):
            if not node:
                return 0
            cur = cur * 10 + node.val
            if not node.left and not node.right:
                return cur
            return dfs(node.left, cur) + dfs(node.right, cur)
        return dfs(root, 0)""",
        "Carry the base-10 path value downward in DFS and sum values returned at leaf nodes.",
        "O(n)",
        "O(h)",
        estimated_time="15 min",
        acceptance_rate=66.5,
    ),
    make_problem(
        133,
        "Google",
        "clone-graph",
        "Clone Graph",
        "Medium",
        ["Hash Table", "Depth-First Search", "Breadth-First Search", "Graph"],
        "Given a reference of a node in a **connected** undirected graph, return a **deep copy** (clone) of the graph.\n\nEach node in the graph contains a value (`int`) and a list (`List[Node]`) of its neighbors.",
        [
            "The number of nodes in the graph is in the range `[0, 100]`.",
            "1 <= Node.val <= 100",
            "`Node.val` is unique for each node.",
            "There are no repeated edges and no self-loops in the graph.",
        ],
        [
            {"input": "adjList = [[2,4],[1,3],[2,4],[1,3]]", "output": "[[2,4],[1,3],[2,4],[1,3]]"},
            {"input": "adjList = [[]]", "output": "[[]]"},
        ],
        {
            "python": "class Solution:\n    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:\n        ",
            "javascript": "/**\n * @param {_Node} node\n * @return {_Node}\n */\nvar cloneGraph = function(node) {\n    \n};",
        },
        [
            {"input": {"adjList": [[2, 4], [1, 3], [2, 4], [1, 3]]}, "expected_output": [[2, 4], [1, 3], [2, 4], [1, 3]]},
            {"input": {"adjList": [[]]}, "expected_output": [[]]},
            {"input": {"adjList": []}, "expected_output": []},
        ],
        [
            "Graphs can have cycles, so keep a map `clones[orig_node] -> cloned_node`.",
            "Handle `node is None` immediately.",
            "During DFS, if `cur` is already in `clones`, return `clones[cur]`.",
            "Otherwise create `clones[cur] = Node(cur.val)` before cloning neighbors.",
        ],
        """class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        clones = {}
        def dfs(cur):
            if cur in clones:
                return clones[cur]
            copy = Node(cur.val)
            clones[cur] = copy
            for nei in cur.neighbors:
                copy.neighbors.append(dfs(nei))
            return copy
        return dfs(node)""",
        "Use a hash map from original nodes to cloned nodes during DFS to break cycles and wire neighbor lists.",
        "O(V + E)",
        "O(V)",
        estimated_time="20 min",
        acceptance_rate=58.6,
    ),
    make_problem(
        148,
        "Google",
        "sort-list",
        "Sort List",
        "Medium",
        ["Linked List", "Two Pointers", "Divide and Conquer", "Sorting", "Merge Sort"],
        "Given the `head` of a linked list, return *the list after sorting it in ascending order*.",
        [
            "The number of nodes in the list is in the range `[0, 5 * 10^4]`.",
            "-10^5 <= Node.val <= 10^5",
        ],
        [
            {"input": "head = [4,2,1,3]", "output": "[1,2,3,4]"},
            {"input": "head = [-1,5,3,4,0]", "output": "[-1,0,3,4,5]"},
        ],
        {
            "python": "class Solution:\n    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:\n        ",
            "javascript": "/**\n * @param {ListNode} head\n * @return {ListNode}\n */\nvar sortList = function(head) {\n    \n};",
        },
        [
            {"input": {"head": [4, 2, 1, 3]}, "expected_output": [1, 2, 3, 4]},
            {"input": {"head": [-1, 5, 3, 4, 0]}, "expected_output": [-1, 0, 3, 4, 5]},
            {"input": {"head": []}, "expected_output": []},
        ],
        [
            "Merge sort fits linked lists naturally without random access.",
            "Use slow and fast pointers to find the midpoint and split the list into two halves.",
            "Recursively sort both halves.",
            "Merge the two sorted halves using a dummy head node.",
        ],
        """class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        mid = slow.next
        slow.next = None
        left = self.sortList(head)
        right = self.sortList(mid)
        dummy = ListNode(0)
        tail = dummy
        while left and right:
            if left.val <= right.val:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next
        tail.next = left or right
        return dummy.next""",
        "Apply top-down merge sort by splitting at the slow/fast midpoint and merging sorted halves.",
        "O(n log n)",
        "O(log n)",
        estimated_time="25 min",
        acceptance_rate=59.2,
    ),
    make_problem(
        128,
        "Google",
        "longest-consecutive-sequence",
        "Longest Consecutive Sequence",
        "Medium",
        ["Array", "Hash Table", "Union Find"],
        "Given an unsorted array of integers `nums`, return *the length of the longest consecutive elements sequence*.\n\nYou must write an algorithm that runs in `O(n)` time.",
        [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        [
            {"input": "nums = [100,4,200,1,3,2]", "output": "4"},
            {"input": "nums = [0,3,7,2,5,8,4,6,0,1]", "output": "9"},
        ],
        {
            "python": "class Solution:\n    def longestConsecutive(self, nums: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar longestConsecutive = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [100, 4, 200, 1, 3, 2]}, "expected_output": 4},
            {"input": {"nums": [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]}, "expected_output": 9},
            {"input": {"nums": []}, "expected_output": 0},
        ],
        [
            "Put all numbers into a hash set for O(1) membership checks.",
            "Only start counting a streak from `num` if `num - 1` is NOT in the set.",
            "Advance `cur = num + 1` while `cur` is in the set and track the max streak length.",
            "Each number is visited at most twice, giving linear time.",
        ],
        """class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        best = 0
        for x in s:
            if x - 1 not in s:
                y = x + 1
                while y in s:
                    y += 1
                best = max(best, y - x)
        return best""",
        "Store values in a set and only expand upward from sequence starts (`x - 1 not in set`).",
        "O(n)",
        "O(n)",
        estimated_time="20 min",
        acceptance_rate=47.3,
    ),
    make_problem(
        329,
        "Google",
        "longest-increasing-path-in-a-matrix",
        "Longest Increasing Path in a Matrix",
        "Medium",
        ["Array", "Dynamic Programming", "Depth-First Search", "Matrix", "Memoization"],
        "Given an `m x n` integers `matrix`, return *the length of the longest increasing path in `matrix`*.\n\nFrom each cell, you can either move in four directions: left, right, up, or down. You **may not** move **diagonally** or move **outside the boundary** (i.e., wrap-around is not allowed).",
        [
            "m == matrix.length, n == matrix[i].length",
            "1 <= m, n <= 200",
            "0 <= matrix[i][j] <= 2^31 - 1",
        ],
        [
            {"input": "matrix = [[9,9,4],[6,6,8],[2,1,1]]", "output": "4"},
            {"input": "matrix = [[3,4,5],[3,2,6],[2,2,1]]", "output": "4"},
        ],
        {
            "python": "class Solution:\n    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} matrix\n * @return {number}\n */\nvar longestIncreasingPath = function(matrix) {\n    \n};",
        },
        [
            {"input": {"matrix": [[9, 9, 4], [6, 6, 8], [2, 1, 1]]}, "expected_output": 4},
            {"input": {"matrix": [[3, 4, 5], [3, 2, 6], [2, 2, 1]]}, "expected_output": 4},
            {"input": {"matrix": [[1]]}, "expected_output": 1},
        ],
        [
            "Strictly increasing edges form a DAG, so no cycles can occur.",
            "Define `dfs(r, c)` as the longest increasing path starting at `(r, c)`.",
            "Memoize each cell result in an `m x n` cache.",
            "Return the maximum `dfs(r, c)` across all cells.",
        ],
        """class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        from functools import lru_cache
        m, n = len(matrix), len(matrix[0])
        @lru_cache(None)
        def dfs(r, c):
            best = 1
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] > matrix[r][c]:
                    best = max(best, 1 + dfs(nr, nc))
            return best
        return max(dfs(r, c) for r in range(m) for c in range(n))""",
        "Run memoized DFS over strictly increasing neighbors, exploiting the implied DAG structure.",
        "O(m * n)",
        "O(m * n)",
        estimated_time="25 min",
        acceptance_rate=54.1,
    ),
    make_problem(
        8,
        "Google",
        "string-to-integer-atoi",
        "String to Integer (atoi)",
        "Medium",
        ["String"],
        "Implement the `myAtoi(string s)` function, which converts a string to a 32-bit signed integer.\n\n1. **Whitespace**: Ignore any leading whitespace (`\" \"`).\n2. **Signedness**: Determine the sign by checking if the next character is `'-'` or `'+'`, assuming positivity if neither is present.\n3. **Conversion**: Read the integer by skipping leading zeros until a non-digit character is encountered or the end of the string is reached. If no digits were read, return `0`.\n4. **Rounding**: Clamp the integer to the 32-bit signed integer range `[-2^31, 2^31 - 1]`.",
        ["0 <= s.length <= 200", "`s` consists of English letters, digits, `' '`, `'+'`, `'-'`, and `'.'`."],
        [
            {"input": 's = "42"', "output": "42"},
            {"input": 's = "   -042"', "output": "-42"},
            {"input": 's = "1337c0d3"', "output": "1337"},
        ],
        {
            "python": "class Solution:\n    def myAtoi(self, s: str) -> int:\n        ",
            "javascript": "/**\n * @param {string} s\n * @return {number}\n */\nvar myAtoi = function(s) {\n    \n};",
        },
        [
            {"input": {"s": "42"}, "expected_output": 42},
            {"input": {"s": "   -042"}, "expected_output": -42},
            {"input": {"s": "1337c0d3"}, "expected_output": 1337},
            {"input": {"s": "words and 987"}, "expected_output": 0},
        ],
        [
            "Advance an index past leading `' '` characters.",
            "Check one optional `'+'` or `'-'` character.",
            "Consume consecutive digits `'0'..'9'` and accumulate `val = val * 10 + digit`.",
            "Clamp the signed result to `[-2**31, 2**31 - 1]`.",
        ],
        """class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)
        while i < n and s[i] == " ":
            i += 1
        if i == n:
            return 0
        sign = 1
        if s[i] in "+-":
            sign = -1 if s[i] == "-" else 1
            i += 1
        val = 0
        while i < n and s[i].isdigit():
            val = val * 10 + int(s[i])
            i += 1
        val *= sign
        return max(-2**31, min(2**31 - 1, val))""",
        "Scan whitespace, optional sign, and consecutive digits sequentially, then clamp to 32-bit signed bounds.",
        "O(n)",
        "O(1)",
        estimated_time="15 min",
        acceptance_rate=17.8,
    ),
    make_problem(
        230,
        "Google",
        "kth-smallest-element-in-a-bst",
        "Kth Smallest Element in a BST",
        "Medium",
        ["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
        "Given the `root` of a binary search tree, and an integer `k`, return *the `k`-th smallest value (**1-indexed**) of all the values of the nodes in the tree*.",
        [
            "The number of nodes in the tree is `n`.",
            "1 <= k <= n <= 10^4",
            "0 <= Node.val <= 10^4",
        ],
        [
            {"input": "root = [3,1,4,null,2], k = 1", "output": "1"},
            {"input": "root = [5,3,6,2,4,null,null,1], k = 3", "output": "3"},
        ],
        {
            "python": "class Solution:\n    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:\n        ",
            "javascript": "/**\n * @param {TreeNode} root\n * @param {number} k\n * @return {number}\n */\nvar kthSmallest = function(root, k) {\n    \n};",
        },
        [
            {"input": {"root": [3, 1, 4, None, 2], "k": 1}, "expected_output": 1},
            {"input": {"root": [5, 3, 6, 2, 4, None, None, 1], "k": 3}, "expected_output": 3},
            {"input": {"root": [1], "k": 1}, "expected_output": 1},
        ],
        [
            "An inorder traversal of a BST visits node values in ascending sorted order.",
            "Use an explicit stack for iterative inorder traversal so you can stop immediately on the `k`-th pop.",
            "Decrement `k` each time a node is popped.",
            "When `k == 0`, return `node.val`.",
        ],
        """class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        cur = root
        while stack or cur:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            k -= 1
            if k == 0:
                return cur.val
            cur = cur.right
        return -1""",
        "Run iterative inorder traversal with early termination once `k` nodes have been visited.",
        "O(H + k)",
        "O(H)",
        estimated_time="15 min",
        acceptance_rate=73.4,
    ),

    # --- HARD (4) ---
    make_problem(
        84,
        "Google",
        "largest-rectangle-in-histogram",
        "Largest Rectangle in Histogram",
        "Hard",
        ["Array", "Stack", "Monotonic Stack"],
        "Given an array of integers `heights` representing the histogram's bar height where the width of each bar is `1`, return *the area of the largest rectangle in the histogram*.",
        ["1 <= heights.length <= 10^5", "0 <= heights[i] <= 10^4"],
        [
            {"input": "heights = [2,1,5,6,2,3]", "output": "10"},
            {"input": "heights = [2,4]", "output": "4"},
        ],
        {
            "python": "class Solution:\n    def largestRectangleArea(self, heights: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} heights\n * @return {number}\n */\nvar largestRectangleArea = function(heights) {\n    \n};",
        },
        [
            {"input": {"heights": [2, 1, 5, 6, 2, 3]}, "expected_output": 10},
            {"input": {"heights": [2, 4]}, "expected_output": 4},
            {"input": {"heights": [2, 1, 2]}, "expected_output": 3},
        ],
        [
            "Any maximal rectangle has its height equal to one of the bars.",
            "Maintain a monotonic increasing stack of `(start_idx, height)` pairs.",
            "When a shorter bar arrives, pop taller bars and compute area using how far left they could extend.",
            "Append a sentinel height `0` or flush the remaining stack at the end.",
        ],
        """class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        best = 0
        for i, h in enumerate(heights + [0]):
            start = i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                best = max(best, height * (i - idx))
                start = idx
            stack.append((start, h))
        return best""",
        "Use a monotonic increasing stack tracking earliest valid left index for each bar height.",
        "O(n)",
        "O(n)",
        estimated_time="30 min",
        acceptance_rate=45.2,
    ),
    make_problem(
        85,
        "Google",
        "maximal-rectangle",
        "Maximal Rectangle",
        "Hard",
        ["Array", "Dynamic Programming", "Stack", "Matrix", "Monotonic Stack"],
        "Given a `rows x cols` binary `matrix` filled with `'0'`'s and `'1'`'s, find the largest rectangle containing only `'1'`'s and return *its area*.",
        [
            "rows == matrix.length, cols == matrix[i].length",
            "1 <= rows, cols <= 200",
            "matrix[i][j] is `'0'` or `'1'`.",
        ],
        [
            {"input": 'matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]', "output": "6"},
            {"input": 'matrix = [["0"]]', "output": "0"},
        ],
        {
            "python": "class Solution:\n    def maximalRectangle(self, matrix: List[List[str]]) -> int:\n        ",
            "javascript": "/**\n * @param {character[][]} matrix\n * @return {number}\n */\nvar maximalRectangle = function(matrix) {\n    \n};",
        },
        [
            {"input": {"matrix": [["1", "0", "1", "0", "0"], ["1", "0", "1", "1", "1"], ["1", "1", "1", "1", "1"], ["1", "0", "0", "1", "0"]]}, "expected_output": 6},
            {"input": {"matrix": [["0"]]}, "expected_output": 0},
            {"input": {"matrix": [["1"]]}, "expected_output": 1},
        ],
        [
            "Treat each row as the base of a histogram of consecutive `'1'`s above it.",
            "Update `heights[c] = heights[c] + 1` if `matrix[r][c] == '1'` else `0`.",
            "Run the O(n) Largest Rectangle in Histogram algorithm on `heights` for each row.",
            "Track the global maximum area across all rows.",
        ],
        """class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        cols = len(matrix[0])
        heights = [0] * cols
        best = 0
        for row in matrix:
            for c in range(cols):
                heights[c] = heights[c] + 1 if row[c] == "1" else 0
            stack = []
            for i, h in enumerate(heights + [0]):
                start = i
                while stack and stack[-1][1] > h:
                    idx, height = stack.pop()
                    best = max(best, height * (i - idx))
                    start = idx
                stack.append((start, h))
        return best""",
        "Build column height histograms row by row and compute largest histogram rectangle with a monotonic stack.",
        "O(rows * cols)",
        "O(cols)",
        estimated_time="35 min",
        acceptance_rate=51.1,
    ),
    make_problem(
        943,
        "Google",
        "find-the-shortest-superstring",
        "Find the Shortest Superstring",
        "Hard",
        ["Array", "String", "Dynamic Programming", "Bit Manipulation", "Bitmask"],
        "Given an array of strings `words`, return *the smallest string that contains each string in `words` as a substring*. If there are multiple valid strings of the smallest length, return **any of them**.\n\nYou may assume that no string in `words` is a substring of another string in `words`.",
        [
            "1 <= words.length <= 12",
            "1 <= words[i].length <= 20",
            "`words[i]` consists of lowercase English letters.",
            "All the strings of `words` are **unique**.",
        ],
        [
            {"input": 'words = ["alex","loves","leetcode"]', "output": '"alexlovesleetcode"'},
            {"input": 'words = ["catg","ctaagt","gcta","ttca","atgcatc"]', "output": '"gctaagttcatgcatc"'},
        ],
        {
            "python": "class Solution:\n    def shortestSuperstring(self, words: List[str]) -> str:\n        ",
            "javascript": "/**\n * @param {string[]} words\n * @return {string}\n */\nvar shortestSuperstring = function(words) {\n    \n};",
        },
        [
            {"input": {"words": ["alex", "loves", "leetcode"]}, "expected_output": "alexlovesleetcode"},
            {"input": {"words": ["catg", "ctaagt", "gcta", "ttca", "atgcatc"]}, "expected_output": "gctaagttcatgcatc"},
            {"input": {"words": ["abc", "bca", "cab"]}, "expected_output": "abcab"},
        ],
        [
            "With `n <= 12`, bitmask DP over subsets is feasible.",
            "Precompute `overlap[i][j]`: the longest suffix of `words[i]` matching a prefix of `words[j]`.",
            "Let `dp[mask][last]` be the maximum total overlap saved after covering `mask` ending at `last` (or track shortest string/parent pointers).",
            "Reconstruct the path with maximum saved overlap to obtain the shortest superstring.",
        ],
        """class Solution:
    def shortestSuperstring(self, words: List[str]) -> str:
        n = len(words)
        overlaps = [[0] * n for _ in range(n)]
        for i, x in enumerate(words):
            for j, y in enumerate(words):
                if i != j:
                    for k in range(min(len(x), len(y)), -1, -1):
                        if x.endswith(y[:k]):
                            overlaps[i][j] = k
                            break
        dp = [[-1] * n for _ in range(1 << n)]
        parent = [[-1] * n for _ in range(1 << n)]
        for i in range(n):
            dp[1 << i][i] = 0
        for mask in range(1, 1 << n):
            for bit in range(n):
                if (mask >> bit) & 1:
                    pmask = mask ^ (1 << bit)
                    if pmask == 0:
                        continue
                    for i in range(n):
                        if (pmask >> i) & 1 and dp[pmask][i] >= 0:
                            val = dp[pmask][i] + overlaps[i][bit]
                            if val > dp[mask][bit]:
                                dp[mask][bit] = val
                                parent[mask][bit] = i
        perm = []
        mask = (1 << n) - 1
        last = max(range(n), key=lambda i: dp[mask][i])
        while last != -1:
            perm.append(last)
            nxt = parent[mask][last]
            mask ^= (1 << last)
            last = nxt
        perm.reverse()
        ans = words[perm[0]]
        for i in range(1, len(perm)):
            ov = overlaps[perm[i - 1]][perm[i]]
            ans += words[perm[i]][ov:]
        return ans""",
        "Model as Traveling Salesman over suffix-prefix overlaps using bitmask DP and reconstruct the shortest string.",
        "O(n^2 * (2^n + W))",
        "O(n * 2^n)",
        estimated_time="40 min",
        acceptance_rate=44.6,
    ),
    make_problem(
        44,
        "Google",
        "wildcard-matching",
        "Wildcard Matching",
        "Hard",
        ["String", "Dynamic Programming", "Greedy", "Recursion"],
        "Given an input string (`s`) and a pattern (`p`), implement wildcard pattern matching with support for `'?'` and `'*'` where:\n- `'?'` Matches any single character.\n- `'*'` Matches any sequence of characters (including the empty sequence).\n\nThe matching should cover the **entire** input string (not partial).",
        [
            "0 <= s.length, p.length <= 2000",
            "`s` contains only lowercase English letters.",
            "`p` contains only lowercase English letters, `'?'` or `'*'`.",
        ],
        [
            {"input": 's = "aa", p = "a"', "output": "false"},
            {"input": 's = "aa", p = "*"', "output": "true"},
            {"input": 's = "cb", p = "?a"', "output": "false"},
        ],
        {
            "python": "class Solution:\n    def isMatch(self, s: str, p: str) -> bool:\n        ",
            "javascript": "/**\n * @param {string} s\n * @param {string} p\n * @return {boolean}\n */\nvar isMatch = function(s, p) {\n    \n};",
        },
        [
            {"input": {"s": "aa", "p": "a"}, "expected_output": False},
            {"input": {"s": "aa", "p": "*"}, "expected_output": True},
            {"input": {"s": "cb", "p": "?a"}, "expected_output": False},
            {"input": {"s": "adceb", "p": "*a*b"}, "expected_output": True},
        ],
        [
            "Try matching greedily with two pointers `i` in `s` and `j` in `p`.",
            "Whenever `p[j] == '*'`, remember `star_j = j` and `match_i = i`, advancing `j += 1`.",
            "On mismatch, if `star_j != -1`, backtrack to `j = star_j + 1` and let `'*'` consume one more char (`match_i += 1; i = match_i`).",
            "After `s` finishes, ensure all remaining chars in `p` are `'*'`.",
        ],
        """class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        i = j = 0
        star_j = -1
        match_i = 0
        while i < len(s):
            if j < len(p) and (p[j] == s[i] or p[j] == "?"):
                i += 1
                j += 1
            elif j < len(p) and p[j] == "*":
                star_j = j
                match_i = i
                j += 1
            elif star_j != -1:
                j = star_j + 1
                match_i += 1
                i = match_i
            else:
                return False
        while j < len(p) and p[j] == "*":
            j += 1
        return j == len(p)""",
        "Use greedy two-pointer backtracking storing only the most recent `'*'` position.",
        "O(|s| + |p|) average, O(|s|*|p|) worst",
        "O(1)",
        estimated_time="35 min",
        acceptance_rate=28.3,
    ),
]
