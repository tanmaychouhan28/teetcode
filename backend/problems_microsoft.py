from .problem_builder import make_problem

MICROSOFT_PROBLEMS = [
    # ==================== MICROSOFT EASY ====================
    make_problem(
        leetcode_id=1822,
        company="Microsoft",
        slug="sign-of-the-product-of-an-array",
        title="Sign of the Product of an Array",
        difficulty="Easy",
        topics=["Arrays", "Math"],
        description=(
            "Implement a function `signFunc(x)` that returns:\n"
            "- `1` if `x` is positive.\n"
            "- `-1` if `x` is negative.\n"
            "- `0` if `x` is equal to `0`.\n\n"
            "You are given an integer array `nums`. Let `product` be the product of all values in the array `nums`.\n\n"
            "Return `signFunc(product)`."
        ),
        constraints=["1 <= nums.length <= 1000", "-100 <= nums[i] <= 100"],
        examples=[
            {"input": "nums = [-1,-2,-3,-4,3,2,1]", "output": "1", "explanation": "Product is 144, signFunc(144) = 1."},
            {"input": "nums = [1,5,0,2,-3]", "output": "0", "explanation": "Product is 0."}
        ],
        starter_code={
            "python": "class Solution:\n    def arraySign(self, nums: list[int]) -> int:\n        return 0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int arraySign(vector<int>& nums) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int arraySign(int[] nums) {\n        return 0;\n    }\n}",
            "javascript": "var arraySign = function(nums) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[[-1, -2, -3, -4, 3, 2, 1]]", "expected_output": "1", "is_hidden": False},
            {"input": "[[1, 5, 0, 2, -3]]", "expected_output": "0", "is_hidden": False},
            {"input": "[[-1, 1, -1, 1, -1]]", "expected_output": "-1", "is_hidden": True}
        ],
        hints=[
            "Avoid multiplying all numbers directly, which would overflow 64-bit integers in C++/Java.",
            "If any element is `0`, the entire product is `0` — return `0` immediately.",
            "Otherwise, only the parity of negative numbers determines the sign.",
            "Flip `sign = -sign` each time you see a negative number."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def arraySign(self, nums: list[int]) -> int:\n"
            "        sign = 1\n"
            "        for x in nums:\n"
            "            if x == 0:\n"
            "                return 0\n"
            "            if x < 0:\n"
            "                sign = -sign\n"
            "        return sign"
        ),
        solution_explanation="Track only the sign bit without computing the actual product to prevent overflow in O(n) time and O(1) space.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="10 min",
        acceptance_rate=65.2
    ),
    make_problem(
        leetcode_id=9,
        company="Microsoft",
        slug="palindrome-number",
        title="Palindrome Number",
        difficulty="Easy",
        topics=["Math"],
        description="Given an integer `x`, return `true` if `x` is a palindrome, and `false` otherwise.",
        constraints=["-2^31 <= x <= 2^31 - 1"],
        examples=[
            {"input": "x = 121", "output": "true", "explanation": "121 reads as 121 from left to right and from right to left."},
            {"input": "x = -121", "output": "false", "explanation": "From left to right, it reads -121. From right to left, it becomes 121-."}
        ],
        starter_code={
            "python": "class Solution:\n    def isPalindrome(self, x: int) -> bool:\n        return False\n",
            "cpp": "class Solution {\npublic:\n    bool isPalindrome(int x) {\n        return false;\n    }\n};",
            "java": "class Solution {\n    public boolean isPalindrome(int x) {\n        return false;\n    }\n}",
            "javascript": "var isPalindrome = function(x) {\n    return false;\n};"
        },
        test_cases=[
            {"input": "[121]", "expected_output": "true", "is_hidden": False},
            {"input": "[-121]", "expected_output": "false", "is_hidden": False},
            {"input": "[10]", "expected_output": "false", "is_hidden": True}
        ],
        hints=[
            "Negative numbers are never palindromes. Non-zero numbers ending in `0` also cannot be palindromes.",
            "Can you solve it without converting `x` to a string?",
            "Reverse only the second half of the digits until `reversed_half >= x`.",
            "Return `x == reversed_half or x == reversed_half // 10` (for odd digit counts)."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def isPalindrome(self, x: int) -> bool:\n"
            "        if x < 0 or (x % 10 == 0 and x != 0):\n"
            "            return False\n"
            "        rev = 0\n"
            "        while x > rev:\n"
            "            rev = rev * 10 + x % 10\n"
            "            x //= 10\n"
            "        return x == rev or x == rev // 10"
        ),
        solution_explanation="Reverse the lower half of the integer digits and compare with the remaining upper half in O(log10(x)) time and O(1) space.",
        optimal_time="O(log10(n))",
        optimal_space="O(1)",
        estimated_time="10 min",
        acceptance_rate=57.2
    ),
    make_problem(
        leetcode_id=125,
        company="Microsoft",
        slug="valid-palindrome",
        title="Valid Palindrome",
        difficulty="Easy",
        topics=["Two Pointers", "Strings"],
        description=(
            "A phrase is a **palindrome** if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.\n\n"
            "Given a string `s`, return `true` if it is a **palindrome**, or `false` otherwise."
        ),
        constraints=["1 <= s.length <= 2 * 10^5", "s consists only of printable ASCII characters."],
        examples=[
            {"input": "s = \"A man, a plan, a canal: Panama\"", "output": "true"},
            {"input": "s = \"race a car\"", "output": "false"}
        ],
        starter_code={
            "python": "class Solution:\n    def isPalindrome(self, s: str) -> bool:\n        return False\n",
            "cpp": "#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    bool isPalindrome(string s) {\n        return false;\n    }\n};",
            "java": "class Solution {\n    public boolean isPalindrome(String s) {\n        return false;\n    }\n}",
            "javascript": "var isPalindrome = function(s) {\n    return false;\n};"
        },
        test_cases=[
            {"input": "[\"A man, a plan, a canal: Panama\"]", "expected_output": "true", "is_hidden": False},
            {"input": "[\"race a car\"]", "expected_output": "false", "is_hidden": False},
            {"input": "[\" \"]", "expected_output": "true", "is_hidden": True}
        ],
        hints=[
            "Use two pointers `l` and `r` starting from opposite ends of `s`.",
            "Advance `l` forward while `not s[l].isalnum()`, and `r` backward while `not s[r].isalnum()`.",
            "Compare `s[l].lower()` and `s[r].lower()`.",
            "This achieves O(1) extra space without building a filtered string."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def isPalindrome(self, s: str) -> bool:\n"
            "        l, r = 0, len(s) - 1\n"
            "        while l < r:\n"
            "            while l < r and not s[l].isalnum():\n"
            "                l += 1\n"
            "            while l < r and not s[r].isalnum():\n"
            "                r -= 1\n"
            "            if s[l].lower() != s[r].lower():\n"
            "                return False\n"
            "            l += 1\n"
            "            r -= 1\n"
            "        return True"
        ),
        solution_explanation="Inward two-pointer scan skipping non-alphanumeric characters and comparing case-insensitively.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="15 min",
        acceptance_rate=48.5
    ),
    make_problem(
        leetcode_id=1108,
        company="Microsoft",
        slug="defanging-an-ip-address",
        title="Defanging an IP Address",
        difficulty="Easy",
        topics=["Strings"],
        description=(
            "Given a valid (IPv4) IP `address`, return a defanged version of that IP address.\n\n"
            "A *defanged IP address* replaces every period `\".\"` with `\"[.]\"`."
        ),
        constraints=["The given address is a valid IPv4 address."],
        examples=[
            {"input": "address = \"1.1.1.1\"", "output": "\"1[.]1[.]1[.]1\""},
            {"input": "address = \"255.100.50.0\"", "output": "\"255[.]100[.]50[.]0\""}
        ],
        starter_code={
            "python": "class Solution:\n    def defangIPaddr(self, address: str) -> str:\n        return \"\"\n",
            "cpp": "#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    string defangIPaddr(string address) {\n        return \"\";\n    }\n};",
            "java": "class Solution {\n    public String defangIPaddr(String address) {\n        return \"\";\n    }\n}",
            "javascript": "var defangIPaddr = function(address) {\n    return \"\";\n};"
        },
        test_cases=[
            {"input": "[\"1.1.1.1\"]", "expected_output": "1[.]1[.]1[.]1", "is_hidden": False},
            {"input": "[\"255.100.50.0\"]", "expected_output": "255[.]100[.]50[.]0", "is_hidden": False}
        ],
        hints=[
            "Iterate through characters or use string replacement.",
            "Replace every `.` character with `[.]`.",
            "In Python/JS/Java, avoid regex pitfalls where `.` matches any character if using `replaceAll`.",
            "Join or build with a character buffer in O(n) time."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def defangIPaddr(self, address: str) -> str:\n"
            "        return address.replace('.', '[.]')"
        ),
        solution_explanation="Single linear pass replacing each `.` with `[.]`.",
        optimal_time="O(n)",
        optimal_space="O(n)",
        estimated_time="5 min",
        acceptance_rate=89.1
    ),

    # ==================== MICROSOFT MEDIUM ====================
    make_problem(
        leetcode_id=1513,
        company="Microsoft",
        slug="number-of-substrings-with-only-1s",
        title="Number of Substrings With Only 1s",
        difficulty="Medium",
        topics=["Strings", "Math"],
        description=(
            "Given a binary string `s`, return the number of substrings with all characters `1`'s. Since the answer may be too large, return it modulo `10^9 + 7`."
        ),
        constraints=["1 <= s.length <= 10^5", "s[i] is either '0' or '1'."],
        examples=[
            {"input": "s = \"0110111\"", "output": "9", "explanation": "\"1\" (5 times), \"11\" (3 times), \"111\" (1 time). Total = 9."},
            {"input": "s = \"101\"", "output": "2"}
        ],
        starter_code={
            "python": "class Solution:\n    def numSub(self, s: str) -> int:\n        return 0\n",
            "cpp": "#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    int numSub(string s) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int numSub(String s) {\n        return 0;\n    }\n}",
            "javascript": "var numSub = function(s) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[\"0110111\"]", "expected_output": "9", "is_hidden": False},
            {"input": "[\"101\"]", "expected_output": "2", "is_hidden": False},
            {"input": "[\"111111\"]", "expected_output": "21", "is_hidden": True}
        ],
        hints=[
            "Every consecutive run of `k` `'1'`s contributes `1 + 2 + ... + k = k * (k + 1) // 2` substrings.",
            "Equivalently, maintain a running streak `cnt` of `'1'`s.",
            "When `ch == '1'`, increment `cnt` and add `cnt` to `ans` (modulo `10**9 + 7`).",
            "When `ch == '0'`, reset `cnt = 0`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def numSub(self, s: str) -> int:\n"
            "        MOD = 10**9 + 7\n"
            "        ans = 0\n"
            "        streak = 0\n"
            "        for ch in s:\n"
            "            if ch == '1':\n"
            "                streak += 1\n"
            "                ans = (ans + streak) % MOD\n"
            "            else:\n"
            "                streak = 0\n"
            "        return ans"
        ),
        solution_explanation="Accumulate consecutive `'1'` streak length at each index and sum modulo `10^9 + 7`.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="15 min",
        acceptance_rate=46.8
    ),
    make_problem(
        leetcode_id=31,
        company="Microsoft",
        slug="next-permutation",
        title="Next Permutation",
        difficulty="Medium",
        topics=["Arrays", "Two Pointers"],
        description=(
            "A **permutation** of an array of integers is an arrangement of its members into a sequence or linear order.\n\n"
            "The **next permutation** of an array of integers is the next lexicographically greater permutation of its integer. If such arrangement is not possible, the array must be rearranged as the lowest possible order (i.e., sorted in ascending order).\n\n"
            "The replacement must be **in place** and use only constant extra memory."
        ),
        constraints=["1 <= nums.length <= 100", "0 <= nums[i] <= 100"],
        examples=[
            {"input": "nums = [1,2,3]", "output": "[1,3,2]"},
            {"input": "nums = [3,2,1]", "output": "[1,2,3]"}
        ],
        starter_code={
            "python": "class Solution:\n    def nextPermutation(self, nums: list[int]) -> None:\n        # Do not return anything, modify nums in-place instead.\n        pass\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    void nextPermutation(vector<int>& nums) {\n    }\n};",
            "java": "class Solution {\n    public void nextPermutation(int[] nums) {\n    }\n}",
            "javascript": "var nextPermutation = function(nums) {\n};"
        },
        test_cases=[
            {"input": "[[1, 2, 3]]", "expected_output": "[1, 3, 2]", "is_hidden": False},
            {"input": "[[3, 2, 1]]", "expected_output": "[1, 2, 3]", "is_hidden": False},
            {"input": "[[1, 1, 5]]", "expected_output": "[1, 5, 1]", "is_hidden": True}
        ],
        hints=[
            "Scan from right to left to find the first pivot index `i` where `nums[i] < nums[i + 1]`.",
            "If no such pivot exists, the entire array is descending — just reverse it.",
            "Otherwise, find the rightmost index `j > i` with `nums[j] > nums[i]` and swap `nums[i]` and `nums[j]`.",
            "Finally, reverse the suffix `nums[i + 1:]` so it becomes ascending (smallest suffix)."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def nextPermutation(self, nums: list[int]) -> None:\n"
            "        i = len(nums) - 2\n"
            "        while i >= 0 and nums[i] >= nums[i + 1]:\n"
            "            i -= 1\n"
            "        if i >= 0:\n"
            "            j = len(nums) - 1\n"
            "            while nums[j] <= nums[i]:\n"
            "                j -= 1\n"
            "            nums[i], nums[j] = nums[j], nums[i]\n"
            "        l, r = i + 1, len(nums) - 1\n"
            "        while l < r:\n"
            "            nums[l], nums[r] = nums[r], nums[l]\n"
            "            l += 1\n"
            "            r -= 1"
        ),
        solution_explanation="Find rightmost ascent pivot, swap with smallest larger element on the right, and reverse the descending suffix.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="20 min",
        acceptance_rate=40.8
    ),
    make_problem(
        leetcode_id=142,
        company="Microsoft",
        slug="linked-list-cycle-ii",
        title="Linked List Cycle II",
        difficulty="Medium",
        topics=["Linked Lists", "Two Pointers", "Hash Table"],
        description=(
            "Given the `head` of a linked list, return the node where the cycle begins. If there is no cycle, return `null`.\n\n"
            "There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the `next` pointer.\n\n"
            "**Do not modify** the linked list."
        ),
        constraints=["The number of the nodes in the list is in the range [0, 10^4].", "-10^5 <= Node.val <= 10^5", "pos is -1 or a valid index in the linked-list."],
        examples=[
            {"input": "head = [3,2,0,-4], pos = 1", "output": "tail connects to node index 1"},
            {"input": "head = [1], pos = -1", "output": "no cycle"}
        ],
        starter_code={
            "python": "class Solution:\n    def detectCycle(self, head):\n        return None\n",
            "cpp": "class Solution {\npublic:\n    ListNode *detectCycle(ListNode *head) {\n        return nullptr;\n    }\n};",
            "java": "public class Solution {\n    public ListNode detectCycle(ListNode head) {\n        return null;\n    }\n}",
            "javascript": "var detectCycle = function(head) {\n    return null;\n};"
        },
        test_cases=[
            {"input": "[[3, 2, 0, -4], 1]", "expected_output": "1", "is_hidden": False},
            {"input": "[[1, 2], 0]", "expected_output": "0", "is_hidden": False},
            {"input": "[[1], -1]", "expected_output": "-1", "is_hidden": True}
        ],
        hints=[
            "Phase 1: Use Floyd's slow & fast pointers (`slow` moves 1 step, `fast` moves 2 steps) to detect a cycle.",
            "If `fast` or `fast.next` becomes `None`, there is no cycle — return `None`.",
            "Phase 2: Reset one pointer to `head` while keeping the other at the meeting point.",
            "Move both 1 step at a time; the node where they meet is the cycle entry!"
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def detectCycle(self, head):\n"
            "        slow = fast = head\n"
            "        while fast and fast.next:\n"
            "            slow = slow.next\n"
            "            fast = fast.next.next\n"
            "            if slow is fast:\n"
            "                ptr = head\n"
            "                while ptr is not slow:\n"
            "                    ptr = ptr.next\n"
            "                    slow = slow.next\n"
            "                return ptr\n"
            "        return None"
        ),
        solution_explanation="Floyd's tortoise-and-hare finds the meeting point, then resetting one pointer to `head` converges at the cycle start in O(n) time and O(1) space.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="20 min",
        acceptance_rate=52.5
    ),
    make_problem(
        leetcode_id=191,
        company="Microsoft",
        slug="number-of-1-bits",
        title="Number of 1 Bits",
        difficulty="Medium",
        topics=["Bit Manipulation"],
        description=(
            "Given a positive integer `n`, write a function that returns the number of **set bits** in its binary representation (also known as the **Hamming weight**)."
        ),
        constraints=["1 <= n <= 2^31 - 1"],
        examples=[
            {"input": "n = 11", "output": "3", "explanation": "Binary 1011 has three set bits."},
            {"input": "n = 128", "output": "1", "explanation": "Binary 10000000 has one set bit."}
        ],
        starter_code={
            "python": "class Solution:\n    def hammingWeight(self, n: int) -> int:\n        return 0\n",
            "cpp": "class Solution {\npublic:\n    int hammingWeight(int n) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int hammingWeight(int n) {\n        return 0;\n    }\n}",
            "javascript": "var hammingWeight = function(n) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[11]", "expected_output": "3", "is_hidden": False},
            {"input": "[128]", "expected_output": "1", "is_hidden": False},
            {"input": "[2147483645]", "expected_output": "30", "is_hidden": True}
        ],
        hints=[
            "You can shift right `n >>= 1` and check `n & 1`.",
            "Even faster: Brian Kernighan's trick `n &= (n - 1)` clears the lowest set bit in one operation.",
            "Count how many times `n &= (n - 1)` runs until `n == 0`.",
            "This runs in O(number of set bits) time."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def hammingWeight(self, n: int) -> int:\n"
            "        cnt = 0\n"
            "        while n:\n"
            "            n &= n - 1\n"
            "            cnt += 1\n"
            "        return cnt"
        ),
        solution_explanation="Brian Kernighan's bit trick `n &= n - 1` drops the lowest set bit on each iteration.",
        optimal_time="O(k)",
        optimal_space="O(1)",
        estimated_time="10 min",
        acceptance_rate=72.0
    ),
    make_problem(
        leetcode_id=92,
        company="Microsoft",
        slug="reverse-linked-list-ii",
        title="Reverse Linked List II",
        difficulty="Medium",
        topics=["Linked Lists"],
        description=(
            "Given the `head` of a singly linked list and two integers `left` and `right` where `left <= right`, reverse the nodes of the list from position `left` to position `right`, and return *the reversed list*."
        ),
        constraints=["The number of nodes in the list is n.", "1 <= n <= 500", "-500 <= Node.val <= 500", "1 <= left <= right <= n"],
        examples=[
            {"input": "head = [1,2,3,4,5], left = 2, right = 4", "output": "[1,4,3,2,5]"},
            {"input": "head = [5], left = 1, right = 1", "output": "[5]"}
        ],
        starter_code={
            "python": "class Solution:\n    def reverseBetween(self, head, left: int, right: int):\n        return None\n",
            "cpp": "class Solution {\npublic:\n    ListNode* reverseBetween(ListNode* head, int left, int right) {\n        return nullptr;\n    }\n};",
            "java": "class Solution {\n    public ListNode reverseBetween(ListNode head, int left, int right) {\n        return null;\n    }\n}",
            "javascript": "var reverseBetween = function(head, left, right) {\n    return null;\n};"
        },
        test_cases=[
            {"input": "[[1, 2, 3, 4, 5], 2, 4]", "expected_output": "[1, 4, 3, 2, 5]", "is_hidden": False},
            {"input": "[[5], 1, 1]", "expected_output": "[5]", "is_hidden": False},
            {"input": "[[3, 5], 1, 2]", "expected_output": "[5, 3]", "is_hidden": True}
        ],
        hints=[
            "Use a `dummy` node pointing to `head` so reversing from `left == 1` has no special case.",
            "Advance `prev` `left - 1` steps so `prev.next` is the start of the sublist to reverse (`curr`).",
            "Perform `right - left` head-insertion steps: pull `nxt = curr.next` out and splice it right after `prev`.",
            "Return `dummy.next`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def reverseBetween(self, head, left: int, right: int):\n"
            "        dummy = ListNode(0, head)\n"
            "        prev = dummy\n"
            "        for _ in range(left - 1):\n"
            "            prev = prev.next\n"
            "        curr = prev.next\n"
            "        for _ in range(right - left):\n"
            "            nxt = curr.next\n"
            "            curr.next = nxt.next\n"
            "            nxt.next = prev.next\n"
            "            prev.next = nxt\n"
            "        return dummy.next"
        ),
        solution_explanation="Single-pass in-place sublist reversal using a dummy node and `right - left` front-splicing operations.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="20 min",
        acceptance_rate=48.1
    ),
    make_problem(
        leetcode_id=22,
        company="Microsoft",
        slug="generate-parentheses",
        title="Generate Parentheses",
        difficulty="Medium",
        topics=["Strings", "Backtracking", "Dynamic Programming"],
        description="Given `n` pairs of parentheses, write a function to *generate all combinations of well-formed parentheses*.",
        constraints=["1 <= n <= 8"],
        examples=[
            {"input": "n = 3", "output": "[\"((()))\",\"(()())\",\"(())()\",\"()(())\",\"()()()\"]"},
            {"input": "n = 1", "output": "[\"()\"]"}
        ],
        starter_code={
            "python": "class Solution:\n    def generateParenthesis(self, n: int) -> list[str]:\n        return []\n",
            "cpp": "#include <vector>\n#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    vector<string> generateParenthesis(int n) {\n        return {};\n    }\n};",
            "java": "import java.util.*;\nclass Solution {\n    public List<String> generateParenthesis(int n) {\n        return new ArrayList<>();\n    }\n}",
            "javascript": "var generateParenthesis = function(n) {\n    return [];\n};"
        },
        test_cases=[
            {"input": "[3]", "expected_output": "[\"((()))\", \"(()())\", \"(())()\", \"()(())\", \"()()()\"]", "is_hidden": False},
            {"input": "[1]", "expected_output": "[\"()\"]", "is_hidden": False},
            {"input": "[2]", "expected_output": "[\"(())\", \"()()\"]", "is_hidden": True}
        ],
        hints=[
            "Track counts of `open_used` and `close_used` in backtracking.",
            "You can append `'('` whenever `open_used < n`.",
            "You can append `')'` whenever `close_used < open_used`.",
            "When `len(curr) == 2 * n`, record the valid combination."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def generateParenthesis(self, n: int) -> list[str]:\n"
            "        res = []\n"
            "        def bt(path, op, cl):\n"
            "            if len(path) == 2 * n:\n"
            "                res.append(''.join(path))\n"
            "                return\n"
            "            if op < n:\n"
            "                path.append('(')\n"
            "                bt(path, op + 1, cl)\n"
            "                path.pop()\n"
            "            if cl < op:\n"
            "                path.append(')')\n"
            "                bt(path, op, cl + 1)\n"
            "                path.pop()\n"
            "        bt([], 0, 0)\n"
            "        return res"
        ),
        solution_explanation="Backtracking constrained by `open < n` and `close < open` generates only valid Catalan sequences.",
        optimal_time="O(4^n / sqrt(n))",
        optimal_space="O(n)",
        estimated_time="20 min",
        acceptance_rate=75.3
    ),
    make_problem(
        leetcode_id=3713,
        company="Microsoft",
        slug="longest-balanced-substring-i",
        title="Longest Balanced Substring I",
        difficulty="Medium",
        topics=["Strings", "Hash Table", "Counting"],
        description=(
            "You are given a string `s` consisting of lowercase English letters.\n\n"
            "A **substring** of `s` is called **balanced** if all **distinct** characters in the substring appear the **same** number of times.\n\n"
            "Return the **length** of the **longest balanced substring** of `s`."
        ),
        constraints=["1 <= s.length <= 1000", "s consists of lowercase English letters."],
        examples=[
            {"input": "s = \"abbac\"", "output": "4", "explanation": "The longest balanced substring is \"abba\" because 'a' and 'b' each appear 2 times."},
            {"input": "s = \"zzabccy\"", "output": "4", "explanation": "The substring \"zabc\" has 4 distinct characters each appearing 1 time."}
        ],
        starter_code={
            "python": "class Solution:\n    def longestBalanced(self, s: str) -> int:\n        return 0\n",
            "cpp": "#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    int longestBalanced(string s) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int longestBalanced(String s) {\n        return 0;\n    }\n}",
            "javascript": "var longestBalanced = function(s) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[\"abbac\"]", "expected_output": "4", "is_hidden": False},
            {"input": "[\"zzabccy\"]", "expected_output": "4", "is_hidden": False},
            {"input": "[\"aba\"]", "expected_output": "2", "is_hidden": True}
        ],
        hints=[
            "Because `s.length <= 1000`, an O(n^2) enumeration over all substrings `(i, j)` runs well within time limits.",
            "Fix start index `i` and expand `j` from `i` to `n - 1` while updating a 26-element frequency array.",
            "Track `distinct_kinds` and `max_freq` incrementally as you advance `j`.",
            "All distinct characters have equal frequency iff `max_freq * distinct_kinds == j - i + 1`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def longestBalanced(self, s: str) -> int:\n"
            "        n = len(s)\n"
            "        best = 0\n"
            "        for i in range(n):\n"
            "            freq = [0] * 26\n"
            "            kinds = 0\n"
            "            max_f = 0\n"
            "            for j in range(i, n):\n"
            "                idx = ord(s[j]) - 97\n"
            "                if freq[idx] == 0:\n"
            "                    kinds += 1\n"
            "                freq[idx] += 1\n"
            "                if freq[idx] > max_f:\n"
            "                    max_f = freq[idx]\n"
            "                length = j - i + 1\n"
            "                if max_f * kinds == length and length > best:\n"
            "                    best = length\n"
            "        return best"
        ),
        solution_explanation="Enumerate substrings `(i, j)` while checking in O(1) whether `max_freq * distinct_chars == substring_length`.",
        optimal_time="O(n^2)",
        optimal_space="O(1)",
        estimated_time="20 min",
        acceptance_rate=44.5
    ),
    make_problem(
        leetcode_id=946,
        company="Microsoft",
        slug="validate-stack-sequences",
        title="Validate Stack Sequences",
        difficulty="Medium",
        topics=["Arrays", "Stack"],
        description=(
            "Given two integer arrays `pushed` and `popped` each with distinct values, return `true` if this could have been the result of a sequence of push and pop operations on an initially empty stack, or `false` otherwise."
        ),
        constraints=["1 <= pushed.length <= 1000", "0 <= pushed[i] <= 1000", "All the elements of pushed are unique.", "popped.length == pushed.length", "popped is a permutation of pushed."],
        examples=[
            {"input": "pushed = [1,2,3,4,5], popped = [4,5,3,2,1]", "output": "true"},
            {"input": "pushed = [1,2,3,4,5], popped = [4,3,5,1,2]", "output": "false"}
        ],
        starter_code={
            "python": "class Solution:\n    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:\n        return False\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    bool validateStackSequences(vector<int>& pushed, vector<int>& popped) {\n        return false;\n    }\n};",
            "java": "class Solution {\n    public boolean validateStackSequences(int[] pushed, int[] popped) {\n        return false;\n    }\n}",
            "javascript": "var validateStackSequences = function(pushed, popped) {\n    return false;\n};"
        },
        test_cases=[
            {"input": "[[1, 2, 3, 4, 5], [4, 5, 3, 2, 1]]", "expected_output": "true", "is_hidden": False},
            {"input": "[[1, 2, 3, 4, 5], [4, 3, 5, 1, 2]]", "expected_output": "false", "is_hidden": False},
            {"input": "[[1, 0], [1, 0]]", "expected_output": "true", "is_hidden": True}
        ],
        hints=[
            "Since all values are unique, there is never ambiguity about when to pop.",
            "Simulate pushing elements from `pushed` one at a time onto a stack.",
            "After each push, greedily pop from the stack while `stack[-1] == popped[j]` and advance `j`.",
            "Return `len(stack) == 0` (or `j == len(popped)`) at the end."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:\n"
            "        stack = []\n"
            "        j = 0\n"
            "        for x in pushed:\n"
            "            stack.append(x)\n"
            "            while stack and stack[-1] == popped[j]:\n"
            "                stack.pop()\n"
            "                j += 1\n"
            "        return not stack"
        ),
        solution_explanation="Simulate push operations and greedily pop whenever the stack top matches the next value in `popped`.",
        optimal_time="O(n)",
        optimal_space="O(n)",
        estimated_time="15 min",
        acceptance_rate=69.5
    ),
    make_problem(
        leetcode_id=767,
        company="Microsoft",
        slug="reorganize-string",
        title="Reorganize String",
        difficulty="Medium",
        topics=["Strings", "Heap", "Greedy", "Hash Table"],
        description=(
            "Given a string `s`, rearrange the characters of `s` so that any two adjacent characters are not the same.\n\n"
            "Return *any possible rearrangement of `s` or return `\"\"` if not possible*."
        ),
        constraints=["1 <= s.length <= 500", "s consists of lowercase English letters."],
        examples=[
            {"input": "s = \"aab\"", "output": "\"aba\""},
            {"input": "s = \"aaab\"", "output": "\"\""}
        ],
        starter_code={
            "python": "class Solution:\n    def reorganizeString(self, s: str) -> str:\n        return \"\"\n",
            "cpp": "#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    string reorganizeString(string s) {\n        return \"\";\n    }\n};",
            "java": "class Solution {\n    public String reorganizeString(String s) {\n        return \"\";\n    }\n}",
            "javascript": "var reorganizeString = function(s) {\n    return \"\";\n};"
        },
        test_cases=[
            {"input": "[\"aab\"]", "expected_output": "aba", "is_hidden": False},
            {"input": "[\"aaab\"]", "expected_output": "", "is_hidden": False},
            {"input": "[\"vvvlo\"]", "expected_output": "vlvov", "is_hidden": True}
        ],
        hints=[
            "If any character appears more than `(len(s) + 1) // 2` times, it's impossible — return `\"\"`.",
            "Otherwise, place the most frequent character at even indices `0, 2, 4, ...` first, then fill remaining characters into remaining even/odd indices.",
            "Alternatively, use a Max-Heap of `(-count, char)`, popping the top character and holding the previously placed character for one turn.",
            "Both approaches run in O(n) / O(n log 26) time."
        ],
        solution_code_py=(
            "from collections import Counter\n"
            "class Solution:\n"
            "    def reorganizeString(self, s: str) -> str:\n"
            "        counts = Counter(s)\n"
            "        max_ch, max_cnt = counts.most_common(1)[0]\n"
            "        if max_cnt > (len(s) + 1) // 2:\n"
            "            return \"\"\n"
            "        res = [''] * len(s)\n"
            "        idx = 0\n"
            "        for ch, cnt in [(max_ch, max_cnt)] + [(c, k) for c, k in counts.items() if c != max_ch]:\n"
            "            for _ in range(cnt):\n"
            "                if idx >= len(s):\n"
            "                    idx = 1\n"
            "                res[idx] = ch\n"
            "                idx += 2\n"
            "        return ''.join(res)"
        ),
        solution_explanation="Check feasibility (`max_freq <= (n + 1) // 2`) then interleave characters starting with the most frequent at even indices.",
        optimal_time="O(n)",
        optimal_space="O(n)",
        estimated_time="20 min",
        acceptance_rate=55.1
    ),

    # ==================== MICROSOFT HARD ====================
    make_problem(
        leetcode_id=2407,
        company="Microsoft",
        slug="longest-increasing-subsequence-ii",
        title="Longest Increasing Subsequence II",
        difficulty="Hard",
        topics=["Arrays", "Dynamic Programming", "Segment Tree"],
        description=(
            "You are given an integer array `nums` and an integer `k`.\n\n"
            "Find the longest subsequence of `nums` that meets the following requirements:\n"
            "- The subsequence is **strictly increasing** and\n"
            "- The difference between adjacent elements in the subsequence is **at most** `k`.\n\n"
            "Return the length of the **longest subsequence** that meets the requirements."
        ),
        constraints=["1 <= nums.length <= 10^5", "1 <= nums[i], k <= 10^5"],
        examples=[
            {"input": "nums = [4,2,1,4,3,4,5,8,15], k = 3", "output": "5", "explanation": "The longest subsequence is [1,3,4,5,8] of length 5."},
            {"input": "nums = [7,4,5,1,8,12,4,7], k = 5", "output": "4", "explanation": "The longest subsequence is [4,5,8,12]."}
        ],
        starter_code={
            "python": "class Solution:\n    def lengthOfLIS(self, nums: list[int], k: int) -> int:\n        return 0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int lengthOfLIS(vector<int>& nums, int k) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int lengthOfLIS(int[] nums, int k) {\n        return 0;\n    }\n}",
            "javascript": "var lengthOfLIS = function(nums, k) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[[4, 2, 1, 4, 3, 4, 5, 8, 15], 3]", "expected_output": "5", "is_hidden": False},
            {"input": "[[7, 4, 5, 1, 8, 12, 4, 7], 5]", "expected_output": "4", "is_hidden": False},
            {"input": "[[1, 5], 1]", "expected_output": "1", "is_hidden": True}
        ],
        hints=[
            "Let `dp[v]` be the longest valid subsequence ending at value `v`.",
            "For each `x` in `nums`, we need `best_prev = max(dp[v] for v in [max(1, x - k), x - 1])` and update `dp[x] = max(dp[x], best_prev + 1)`.",
            "An O(n^2) DP will TLE because `n <= 10^5`. Notice `nums[i]` is also bounded by `10^5`!",
            "Use an iterative Range-Max Segment Tree over the value domain `[0, max(nums)]` for O(log M) range queries and point updates."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def lengthOfLIS(self, nums: list[int], k: int) -> int:\n"
            "        mx = max(nums) + 1\n"
            "        tree = [0] * (2 * mx)\n"
            "        def query(l, r):\n"
            "            res = 0\n"
            "            l += mx\n"
            "            r += mx\n"
            "            while l <= r:\n"
            "                if l & 1:\n"
            "                    if tree[l] > res: res = tree[l]\n"
            "                    l += 1\n"
            "                if not (r & 1):\n"
            "                    if tree[r] > res: res = tree[r]\n"
            "                    r -= 1\n"
            "                l >>= 1\n"
            "                r >>= 1\n"
            "            return res\n"
            "        def update(pos, val):\n"
            "            pos += mx\n"
            "            if val <= tree[pos]:\n"
            "                return\n"
            "            tree[pos] = val\n"
            "            while pos > 1:\n"
            "                pos >>= 1\n"
            "                nv = max(tree[2 * pos], tree[2 * pos + 1])\n"
            "                if nv == tree[pos]:\n"
            "                    break\n"
            "                tree[pos] = nv\n"
            "        ans = 0\n"
            "        for x in nums:\n"
            "            best_prev = query(max(0, x - k), x - 1) if x > 0 else 0\n"
            "            cur = best_prev + 1\n"
            "            update(x, cur)\n"
            "            if cur > ans:\n"
            "                ans = cur\n"
            "        return ans"
        ),
        solution_explanation="Value-indexed iterative max Segment Tree answers `[x - k, x - 1]` DP transitions in O(n log M) time.",
        optimal_time="O(n log M)",
        optimal_space="O(M)",
        estimated_time="40 min",
        acceptance_rate=24.3
    ),
]
