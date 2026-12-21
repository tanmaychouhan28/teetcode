from .problem_builder import make_problem

ADOBE_PROBLEMS = [
    # --- EASY (8) ---
    make_problem(
        682,
        "Adobe",
        "baseball-game",
        "Baseball Game",
        "Easy",
        ["Array", "Stack", "Simulation"],
        "You are keeping the scores for a baseball game with strange rules. At the beginning of the game, you start with an empty record.\n\nYou are given a list of strings `operations`, where `operations[i]` is the `i`-th operation you must apply to the record and is one of the following:\n- An integer `x`: Record a new score of `x`.\n- `'+'`: Record a new score that is the sum of the previous two scores.\n- `'D'`: Record a new score that is the double of the previous score.\n- `'C'`: Invalidate the previous score, removing it from the record.\n\nReturn *the sum of all the scores on the record after applying all the operations*.",
        [
            "1 <= operations.length <= 1000",
            "`operations[i]` is `'C'`, `'D'`, `'+'`, or a string representing an integer in `[-3 * 10^4, 3 * 10^4]`.",
        ],
        [
            {"input": 'ops = ["5","2","C","D","+"]', "output": "30"},
            {"input": 'ops = ["5","-2","4","C","D","9","+","+"]', "output": "27"},
        ],
        {
            "python": "class Solution:\n    def calPoints(self, operations: List[str]) -> int:\n        ",
            "javascript": "/**\n * @param {string[]} operations\n * @return {number}\n */\nvar calPoints = function(operations) {\n    \n};",
        },
        [
            {"input": {"operations": ["5", "2", "C", "D", "+"]}, "expected_output": 30},
            {"input": {"operations": ["5", "-2", "4", "C", "D", "9", "+", "+"]}, "expected_output": 27},
            {"input": {"operations": ["1", "C"]}, "expected_output": 0},
        ],
        [
            "Use a stack list `record`.",
            "For `'C'`, `record.pop()`; for `'D'`, push `2 * record[-1]`; for `'+'`, push `record[-1] + record[-2]`.",
            "Otherwise push `int(op)`.",
            "Return `sum(record)`.",
        ],
        """class Solution:
    def calPoints(self, operations: List[str]) -> int:
        rec = []
        for op in operations:
            if op == "C":
                rec.pop()
            elif op == "D":
                rec.append(rec[-1] * 2)
            elif op == "+":
                rec.append(rec[-1] + rec[-2])
            else:
                rec.append(int(op))
        return sum(rec)""",
        "Simulate the running score stack directly and return its total sum.",
        "O(n)",
        "O(n)",
        estimated_time="10 min",
        acceptance_rate=77.1,
    ),
    make_problem(
        821,
        "Adobe",
        "shortest-distance-to-a-character",
        "Shortest Distance to a Character",
        "Easy",
        ["Array", "Two Pointers", "String"],
        "Given a string `s` and a character `c` that occurs in `s`, return *an array of integers `answer` where `answer.length == s.length` and `answer[i]` is the **distance** from index `i` to the **closest** occurrence of character `c` in `s`*.",
        [
            "1 <= s.length <= 10^4",
            "`s[i]` and `c` are lowercase English letters.",
            "It is guaranteed that `c` occurs at least once in `s`.",
        ],
        [
            {"input": 's = "loveleetcode", c = "e"', "output": "[3,2,1,0,1,0,0,1,2,2,1,0]"},
            {"input": 's = "aaab", c = "b"', "output": "[3,2,1,0]"},
        ],
        {
            "python": "class Solution:\n    def shortestToChar(self, s: str, c: str) -> List[int]:\n        ",
            "javascript": "/**\n * @param {string} s\n * @param {character} c\n * @return {number[]}\n */\nvar shortestToChar = function(s, c) {\n    \n};",
        },
        [
            {"input": {"s": "loveleetcode", "c": "e"}, "expected_output": [3, 2, 1, 0, 1, 0, 0, 1, 2, 2, 1, 0]},
            {"input": {"s": "aaab", "c": "b"}, "expected_output": [3, 2, 1, 0]},
        ],
        [
            "Do two linear sweeps over `s`.",
            "First sweep left-to-right tracking the most recent position `prev` of `c`.",
            "Second sweep right-to-left taking the minimum against the nearest `c` on the right.",
        ],
        """class Solution:
    def shortestToChar(self, s: str, c: str) -> List[int]:
        n = len(s)
        ans = [n] * n
        prev = -n
        for i in range(n):
            if s[i] == c:
                prev = i
            ans[i] = min(ans[i], i - prev)
        prev = 2 * n
        for i in range(n - 1, -1, -1):
            if s[i] == c:
                prev = i
            ans[i] = min(ans[i], prev - i)
        return ans""",
        "Run left-to-right and right-to-left passes keeping the closest seen target index.",
        "O(n)",
        "O(n)",
        estimated_time="12 min",
        acceptance_rate=71.8,
    ),
    make_problem(
        709,
        "Adobe",
        "to-lower-case",
        "To Lower Case",
        "Easy",
        ["String"],
        "Given a string `s`, return *the string after replacing every uppercase letter with the same lowercase letter*.",
        [
            "1 <= s.length <= 100",
            "`s` consists of printable ASCII characters.",
        ],
        [
            {"input": 's = "Hello"', "output": '"hello"'},
            {"input": 's = "here"', "output": '"here"'},
            {"input": 's = "LOVELY"', "output": '"lovely"'},
        ],
        {
            "python": "class Solution:\n    def toLowerCase(self, s: str) -> str:\n        ",
            "javascript": "/**\n * @param {string} s\n * @return {string}\n */\nvar toLowerCase = function(s) {\n    \n};",
        },
        [
            {"input": {"s": "Hello"}, "expected_output": "hello"},
            {"input": {"s": "here"}, "expected_output": "here"},
            {"input": {"s": "LOVELY"}, "expected_output": "lovely"},
        ],
        [
            "Uppercase ASCII `'A'..'Z'` map to `'a'..'z'` by adding 32 to their code point.",
            "Or simply use built-in `.lower()` / ASCII shifting.",
        ],
        """class Solution:
    def toLowerCase(self, s: str) -> str:
        return "".join(chr(ord(c) + 32) if "A" <= c <= "Z" else c for c in s)""",
        "Map each uppercase ASCII letter `'A'..'Z'` to lowercase by shifting its code point by +32.",
        "O(n)",
        "O(n)",
        estimated_time="5 min",
        acceptance_rate=83.7,
    ),
    make_problem(
        766,
        "Adobe",
        "toeplitz-matrix",
        "Toeplitz Matrix",
        "Easy",
        ["Array", "Matrix"],
        "Given an `m x n` `matrix`, return *`true` if the matrix is Toeplitz. Otherwise, return `false`*.\n\nA matrix is **Toeplitz** if every diagonal from top-left to bottom-right has the same elements.",
        [
            "m == matrix.length, n == matrix[i].length",
            "1 <= m, n <= 20",
            "0 <= matrix[i][j] <= 99",
        ],
        [
            {"input": "matrix = [[1,2,3,4],[5,1,2,3],[9,5,1,2]]", "output": "true"},
            {"input": "matrix = [[1,2],[2,2]]", "output": "false"},
        ],
        {
            "python": "class Solution:\n    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:\n        ",
            "javascript": "/**\n * @param {number[][]} matrix\n * @return {boolean}\n */\nvar isToeplitzMatrix = function(matrix) {\n    \n};",
        },
        [
            {"input": {"matrix": [[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]}, "expected_output": True},
            {"input": {"matrix": [[1, 2], [2, 2]]}, "expected_output": False},
        ],
        [
            "A diagonal consists of cells `(r, c)` and `(r - 1, c - 1)`.",
            "Check that `matrix[r][c] == matrix[r - 1][c - 1]` for all `r >= 1, c >= 1`.",
        ],
        """class Solution:
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
        for r in range(1, len(matrix)):
            for c in range(1, len(matrix[0])):
                if matrix[r][c] != matrix[r - 1][c - 1]:
                    return False
        return True""",
        "Verify every element with `r > 0, c > 0` matches its top-left diagonal neighbor.",
        "O(m * n)",
        "O(1)",
        estimated_time="8 min",
        acceptance_rate=69.1,
    ),
    make_problem(
        541,
        "Adobe",
        "reverse-string-ii",
        "Reverse String II",
        "Easy",
        ["Two Pointers", "String"],
        "Given a string `s` and an integer `k`, reverse the first `k` characters for every `2k` characters counting from the start of the string.\n\nIf there are fewer than `k` characters left, reverse all of them. If there are less than `2k` but greater than or equal to `k` characters, then reverse the first `k` characters and leave the other as original.",
        [
            "1 <= s.length <= 10^4",
            "`s` consists of only lowercase English letters.",
            "1 <= k <= 10^4",
        ],
        [
            {"input": 's = "abcdefg", k = 2', "output": '"bacdfeg"'},
            {"input": 's = "abcd", k = 2', "output": '"bacd"'},
        ],
        {
            "python": "class Solution:\n    def reverseStr(self, s: str, k: int) -> str:\n        ",
            "javascript": "/**\n * @param {string} s\n * @param {number} k\n * @return {string}\n */\nvar reverseStr = function(s, k) {\n    \n};",
        },
        [
            {"input": {"s": "abcdefg", "k": 2}, "expected_output": "bacdfeg"},
            {"input": {"s": "abcd", "k": 2}, "expected_output": "bacd"},
        ],
        [
            "Convert `s` into a character list `arr = list(s)`.",
            "Step `i` in increments of `2 * k` from `0` to `len(s) - 1`.",
            "Reverse the slice `arr[i : i + k]` in-place.",
        ],
        """class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        arr = list(s)
        for i in range(0, len(arr), 2 * k):
            arr[i:i + k] = reversed(arr[i:i + k])
        return "".join(arr)""",
        "Iterate in strides of `2k` and reverse each `[i, i + k)` slice.",
        "O(n)",
        "O(n)",
        estimated_time="10 min",
        acceptance_rate=51.1,
    ),
    make_problem(
        599,
        "Adobe",
        "minimum-index-sum-of-two-lists",
        "Minimum Index Sum of Two Lists",
        "Easy",
        ["Array", "Hash Table", "String"],
        "Given two arrays of strings `list1` and `list2`, find the **common strings with the least index sum**.\n\nA **common string** is a string that appeared in both `list1` and `list2`.\n\nA **common string with the least index sum** is a common string such that if it appeared at `list1[i]` and `list2[j]` then `i + j` should be the minimum value among all the other **common strings**.\n\nReturn *all the **common strings with the least index sum***. Return the answer in **any order**.",
        [
            "1 <= list1.length, list2.length <= 1000",
            "All strings of `list1` are **unique**. All strings of `list2` are **unique**.",
        ],
        [
            {"input": 'list1 = ["Shogun","Tapioca Express","Burger King","KFC"], list2 = ["Piatti","The Grill at Torrey Pines","Hungry Hunter Steakhouse","Shogun"]', "output": '["Shogun"]'},
            {"input": 'list1 = ["Shogun","Tapioca Express","Burger King","KFC"], list2 = ["KFC","Shogun","Burger King"]', "output": '["Shogun"]'},
        ],
        {
            "python": "class Solution:\n    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:\n        ",
            "javascript": "/**\n * @param {string[]} list1\n * @param {string[]} list2\n * @return {string[]}\n */\nvar findRestaurant = function(list1, list2) {\n    \n};",
        },
        [
            {"input": {"list1": ["Shogun", "Tapioca Express", "Burger King", "KFC"], "list2": ["Piatti", "The Grill at Torrey Pines", "Hungry Hunter Steakhouse", "Shogun"]}, "expected_output": ["Shogun"]},
            {"input": {"list1": ["Shogun", "Tapioca Express", "Burger King", "KFC"], "list2": ["KFC", "Shogun", "Burger King"]}, "expected_output": ["Shogun"]},
            {"input": {"list1": ["happy", "sad", "good"], "list2": ["sad", "happy", "good"]}, "expected_output": ["sad", "happy"]},
        ],
        [
            "Index every string in `list1` using a hash map `pos[name] = i`.",
            "Iterate `j, s` over `list2`; if `s in pos`, compute `idx_sum = pos[s] + j`.",
            "Reset the answer list when finding a strictly smaller `idx_sum`, or append on ties.",
        ],
        """class Solution:
    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        pos = {s: i for i, s in enumerate(list1)}
        best = float("inf")
        ans = []
        for j, s in enumerate(list2):
            if s in pos:
                total = pos[s] + j
                if total < best:
                    best = total
                    ans = [s]
                elif total == best:
                    ans.append(s)
        return ans""",
        "Hash `list1` indices and scan `list2` maintaining the minimum index-sum matches.",
        "O(n1 + n2)",
        "O(n1)",
        estimated_time="12 min",
        acceptance_rate=56.5,
    ),
    make_problem(
        27,
        "Adobe",
        "remove-element",
        "Remove Element",
        "Easy",
        ["Array", "Two Pointers"],
        "Given an integer array `nums` and an integer `val`, remove all occurrences of `val` in `nums` **in-place**. The order of the elements may be changed. Then return *the number of elements in `nums` which are not equal to `val`*.\n\nConsider the number of elements in `nums` which are not equal to `val` be `k`. To get accepted, you need to:\n- Change the array `nums` such that the first `k` elements of `nums` contain the elements which are not equal to `val`.\n- Return `k`.",
        [
            "0 <= nums.length <= 100",
            "0 <= nums[i] <= 50",
            "0 <= val <= 100",
        ],
        [
            {"input": "nums = [3,2,2,3], val = 3", "output": "2, nums = [2,2,_,_]"},
            {"input": "nums = [0,1,2,2,3,0,4,2], val = 2", "output": "5, nums = [0,1,4,0,3,_,_,_]"},
        ],
        {
            "python": "class Solution:\n    def removeElement(self, nums: List[int], val: int) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @param {number} val\n * @return {number}\n */\nvar removeElement = function(nums, val) {\n    \n};",
        },
        [
            {"input": {"nums": [3, 2, 2, 3], "val": 3}, "expected_output": [2, 2]},
            {"input": {"nums": [0, 1, 2, 2, 3, 0, 4, 2], "val": 2}, "expected_output": [0, 1, 3, 0, 4]},
        ],
        [
            "Use a `k` write pointer starting at `0`.",
            "Copy every `x` where `x != val` into `nums[k]` and increment `k`.",
            "Return `k`.",
        ],
        """class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for x in nums:
            if x != val:
                nums[k] = x
                k += 1
        return k""",
        "Compact non-matching values toward the prefix with a single slow write pointer and return `k`.",
        "O(n)",
        "O(1)",
        estimated_time="8 min",
        acceptance_rate=58.0,
    ),
    make_problem(
        58,
        "Adobe",
        "length-of-last-word",
        "Length of Last Word",
        "Easy",
        ["String"],
        "Given a string `s` consisting of words and spaces, return *the length of the **last** word in the string*.\n\nA **word** is a maximal substring consisting of non-space characters only.",
        [
            "1 <= s.length <= 10^4",
            "`s` consists of only English letters and spaces `' '`.",
            "There will be at least one word in `s`.",
        ],
        [
            {"input": 's = "Hello World"', "output": "5"},
            {"input": 's = "   fly me   to   the moon  "', "output": "4"},
        ],
        {
            "python": "class Solution:\n    def lengthOfLastWord(self, s: str) -> int:\n        ",
            "javascript": "/**\n * @param {string} s\n * @return {number}\n */\nvar lengthOfLastWord = function(s) {\n    \n};",
        },
        [
            {"input": {"s": "Hello World"}, "expected_output": 5},
            {"input": {"s": "   fly me   to   the moon  "}, "expected_output": 4},
            {"input": {"s": "luffy is still joyboy"}, "expected_output": 6},
        ],
        [
            "Scan backward from `len(s) - 1`.",
            "First skip trailing spaces, then count non-space characters until another space or index `0`.",
        ],
        """class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        while i >= 0 and s[i] == " ":
            i -= 1
        length = 0
        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1
        return length""",
        "Skip trailing spaces from the end of `s` and count the contiguous non-space letters of the final word.",
        "O(n)",
        "O(1)",
        estimated_time="5 min",
        acceptance_rate=53.4,
    ),

    # --- MEDIUM (16) ---
    make_problem(
        78,
        "Adobe",
        "subsets",
        "Subsets",
        "Medium",
        ["Array", "Backtracking", "Bit Manipulation"],
        "Given an integer array `nums` of **unique** elements, return *all possible subsets (the power set)*.\n\nThe solution set **must not** contain duplicate subsets. Return the solution in **any order**.",
        [
            "1 <= nums.length <= 10",
            "-10 <= nums[i] <= 10",
            "All the numbers of `nums` are **unique**.",
        ],
        [
            {"input": "nums = [1,2,3]", "output": "[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]"},
            {"input": "nums = [0]", "output": "[[],[0]]"},
        ],
        {
            "python": "class Solution:\n    def subsets(self, nums: List[int]) -> List[List[int]]:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {number[][]}\n */\nvar subsets = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [1, 2, 3]}, "expected_output": [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]},
            {"input": {"nums": [0]}, "expected_output": [[], [0]]},
        ],
        [
            "Start with `res = [[]]`.",
            "For each element `x` in `nums`, append `[cur + [x] for cur in res]` to `res`.",
            "Backtracking or bitmasks `0 .. (1 << n) - 1` produce the exact same `2^n` subsets.",
        ],
        """class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        for x in nums:
            res += [cur + [x] for cur in res]
        return res""",
        "Iteratively double the subset list by appending each new number to every existing subset.",
        "O(n * 2^n)",
        "O(n * 2^n)",
        estimated_time="15 min",
        acceptance_rate=78.9,
    ),
    make_problem(
        633,
        "Adobe",
        "sum-of-square-numbers",
        "Sum of Square Numbers",
        "Medium",
        ["Math", "Two Pointers", "Binary Search"],
        "Given a non-negative integer `c`, decide whether there are two integers `a` and `b` such that `a^2 + b^2 = c`.",
        ["0 <= c <= 2^31 - 1"],
        [
            {"input": "c = 5", "output": "true"},
            {"input": "c = 3", "output": "false"},
        ],
        {
            "python": "class Solution:\n    def judgeSquareSum(self, c: int) -> bool:\n        ",
            "javascript": "/**\n * @param {number} c\n * @return {boolean}\n */\nvar judgeSquareSum = function(c) {\n    \n};",
        },
        [
            {"input": {"c": 5}, "expected_output": True},
            {"input": {"c": 3}, "expected_output": False},
            {"input": {"c": 4}, "expected_output": True},
        ],
        [
            "Notice `0 <= a <= b <= floor(sqrt(c))`.",
            "Use two pointers: `lo = 0` and `hi = int(math.isqrt(c))`.",
            "Compare `lo*lo + hi*hi` to `c` and move `lo += 1` or `hi -= 1` accordingly.",
        ],
        """import math
class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        lo, hi = 0, math.isqrt(c)
        while lo <= hi:
            s = lo * lo + hi * hi
            if s == c:
                return True
            if s < c:
                lo += 1
            else:
                hi -= 1
        return False""",
        "Apply two pointers between `0` and `isqrt(c)` searching for a pair of squares summing to `c`.",
        "O(sqrt(c))",
        "O(1)",
        estimated_time="12 min",
        acceptance_rate=36.5,
    ),
    make_problem(
        2352,
        "Adobe",
        "equal-row-and-column-pairs",
        "Equal Row and Column Pairs",
        "Medium",
        ["Array", "Hash Table", "Matrix", "Simulation"],
        "Given a **0-indexed** `n x n` integer matrix `grid`, *return the number of pairs `(r_i, c_j)` such that row `r_i` and column `c_j` are equal*.\n\nA row and column pair is considered equal if they contain the same elements in the same order (i.e., an equal array).",
        [
            "n == grid.length == grid[i].length",
            "1 <= n <= 200",
            "1 <= grid[i][j] <= 10^5",
        ],
        [
            {"input": "grid = [[3,2,1],[1,7,6],[2,7,7]]", "output": "1"},
            {"input": "grid = [[3,1,2,2],[1,4,4,5],[2,4,2,2],[2,4,2,2]]", "output": "3"},
        ],
        {
            "python": "class Solution:\n    def equalPairs(self, grid: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} grid\n * @return {number}\n */\nvar equalPairs = function(grid) {\n    \n};",
        },
        [
            {"input": {"grid": [[3, 2, 1], [1, 7, 6], [2, 7, 7]]}, "expected_output": 1},
            {"input": {"grid": [[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]]}, "expected_output": 3},
        ],
        [
            "Count frequencies of every row converted to an immutable tuple `tuple(row)`.",
            "Iterate over each column `tuple(grid[r][c] for r in range(n))`.",
            "Add `row_counts[col_tuple]` to the answer.",
        ],
        """from collections import Counter
class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        n = len(grid)
        rows = Counter(tuple(r) for r in grid)
        return sum(rows[tuple(grid[r][c] for r in range(n))] for c in range(n))""",
        "Hash row tuples into a frequency table and accumulate matches across all column tuples.",
        "O(n^2)",
        "O(n^2)",
        estimated_time="15 min",
        acceptance_rate=70.6,
    ),
    make_problem(
        2125,
        "Adobe",
        "number-of-laser-beams-in-a-bank",
        "Number of Laser Beams in a Bank",
        "Medium",
        ["Array", "Math", "String", "Matrix"],
        "Anti-theft security devices are activated inside a bank. You are given a **0-indexed** binary string array `bank` representing the floor plan of the bank, which is an `m x n` 2D matrix. `bank[i]` represents the `i`-th row, consisting of `'0'`s and `'1'`s. `'0'` means the cell is empty, while `'1'` means the cell has a security device.\n\nThere is **one** laser beam between any two security devices if both conditions are met:\n- The two devices are located on two **different rows**: `r1` and `r2`, where `r1 < r2`.\n- For each row `i` where `r1 < i < r2`, there are **no security devices** in the `i`-th row.\n\nReturn *the total number of laser beams in the bank*.",
        [
            "m == bank.length, n == bank[i].length",
            "1 <= m, n <= 500",
            "`bank[i][j]` is either `'0'` or `'1'`.",
        ],
        [
            {"input": 'bank = ["011001","000000","010100","001000"]', "output": "8"},
            {"input": 'bank = ["000","111","000"]', "output": "0"},
        ],
        {
            "python": "class Solution:\n    def numberOfBeams(self, bank: List[str]) -> int:\n        ",
            "javascript": "/**\n * @param {string[]} bank\n * @return {number}\n */\nvar numberOfBeams = function(bank) {\n    \n};",
        },
        [
            {"input": {"bank": ["011001", "000000", "010100", "001000"]}, "expected_output": 8},
            {"input": {"bank": ["000", "111", "000"]}, "expected_output": 0},
        ],
        [
            "Rows with zero devices simply disappear from laser blocking considerations.",
            "Keep `prev` as the device count of the last non-empty row.",
            "When a row has `cnt = row.count('1') > 0`, add `prev * cnt` to the answer and set `prev = cnt`.",
        ],
        """class Solution:
    def numberOfBeams(self, bank: List[str]) -> int:
        ans = prev = 0
        for row in bank:
            cnt = row.count("1")
            if cnt:
                ans += prev * cnt
                prev = cnt
        return ans""",
        "Multiply consecutive non-empty row device counts in one linear pass.",
        "O(m * n)",
        "O(1)",
        estimated_time="12 min",
        acceptance_rate=85.5,
    ),
    make_problem(
        1657,
        "Adobe",
        "determine-if-two-strings-are-close",
        "Determine if Two Strings Are Close",
        "Medium",
        ["Hash Table", "String", "Sorting", "Counting"],
        "Two strings are considered **close** if you can attain one from the other using the following operations:\n- Operation 1: Swap any two **existing** characters.\n- Operation 2: Transform every occurrence of one **existing** character into another **existing** character, and do the same with the other character.\n\nGiven two strings `word1` and `word2`, return `true` *if `word1` and `word2` are **close**, and `false` otherwise*.",
        [
            "1 <= word1.length, word2.length <= 10^5",
            "`word1` and `word2` contain only lowercase English letters.",
        ],
        [
            {"input": 'word1 = "abc", word2 = "bca"', "output": "true"},
            {"input": 'word1 = "a", word2 = "aa"', "output": "false"},
            {"input": 'word1 = "cabbba", word2 = "abbccc"', "output": "true"},
        ],
        {
            "python": "class Solution:\n    def closeStrings(self, word1: str, word2: str) -> bool:\n        ",
            "javascript": "/**\n * @param {string} word1\n * @param {string} word2\n * @return {boolean}\n */\nvar closeStrings = function(word1, word2) {\n    \n};",
        },
        [
            {"input": {"word1": "abc", "word2": "bca"}, "expected_output": True},
            {"input": {"word1": "a", "word2": "aa"}, "expected_output": False},
            {"input": {"word1": "cabbba", "word2": "abbccc"}, "expected_output": True},
        ],
        [
            "Operation 1 lets you reorder characters arbitrarily.",
            "Operation 2 lets you permute which character owns which frequency count, WITHOUT creating new characters or deleting existing ones.",
            "Therefore two words are close iff `set(word1) == set(word2)` AND `sorted(Counter(word1).values()) == sorted(Counter(word2).values())`.",
        ],
        """from collections import Counter
class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False
        c1, c2 = Counter(word1), Counter(word2)
        return set(c1.keys()) == set(c2.keys()) and sorted(c1.values()) == sorted(c2.values())""",
        "Verify matching character alphabets and matching sorted frequency multisets.",
        "O(n)",
        "O(1)",
        estimated_time="15 min",
        acceptance_rate=54.1,
    ),
    make_problem(
        1433,
        "Adobe",
        "check-if-a-string-can-break-another-string",
        "Check If a String Can Break Another String",
        "Medium",
        ["String", "Greedy", "Sorting"],
        "Given two strings `s1` and `s2` with the same size, check if some permutation of string `s1` can break some permutation of string `s2` or vice-versa. In other words `s2` can break `s1` or vice-versa.\n\nA string `x` can break string `y` (both of size `n`) if `x[i] >= y[i]` (in alphabetical order) for all `i` between `0` and `n - 1`.",
        [
            "s1.length == n, s2.length == n",
            "1 <= n <= 10^5",
            "All strings consist of lowercase English letters.",
        ],
        [
            {"input": 's1 = "abc", s2 = "xya"', "output": "true"},
            {"input": 's1 = "abe", s2 = "acd"', "output": "false"},
        ],
        {
            "python": "class Solution:\n    def checkIfCanBreak(self, s1: str, s2: str) -> bool:\n        ",
            "javascript": "/**\n * @param {string} s1\n * @param {string} s2\n * @return {boolean}\n */\nvar checkIfCanBreak = function(s1, s2) {\n    \n};",
        },
        [
            {"input": {"s1": "abc", "s2": "xya"}, "expected_output": True},
            {"input": {"s1": "abe", "s2": "acd"}, "expected_output": False},
            {"input": {"s1": "leetcodee", "s2": "interview"}, "expected_output": True},
        ],
        [
            "To test whether some permutation of `s1` dominates `s2`, sort both strings.",
            "Compare character by character across `(a, b) in zip(sorted(s1), sorted(s2))`.",
            "Return `all(a >= b for ...) or all(b >= a for ...)`.",
        ],
        """class Solution:
    def checkIfCanBreak(self, s1: str, s2: str) -> bool:
        a = sorted(s1)
        b = sorted(s2)
        return all(x >= y for x, y in zip(a, b)) or all(y >= x for x, y in zip(a, b))""",
        "Sort both strings and check whether either sorted string dominates the other at every position.",
        "O(n log n)",
        "O(n)",
        estimated_time="15 min",
        acceptance_rate=69.9,
    ),
    make_problem(
        324,
        "Adobe",
        "wiggle-sort-ii",
        "Wiggle Sort II",
        "Medium",
        ["Array", "Divide and Conquer", "Greedy", "Sorting", "Quickselect"],
        "Given an integer array `nums`, reorder it such that `nums[0] < nums[1] > nums[2] < nums[3]...`.\n\nYou may assume the input array always has a valid answer.",
        [
            "1 <= nums.length <= 5 * 10^4",
            "0 <= nums[i] <= 5000",
            "It is guaranteed that there will be an answer for the given input `nums`.",
        ],
        [
            {"input": "nums = [1,5,1,1,6,4]", "output": "[1,6,1,5,1,4]"},
            {"input": "nums = [1,3,2,2,3,1]", "output": "[2,3,1,3,1,2]"},
        ],
        {
            "python": "class Solution:\n    def wiggleSort(self, nums: List[int]) -> None:\n        \"\"\"\n        Do not return anything, modify nums in-place instead.\n        \"\"\"\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {void} Do not return anything, modify nums in-place instead.\n */\nvar wiggleSort = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [1, 5, 1, 1, 6, 4]}, "expected_output": [1, 6, 1, 5, 1, 4]},
            {"input": {"nums": [1, 3, 2, 2, 3, 1]}, "expected_output": [2, 3, 1, 3, 1, 2]},
        ],
        [
            "If you sort `nums` and interleave smallest-to-largest naively, duplicate median values can land next to each other!",
            "Instead, split sorted `nums` into `small` (first half `(n + 1)//2` elements) and `large` (remaining elements).",
            "Reverse BOTH halves so median elements stay as far apart as possible!",
            "Place `reversed(small)` into even indices `nums[::2]` and `reversed(large)` into odd indices `nums[1::2]`.",
        ],
        """class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        s = sorted(nums)
        half = (len(nums) + 1) // 2
        nums[::2] = s[:half][::-1]
        nums[1::2] = s[half:][::-1]""",
        "Sort, split into lower and upper halves, and interleave both halves in reverse order to separate duplicate medians.",
        "O(n log n)",
        "O(n)",
        estimated_time="25 min",
        acceptance_rate=35.0,
    ),
    make_problem(
        1877,
        "Adobe",
        "minimize-maximum-pair-sum-in-array",
        "Minimize Maximum Pair Sum in Array",
        "Medium",
        ["Array", "Two Pointers", "Greedy", "Sorting"],
        "The **pair sum** of a pair `(a, b)` is equal to `a + b`. The **maximum pair sum** is the largest **pair sum** in a list of pairs.\n\nGiven an array `nums` of **even** length `n`, pair up the elements of `nums` into `n / 2` pairs such that:\n- Each element of `nums` is in **exactly one** pair, and\n- The **maximum pair sum** is **minimized**.\n\nReturn *the minimized **maximum pair sum** after optimally pairing up the elements*.",
        [
            "n == nums.length",
            "2 <= n <= 10^5",
            "`n` is even.",
            "1 <= nums[i] <= 10^5",
        ],
        [
            {"input": "nums = [3,5,2,3]", "output": "7"},
            {"input": "nums = [3,5,4,2,4,6]", "output": "8"},
        ],
        {
            "python": "class Solution:\n    def minPairSum(self, nums: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar minPairSum = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [3, 5, 2, 3]}, "expected_output": 7},
            {"input": {"nums": [3, 5, 4, 2, 4, 6]}, "expected_output": 8},
        ],
        [
            "Pairing the largest value with the smallest value prevents extremes from compounding.",
            "Sort `nums` ascending.",
            "Return `max(nums[i] + nums[n - 1 - i] for i in range(n // 2))`.",
        ],
        """class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        return max(nums[i] + nums[n - 1 - i] for i in range(n // 2))""",
        "Sort the array and pair opposite endpoints from outermost inward to minimize the worst pair sum.",
        "O(n log n)",
        "O(1)",
        estimated_time="12 min",
        acceptance_rate=81.6,
    ),
    make_problem(
        1963,
        "Adobe",
        "minimum-number-of-swaps-to-make-the-string-balanced-adobe",
        "Minimum Number of Swaps to Make the String Balanced",
        "Medium",
        ["Two Pointers", "String", "Stack", "Greedy"],
        "You are given a **0-indexed** string `s` of **even** length `n`. The string consists of exactly `n / 2` opening brackets `'['` and `n / 2` closing brackets `']'`.\n\nYou may swap the brackets at **any** two indices **any** number of times.\n\nReturn *the **minimum** number of swaps to make `s` **balanced***.",
        [
            "n == s.length",
            "2 <= n <= 10^6",
            "`s` consists of `'['` and `']'` with equal counts.",
        ],
        [
            {"input": 's = "][]["', "output": "1"},
            {"input": 's = "]]][[["', "output": "2"},
            {"input": 's = "[]"', "output": "0"},
        ],
        {
            "python": "class Solution:\n    def minSwaps(self, s: str) -> int:\n        ",
            "javascript": "/**\n * @param {string} s\n * @return {number}\n */\nvar minSwaps = function(s) {\n    \n};",
        },
        [
            {"input": {"s": "][]["}, "expected_output": 1},
            {"input": {"s": "]]][[["}, "expected_output": 2},
            {"input": {"s": "[]"}, "expected_output": 0},
        ],
        [
            "Cancel out every already-matched `[]` pair using an open-bracket counter.",
            "The remaining unmatched characters have the form `]]]...[[[` (`m` closing, `m` opening).",
            "Each optimal swap fixes two mismatched pairs at once, so return `(m + 1) // 2`.",
        ],
        """class Solution:
    def minSwaps(self, s: str) -> int:
        unmatched = 0
        for ch in s:
            if ch == "[":
                unmatched += 1
            elif unmatched > 0:
                unmatched -= 1
        return (unmatched + 1) // 2""",
        "Count unmatched opening brackets after greedily pairing `[]` and return `ceil(unmatched / 2)`.",
        "O(n)",
        "O(1)",
        estimated_time="18 min",
        acceptance_rate=72.9,
    ),
    make_problem(
        120,
        "Adobe",
        "triangle",
        "Triangle",
        "Medium",
        ["Array", "Dynamic Programming"],
        "Given a `triangle` array, return *the minimum path sum from top to bottom*.\n\nFor each step, you may move to an adjacent number of the row below. More formally, if you are on index `i` on the current row, you may move to either index `i` or index `i + 1` on the next row.",
        [
            "1 <= triangle.length <= 200",
            "`triangle[0].length == 1`, `triangle[i].length == triangle[i - 1].length + 1`",
            "-10^4 <= triangle[i][j] <= 10^4",
        ],
        [
            {"input": "triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]", "output": "11"},
            {"input": "triangle = [[-10]]", "output": "-10"},
        ],
        {
            "python": "class Solution:\n    def minimumTotal(self, triangle: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} triangle\n * @return {number}\n */\nvar minimumTotal = function(triangle) {\n    \n};",
        },
        [
            {"input": {"triangle": [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]}, "expected_output": 11},
            {"input": {"triangle": [[-10]]}, "expected_output": -10},
        ],
        [
            "Bottom-up DP avoids boundary checks cleanly.",
            "Initialize `dp = triangle[-1][:]` from the bottom row.",
            "For each row moving upward from `len(triangle) - 2` down to `0`, update `dp[j] = triangle[r][j] + min(dp[j], dp[j + 1])`.",
            "Return `dp[0]`.",
        ],
        """class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        dp = triangle[-1][:]
        for r in range(len(triangle) - 2, -1, -1):
            for c in range(r + 1):
                dp[c] = triangle[r][c] + min(dp[c], dp[c + 1])
        return dp[0]""",
        "Run bottom-up 1D DP from the base row to the apex taking `min(dp[c], dp[c + 1])`.",
        "O(n^2)",
        "O(n)",
        estimated_time="15 min",
        acceptance_rate=57.6,
    ),
    make_problem(
        1465,
        "Adobe",
        "maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts",
        "Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts",
        "Medium",
        ["Array", "Greedy", "Sorting"],
        "You are given a rectangular cake of size `h x w` and two arrays of integers `horizontalCuts` and `verticalCuts`.\n\nReturn *the maximum area of a piece of cake after you cut at each horizontal and vertical position provided in the arrays `horizontalCuts` and `verticalCuts`*. Since the answer can be a large number, return this **modulo** `10^9 + 7`.",
        [
            "2 <= h, w <= 10^9",
            "1 <= horizontalCuts.length <= min(h - 1, 10^5)",
            "1 <= verticalCuts.length <= min(w - 1, 10^5)",
        ],
        [
            {"input": "h = 5, w = 4, horizontalCuts = [1,2,4], verticalCuts = [1,3]", "output": "4"},
            {"input": "h = 5, w = 4, horizontalCuts = [3,1], verticalCuts = [1]", "output": "6"},
        ],
        {
            "python": "class Solution:\n    def maxArea(self, h: int, w: int, horizontalCuts: List[int], verticalCuts: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number} h\n * @param {number} w\n * @param {number[]} horizontalCuts\n * @param {number[]} verticalCuts\n * @return {number}\n */\nvar maxArea = function(h, w, horizontalCuts, verticalCuts) {\n    \n};",
        },
        [
            {"input": {"h": 5, "w": 4, "horizontalCuts": [1, 2, 4], "verticalCuts": [1, 3]}, "expected_output": 4},
            {"input": {"h": 5, "w": 4, "horizontalCuts": [3, 1], "verticalCuts": [1]}, "expected_output": 6},
            {"input": {"h": 5, "w": 4, "horizontalCuts": [3], "verticalCuts": [3]}, "expected_output": 9},
        ],
        [
            "Horizontal and vertical cuts act independently.",
            "Sort `horizontalCuts` (including boundaries `0` and `h`) to find the largest height gap.",
            "Sort `verticalCuts` (including boundaries `0` and `w`) to find the largest width gap.",
            "Return `(max_h * max_w) % (10**9 + 7)`.",
        ],
        """class Solution:
    def maxArea(self, h: int, w: int, horizontalCuts: List[int], verticalCuts: List[int]) -> int:
        hs = sorted([0] + horizontalCuts + [h])
        vs = sorted([0] + verticalCuts + [w])
        max_h = max(hs[i + 1] - hs[i] for i in range(len(hs) - 1))
        max_w = max(vs[i + 1] - vs[i] for i in range(len(vs) - 1))
        return (max_h * max_w) % (10**9 + 7)""",
        "Find maximum consecutive intervals independently along sorted horizontal and vertical cuts and multiply modulo `10^9 + 7`.",
        "O(H log H + V log V)",
        "O(1)",
        estimated_time="15 min",
        acceptance_rate=40.7,
    ),
    make_problem(
        75,
        "Adobe",
        "sort-colors",
        "Sort Colors",
        "Medium",
        ["Array", "Two Pointers", "Sorting"],
        "Given an array `nums` with `n` objects colored red, white, or blue, sort them **in-place** so that objects of the same color are adjacent, with the colors in the order red, white, and blue.\n\nWe will use the integers `0`, `1`, and `2` to represent the color red, white, and blue, respectively.\n\nYou must solve this problem without using the library's sort function.",
        [
            "n == nums.length",
            "1 <= n <= 300",
            "`nums[i]` is either `0`, `1`, or `2`.",
        ],
        [
            {"input": "nums = [2,0,2,1,1,0]", "output": "[0,0,1,1,2,2]"},
            {"input": "nums = [2,0,1]", "output": "[0,1,2]"},
        ],
        {
            "python": "class Solution:\n    def sortColors(self, nums: List[int]) -> None:\n        \"\"\"\n        Do not return anything, modify nums in-place instead.\n        \"\"\"\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {void} Do not return anything, modify nums in-place instead.\n */\nvar sortColors = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [2, 0, 2, 1, 1, 0]}, "expected_output": [0, 0, 1, 1, 2, 2]},
            {"input": {"nums": [2, 0, 1]}, "expected_output": [0, 1, 2]},
        ],
        [
            "Use Dutch National Flag 3-way partitioning with pointers `low = 0`, `mid = 0`, `high = n - 1`.",
            "If `nums[mid] == 0`, swap with `low` and advance both `low` and `mid`.",
            "If `nums[mid] == 1`, advance `mid`.",
            "If `nums[mid] == 2`, swap with `high` and decrement `high` (do NOT advance `mid` yet because the swapped value needs inspection).",
        ],
        """class Solution:
    def sortColors(self, nums: List[int]) -> None:
        lo, mid, hi = 0, 0, len(nums) - 1
        while mid <= hi:
            if nums[mid] == 0:
                nums[lo], nums[mid] = nums[mid], nums[lo]
                lo += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[hi] = nums[hi], nums[mid]
                hi -= 1""",
        "Apply one-pass Dutch National Flag three-way partitioning in-place.",
        "O(n)",
        "O(1)",
        estimated_time="15 min",
        acceptance_rate=64.9,
    ),
    make_problem(
        74,
        "Adobe",
        "search-a-2d-matrix",
        "Search a 2D Matrix",
        "Medium",
        ["Array", "Binary Search", "Matrix"],
        "You are given an `m x n` integer matrix `matrix` with the following two properties:\n- Each row is sorted in non-decreasing order.\n- The first integer of each row is greater than the last integer of the previous row.\n\nGiven an integer `target`, return `true` *if `target` is in `matrix` or `false` otherwise*.\n\nYou must write a solution in `O(log(m * n))` time complexity.",
        [
            "m == matrix.length, n == matrix[i].length",
            "1 <= m, n <= 100",
            "-10^4 <= matrix[i][j], target <= 10^4",
        ],
        [
            {"input": "matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3", "output": "true"},
            {"input": "matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13", "output": "false"},
        ],
        {
            "python": "class Solution:\n    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:\n        ",
            "javascript": "/**\n * @param {number[][]} matrix\n * @param {number} target\n * @return {boolean}\n */\nvar searchMatrix = function(matrix, target) {\n    \n};",
        },
        [
            {"input": {"matrix": [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], "target": 3}, "expected_output": True},
            {"input": {"matrix": [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], "target": 13}, "expected_output": False},
        ],
        [
            "Treat the `m x n` matrix as a flattened sorted array of length `m * n`.",
            "Map flat index `mid` to `(mid // n, mid % n)`.",
            "Run standard binary search over `[0, m * n - 1]`.",
        ],
        """class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        lo, hi = 0, m * n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            val = matrix[mid // n][mid % n]
            if val == target:
                return True
            if val < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return False""",
        "Binary search the matrix virtually flattened in row-major order via `mid // n` and `mid % n`.",
        "O(log(m * n))",
        "O(1)",
        estimated_time="15 min",
        acceptance_rate=50.9,
    ),
    make_problem(
        2679,
        "Adobe",
        "sum-in-a-matrix",
        "Sum in a Matrix",
        "Medium",
        ["Array", "Sorting", "Heap (Priority Queue)", "Matrix", "Simulation"],
        "You are given a **0-indexed** 2D integer array `nums`. Initially, your score is `0`. Perform the following operations until the matrix becomes empty:\n1. From each row in the matrix, select the largest number and remove it. In the case of a tie, it does not matter which one is chosen.\n2. Identify the highest number amongst all those removed in step 1. Add that number to your **score**.\n\nReturn *the final **score***.",
        [
            "1 <= nums.length <= 300",
            "1 <= nums[i].length <= 500",
            "0 <= nums[i][j] <= 10^3",
        ],
        [
            {"input": "nums = [[7,2,1],[6,4,2],[6,5,3],[3,2,1]]", "output": "15"},
            {"input": "nums = [[1]]", "output": "1"},
        ],
        {
            "python": "class Solution:\n    def matrixSum(self, nums: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} nums\n * @return {number}\n */\nvar matrixSum = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [[7, 2, 1], [6, 4, 2], [6, 5, 3], [3, 2, 1]]}, "expected_output": 15},
            {"input": {"nums": [[1]]}, "expected_output": 1},
        ],
        [
            "Sorting each row puts the largest remaining element in matching column positions across rows.",
            "Sort each row ascending.",
            "For each column `c` from `0` to `cols - 1`, add `max(row[c] for row in nums)` to the score.",
        ],
        """class Solution:
    def matrixSum(self, nums: List[List[int]]) -> int:
        for row in nums:
            row.sort()
        return sum(max(col) for col in zip(*nums))""",
        "Sort every row independently and sum the column-wise maximums.",
        "O(R * C log C)",
        "O(1)",
        estimated_time="12 min",
        acceptance_rate=59.9,
    ),
    make_problem(
        36,
        "Adobe",
        "valid-sudoku",
        "Valid Sudoku",
        "Medium",
        ["Array", "Hash Table", "Matrix"],
        "Determine if a `9 x 9` Sudoku board is valid. Only the filled cells need to be validated **according to the following rules**:\n1. Each row must contain the digits `1-9` without repetition.\n2. Each column must contain the digits `1-9` without repetition.\n3. Each of the nine `3 x 3` sub-boxes of the grid must contain the digits `1-9` without repetition.",
        [
            "board.length == 9, board[i].length == 9",
            "`board[i][j]` is a digit `1-9` or `'.'`.",
        ],
        [
            {"input": 'board = [["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]', "output": "true"},
        ],
        {
            "python": "class Solution:\n    def isValidSudoku(self, board: List[List[str]]) -> bool:\n        ",
            "javascript": "/**\n * @param {character[][]} board\n * @return {boolean}\n */\nvar isValidSudoku = function(board) {\n    \n};",
        },
        [
            {
                "input": {
                    "board": [
                        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
                        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
                        [".", "9", "8", ".", ".", ".", ".", "6", "."],
                        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                        [".", "6", ".", ".", ".", ".", "2", "8", "."],
                        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
                    ]
                },
                "expected_output": True,
            },
            {
                "input": {
                    "board": [
                        ["8", "3", ".", ".", "7", ".", ".", ".", "."],
                        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
                        [".", "9", "8", ".", ".", ".", ".", "6", "."],
                        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                        [".", "6", ".", ".", ".", ".", "2", "8", "."],
                        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
                    ]
                },
                "expected_output": False,
            },
        ],
        [
            "Maintain three sets (or 9 sets each): `rows[r]`, `cols[c]`, and `boxes[(r // 3, c // 3)]`.",
            "Skip cells containing `'.'`.",
            "If `val` already appears in the row, column, or 3x3 box set, return `False`.",
        ],
        """class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                b = (r // 3) * 3 + (c // 3)
                if val in rows[r] or val in cols[c] or val in boxes[b]:
                    return False
                rows[r].add(val)
                cols[c].add(val)
                boxes[b].add(val)
        return True""",
        "Track seen digits per row, column, and 3x3 box in a single 81-cell pass.",
        "O(1)",
        "O(1)",
        estimated_time="15 min",
        acceptance_rate=60.8,
    ),
    make_problem(
        2279,
        "Adobe",
        "maximum-bags-with-full-capacity-of-rocks",
        "Maximum Bags With Full Capacity of Rocks",
        "Medium",
        ["Array", "Greedy", "Sorting"],
        "You have `n` bags numbered from `0` to `n - 1`. You are given two **0-indexed** integer arrays `capacity` and `rocks`. The `i`-th bag can hold a maximum of `capacity[i]` rocks and currently contains `rocks[i]` rocks. You are also given an integer `additionalRocks`, the number of additional rocks you can place in **any** of the bags.\n\nReturn *the **maximum** number of bags that could have full capacity after placing the additional rocks in some bags*.",
        [
            "n == capacity.length == rocks.length",
            "1 <= n <= 5 * 10^4",
            "0 <= rocks[i] <= capacity[i] <= 10^9",
            "0 <= additionalRocks <= 10^9",
        ],
        [
            {"input": "capacity = [2,3,4,5], rocks = [1,2,4,4], additionalRocks = 2", "output": "3"},
            {"input": "capacity = [10,2,2], rocks = [2,2,0], additionalRocks = 100", "output": "3"},
        ],
        {
            "python": "class Solution:\n    def maximumBags(self, capacity: List[int], rocks: List[int], additionalRocks: int) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} capacity\n * @param {number[]} rocks\n * @param {number} additionalRocks\n * @return {number}\n */\nvar maximumBags = function(capacity, rocks, additionalRocks) {\n    \n};",
        },
        [
            {"input": {"capacity": [2, 3, 4, 5], "rocks": [1, 2, 4, 4], "additionalRocks": 2}, "expected_output": 3},
            {"input": {"capacity": [10, 2, 2], "rocks": [2, 2, 0], "additionalRocks": 100}, "expected_output": 3},
        ],
        [
            "Compute remaining space `need[i] = capacity[i] - rocks[i]` for each bag.",
            "Sort `need` ascending so we fill the nearly-full bags first.",
            "Greedily subtract `req` from `additionalRocks` while `additionalRocks >= req` and increment the count.",
        ],
        """class Solution:
    def maximumBags(self, capacity: List[int], rocks: List[int], additionalRocks: int) -> int:
        needs = sorted(c - r for c, r in zip(capacity, rocks))
        full = 0
        for req in needs:
            if additionalRocks >= req:
                additionalRocks -= req
                full += 1
            else:
                break
        return full""",
        "Sort remaining capacities ascending and greedily fill the cheapest bags first.",
        "O(n log n)",
        "O(n)",
        estimated_time="12 min",
        acceptance_rate=67.6,
    ),

    # --- HARD (4) ---
    make_problem(
        1402,
        "Adobe",
        "reducing-dishes",
        "Reducing Dishes",
        "Hard",
        ["Array", "Dynamic Programming", "Greedy", "Sorting"],
        "A chef has collected data on the `satisfaction` level of his `n` dishes. Chef can cook any dish in `1` unit of time.\n\n**Like-time coefficient** of a dish is defined as the time taken to cook that dish including previous dishes multiplied by its satisfaction level i.e. `time[i] * satisfaction[i]`.\n\nReturn the maximum sum of **like-time coefficient** that the chef can obtain after preparing some amount of dishes.\n\nDishes can be prepared in **any** order and the chef can discard some dishes to get this maximum value.",
        [
            "n == satisfaction.length",
            "1 <= n <= 500",
            "-1000 <= satisfaction[i] <= 1000",
        ],
        [
            {"input": "satisfaction = [-1,-8,0,5,-9]", "output": "14"},
            {"input": "satisfaction = [4,3,2]", "output": "20"},
            {"input": "satisfaction = [-1,-4,-5]", "output": "0"},
        ],
        {
            "python": "class Solution:\n    def maxSatisfaction(self, satisfaction: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} satisfaction\n * @return {number}\n */\nvar maxSatisfaction = function(satisfaction) {\n    \n};",
        },
        [
            {"input": {"satisfaction": [-1, -8, 0, 5, -9]}, "expected_output": 14},
            {"input": {"satisfaction": [4, 3, 2]}, "expected_output": 20},
            {"input": {"satisfaction": [-1, -4, -5]}, "expected_output": 0},
        ],
        [
            "Cook the most satisfying dishes last so they receive larger `time` multipliers.",
            "Sort `satisfaction` descending.",
            "Maintain a running suffix sum `prefix_sum` of included dishes: adding one more dish `x` increases total score by `prefix_sum + x`.",
            "Keep adding dishes as long as `prefix_sum + x > 0`.",
        ],
        """class Solution:
    def maxSatisfaction(self, satisfaction: List[int]) -> int:
        satisfaction.sort(reverse=True)
        total = prefix = 0
        for x in satisfaction:
            prefix += x
            if prefix <= 0:
                break
            total += prefix
        return total""",
        "Sort descending and greedily add dishes while the marginal gain (`running sum`) stays positive.",
        "O(n log n)",
        "O(1)",
        estimated_time="22 min",
        acceptance_rate=76.2,
    ),
    make_problem(
        980,
        "Adobe",
        "unique-paths-iii",
        "Unique Paths III",
        "Hard",
        ["Array", "Backtracking", "Bit Manipulation", "Matrix"],
        "You are given an `m x n` integer array `grid` where `grid[i][j]` could be:\n- `1` representing the starting square. There is exactly one starting square.\n- `2` representing the ending square. There is exactly one ending square.\n- `0` representing empty squares we can walk over.\n- `-1` representing obstacles that we cannot walk over.\n\nReturn *the number of 4-directional walks from the starting square to the ending square, that walk over every non-obstacle square exactly once*.",
        [
            "m == grid.length, n == grid[i].length",
            "1 <= m * n <= 20",
            "`-1 <= grid[i][j] <= 2`",
        ],
        [
            {"input": "grid = [[1,0,0,0],[0,0,0,0],[0,0,2,-1]]", "output": "2"},
            {"input": "grid = [[1,0,0,0],[0,0,0,0],[0,0,0,2]]", "output": "4"},
        ],
        {
            "python": "class Solution:\n    def uniquePathsIII(self, grid: List[List[int]]) -> int:\n        ",
            "javascript": "/**\n * @param {number[][]} grid\n * @return {number}\n */\nvar uniquePathsIII = function(grid) {\n    \n};",
        },
        [
            {"input": {"grid": [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]}, "expected_output": 2},
            {"input": {"grid": [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]]}, "expected_output": 4},
            {"input": {"grid": [[0, 1], [2, 0]]}, "expected_output": 0},
        ],
        [
            "Count total walkable cells (`grid[r][c] != -1`) and find the start coordinates.",
            "Run DFS backtracking from `(start_r, start_c)` with `remaining` walkable cells left to visit.",
            "When reaching cell `2`, increment count ONLY if `remaining == 1` (all empty cells visited).",
            "Temporarily mark visited squares `-1` and restore on backtrack.",
        ],
        """class Solution:
    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        sr = sc = walkables = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] != -1:
                    walkables += 1
                if grid[r][c] == 1:
                    sr, sc = r, c
        def dfs(r, c, rem):
            if grid[r][c] == 2:
                return 1 if rem == 1 else 0
            orig = grid[r][c]
            grid[r][c] = -1
            ways = 0
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] != -1:
                    ways += dfs(nr, nc, rem - 1)
            grid[r][c] = orig
            return ways
        return dfs(sr, sc, walkables)""",
        "Perform Hamiltonian path DFS backtracking verifying all non-obstacle squares are visited before exiting at `2`.",
        "O(3^(m * n))",
        "O(m * n)",
        estimated_time="30 min",
        acceptance_rate=82.2,
    ),
    make_problem(
        41,
        "Adobe",
        "first-missing-positive",
        "First Missing Positive",
        "Hard",
        ["Array", "Hash Table"],
        "Given an unsorted integer array `nums`. Return *the smallest positive integer that is not present in `nums`*.\n\nYou must implement an algorithm that runs in `O(n)` time and uses `O(1)` auxiliary space.",
        [
            "1 <= nums.length <= 10^5",
            "-2^31 <= nums[i] <= 2^31 - 1",
        ],
        [
            {"input": "nums = [1,2,0]", "output": "3"},
            {"input": "nums = [3,4,-1,1]", "output": "2"},
            {"input": "nums = [7,8,9,11,12]", "output": "1"},
        ],
        {
            "python": "class Solution:\n    def firstMissingPositive(self, nums: List[int]) -> int:\n        ",
            "javascript": "/**\n * @param {number[]} nums\n * @return {number}\n */\nvar firstMissingPositive = function(nums) {\n    \n};",
        },
        [
            {"input": {"nums": [1, 2, 0]}, "expected_output": 3},
            {"input": {"nums": [3, 4, -1, 1]}, "expected_output": 2},
            {"input": {"nums": [7, 8, 9, 11, 12]}, "expected_output": 1},
        ],
        [
            "The answer must lie in `[1, n + 1]` where `n = len(nums)`.",
            "Use cyclic sort: place every `1 <= x <= n` into slot `nums[x - 1]` by swapping while `nums[nums[i] - 1] != nums[i]`.",
            "Scan left-to-right and return the first `i + 1` where `nums[i] != i + 1` (or `n + 1`).",
        ],
        """class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                target = nums[i] - 1
                nums[i], nums[target] = nums[target], nums[i]
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        return n + 1""",
        "Apply in-place cyclic placement for values in `[1, n]` and scan for the first mismatched index.",
        "O(n)",
        "O(1)",
        estimated_time="28 min",
        acceptance_rate=39.9,
    ),
    make_problem(
        132,
        "Adobe",
        "palindrome-partitioning-ii",
        "Palindrome Partitioning II",
        "Hard",
        ["String", "Dynamic Programming"],
        "Given a string `s`, partition `s` such that every substring of the partition is a **palindrome**.\n\nReturn *the **minimum** cuts needed for a palindrome partitioning of `s`*.",
        [
            "1 <= s.length <= 2000",
            "`s` consists of lowercase English letters only.",
        ],
        [
            {"input": 's = "aab"', "output": "1"},
            {"input": 's = "a"', "output": "0"},
            {"input": 's = "ab"', "output": "1"},
        ],
        {
            "python": "class Solution:\n    def minCut(self, s: str) -> int:\n        ",
            "javascript": "/**\n * @param {string} s\n * @return {number}\n */\nvar minCut = function(s) {\n    \n};",
        },
        [
            {"input": {"s": "aab"}, "expected_output": 1},
            {"input": {"s": "a"}, "expected_output": 0},
            {"input": {"s": "ab"}, "expected_output": 1},
            {"input": {"s": "coder"}, "expected_output": 4},
        ],
        [
            "Let `cuts[i]` be the minimum cuts needed for prefix `s[:i]` (so `cuts[0] = -1`).",
            "Expand palindromes around every possible odd and even center `c`.",
            "Whenever `s[l:r+1]` is a palindrome, relax `cuts[r + 1] = min(cuts[r + 1], cuts[l] + 1)`.",
            "This expand-around-center approach uses `O(n)` space and `O(n^2)` time.",
        ],
        """class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        cuts = [i - 1 for i in range(n + 1)]
        for center in range(n):
            for l, r in ((center, center), (center, center + 1)):
                while l >= 0 and r < n and s[l] == s[r]:
                    cuts[r + 1] = min(cuts[r + 1], cuts[l] + 1)
                    l -= 1
                    r += 1
        return cuts[n]""",
        "Expand odd and even palindromes around every center to relax prefix minimum-cut DP in linear extra space.",
        "O(n^2)",
        "O(n)",
        estimated_time="30 min",
        acceptance_rate=34.5,
    ),
]
