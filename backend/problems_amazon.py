from .problem_builder import make_problem

AMAZON_PROBLEMS = [
    # ==================== AMAZON EASY ====================
    make_problem(
        leetcode_id=26,
        company="Amazon",
        slug="remove-duplicates-from-sorted-array",
        title="Remove Duplicates from Sorted Array",
        difficulty="Easy",
        topics=["Arrays", "Two Pointers"],
        description=(
            "Given an integer array `nums` sorted in **non-decreasing order**, remove the duplicates **in-place** such that each unique element appears only **once**. The **relative order** of the elements should be kept the same. Then return the number of unique elements in `nums`.\n\n"
            "Consider the number of unique elements of `nums` to be `k`, to get accepted, you need to do the following things:\n"
            "- Change the array `nums` such that the first `k` elements of `nums` contain the unique elements in the order they were present in `nums` initially.\n"
            "- Return `k`."
        ),
        constraints=["1 <= nums.length <= 3 * 10^4", "-100 <= nums[i] <= 100", "nums is sorted in non-decreasing order."],
        examples=[
            {"input": "nums = [1,1,2]", "output": "2, nums = [1,2,_]", "explanation": "Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively."},
            {"input": "nums = [0,0,1,1,1,2,2,3,3,4]", "output": "5, nums = [0,1,2,3,4,_,_,_,_,_]", "explanation": "Your function should return k = 5, with the first five elements being 0, 1, 2, 3, and 4."}
        ],
        starter_code={
            "python": "class Solution:\n    def removeDuplicates(self, nums: list[int]) -> int:\n        # Write your code here\n        return 0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int removeDuplicates(vector<int>& nums) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int removeDuplicates(int[] nums) {\n        return 0;\n    }\n}",
            "javascript": "var removeDuplicates = function(nums) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[[1, 1, 2]]", "expected_output": "[1, 2]", "is_hidden": False},
            {"input": "[[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]]", "expected_output": "[0, 1, 2, 3, 4]", "is_hidden": False},
            {"input": "[[1]]", "expected_output": "[1]", "is_hidden": True}
        ],
        hints=[
            "Since the array is already sorted, duplicate elements are always adjacent.",
            "Use two pointers: a slow pointer `insert_pos` for unique elements and a fast pointer `i` scanning the array.",
            "Whenever `nums[i] != nums[insert_pos - 1]`, write `nums[i]` to `nums[insert_pos]` and increment `insert_pos`.",
            "Start both pointers at index 1 if `nums` is non-empty, and return `insert_pos` at the end."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def removeDuplicates(self, nums: list[int]) -> int:\n"
            "        if not nums:\n"
            "            return 0\n"
            "        k = 1\n"
            "        for i in range(1, len(nums)):\n"
            "            if nums[i] != nums[k - 1]:\n"
            "                nums[k] = nums[i]\n"
            "                k += 1\n"
            "        return k"
        ),
        solution_explanation="Maintain a slow write pointer `k` for unique elements while scanning with a fast pointer in O(n) time and O(1) space.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="15 min",
        acceptance_rate=56.4
    ),
    make_problem(
        leetcode_id=88,
        company="Amazon",
        slug="merge-sorted-array",
        title="Merge Sorted Array",
        difficulty="Easy",
        topics=["Arrays", "Two Pointers", "Sorting"],
        description=(
            "You are given two integer arrays `nums1` and `nums2`, sorted in **non-decreasing order**, and two integers `m` and `n`, representing the number of elements in `nums1` and `nums2` respectively.\n\n"
            "Merge `nums1` and `nums2` into a single array sorted in **non-decreasing order**.\n\n"
            "The final sorted array should not be returned by the function, but instead be **stored inside the array `nums1`**. To accommodate this, `nums1` has a length of `m + n`, where the first `m` elements denote the elements that should be merged, and the last `n` elements are set to `0` and should be ignored."
        ),
        constraints=["nums1.length == m + n", "nums2.length == n", "0 <= m, n <= 200", "-10^9 <= nums1[i], nums2[j] <= 10^9"],
        examples=[
            {"input": "nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3", "output": "[1,2,2,3,5,6]", "explanation": "The arrays we are merging are [1,2,3] and [2,5,6]."},
            {"input": "nums1 = [1], m = 1, nums2 = [], n = 0", "output": "[1]", "explanation": "Merging [1] and [] gives [1]."}
        ],
        starter_code={
            "python": "class Solution:\n    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:\n        # Modify nums1 in-place instead.\n        pass\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {\n    }\n};",
            "java": "class Solution {\n    public void merge(int[] nums1, int m, int[] nums2, int n) {\n    }\n}",
            "javascript": "var merge = function(nums1, m, nums2, n) {\n};"
        },
        test_cases=[
            {"input": "[[1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3]", "expected_output": "[1, 2, 2, 3, 5, 6]", "is_hidden": False},
            {"input": "[[1], 1, [], 0]", "expected_output": "[1]", "is_hidden": False},
            {"input": "[[0], 0, [1], 1]", "expected_output": "[1]", "is_hidden": True}
        ],
        hints=[
            "Filling `nums1` from the front overwrites elements you still need. What happens if you fill from the back?",
            "Use three pointers: `p1 = m - 1`, `p2 = n - 1`, and `write = m + n - 1`.",
            "Compare `nums1[p1]` and `nums2[p2]`, placing the larger value at `nums1[write]`.",
            "If `nums2` still has leftover elements when `p1 < 0`, copy the remaining `nums2` prefix into `nums1`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:\n"
            "        p1, p2, write = m - 1, n - 1, m + n - 1\n"
            "        while p2 >= 0:\n"
            "            if p1 >= 0 and nums1[p1] > nums2[p2]:\n"
            "                nums1[write] = nums1[p1]\n"
            "                p1 -= 1\n"
            "            else:\n"
            "                nums1[write] = nums2[p2]\n"
            "                p2 -= 1\n"
            "            write -= 1"
        ),
        solution_explanation="Merge from the end of `nums1` backwards using three pointers so no unmerged elements in `nums1` are overwritten.",
        optimal_time="O(m + n)",
        optimal_space="O(1)",
        estimated_time="15 min",
        acceptance_rate=50.5
    ),
    make_problem(
        leetcode_id=118,
        company="Amazon",
        slug="pascals-triangle",
        title="Pascal's Triangle",
        difficulty="Easy",
        topics=["Arrays", "Dynamic Programming"],
        description=(
            "Given an integer `numRows`, return the first `numRows` of **Pascal's triangle**.\n\n"
            "In **Pascal's triangle**, each number is the sum of the two numbers directly above it."
        ),
        constraints=["1 <= numRows <= 30"],
        examples=[
            {"input": "numRows = 5", "output": "[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]", "explanation": "Each interior value equals the sum of the two elements above it."},
            {"input": "numRows = 1", "output": "[[1]]"}
        ],
        starter_code={
            "python": "class Solution:\n    def generate(self, numRows: int) -> list[list[int]]:\n        return []\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    vector<vector<int>> generate(int numRows) {\n        return {};\n    }\n};",
            "java": "import java.util.*;\nclass Solution {\n    public List<List<Integer>> generate(int numRows) {\n        return new ArrayList<>();\n    }\n}",
            "javascript": "var generate = function(numRows) {\n    return [];\n};"
        },
        test_cases=[
            {"input": "[5]", "expected_output": "[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]", "is_hidden": False},
            {"input": "[1]", "expected_output": "[[1]]", "is_hidden": False},
            {"input": "[3]", "expected_output": "[[1], [1, 1], [1, 2, 1]]", "is_hidden": True}
        ],
        hints=[
            "Every row starts and ends with `1`.",
            "Row `i` has length `i + 1` (0-indexed).",
            "For `0 < j < i`, `row[j] = prev_row[j - 1] + prev_row[j]`.",
            "Build each row sequentially from the previous row."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def generate(self, numRows: int) -> list[list[int]]:\n"
            "        res = []\n"
            "        for i in range(numRows):\n"
            "            row = [1] * (i + 1)\n"
            "            for j in range(1, i):\n"
            "                row[j] = res[i - 1][j - 1] + res[i - 1][j]\n"
            "            res.append(row)\n"
            "        return res"
        ),
        solution_explanation="Construct each row of size `i + 1` initialized to `1` and compute interior elements from the previous row.",
        optimal_time="O(numRows^2)",
        optimal_space="O(1) extra",
        estimated_time="15 min",
        acceptance_rate=74.8
    ),
    make_problem(
        leetcode_id=268,
        company="Amazon",
        slug="missing-number",
        title="Missing Number",
        difficulty="Easy",
        topics=["Arrays", "Bit Manipulation", "Math"],
        description=(
            "Given an array `nums` containing `n` distinct numbers in the range `[0, n]`, return the only number in the range that is missing from the array."
        ),
        constraints=["n == nums.length", "1 <= n <= 10^4", "0 <= nums[i] <= n", "All the numbers of nums are unique."],
        examples=[
            {"input": "nums = [3,0,1]", "output": "2", "explanation": "n = 3 since there are 3 numbers, so all numbers are in [0,3]. 2 is missing."},
            {"input": "nums = [0,1]", "output": "2", "explanation": "n = 2, so 2 is missing."}
        ],
        starter_code={
            "python": "class Solution:\n    def missingNumber(self, nums: list[int]) -> int:\n        return -1\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int missingNumber(vector<int>& nums) {\n        return -1;\n    }\n};",
            "java": "class Solution {\n    public int missingNumber(int[] nums) {\n        return -1;\n    }\n}",
            "javascript": "var missingNumber = function(nums) {\n    return -1;\n};"
        },
        test_cases=[
            {"input": "[[3, 0, 1]]", "expected_output": "2", "is_hidden": False},
            {"input": "[[0, 1]]", "expected_output": "2", "is_hidden": False},
            {"input": "[[9, 6, 4, 2, 3, 5, 7, 0, 1]]", "expected_output": "8", "is_hidden": True}
        ],
        hints=[
            "Can you find the missing number without sorting or using an O(n) hash set?",
            "Use Gauss's sum formula `n * (n + 1) // 2` minus `sum(nums)`, or use XOR.",
            "With XOR, `x ^ x == 0` and `x ^ 0 == x`, so XORing all indices `0..n` with all elements cancels every present number.",
            "XOR avoids integer overflow in fixed-width integer languages."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def missingNumber(self, nums: list[int]) -> int:\n"
            "        n = len(nums)\n"
            "        return n * (n + 1) // 2 - sum(nums)"
        ),
        solution_explanation="Compute the expected arithmetic sum `n*(n+1)//2` and subtract the actual array sum (or XOR all indices and values).",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="10 min",
        acceptance_rate=67.5
    ),
    make_problem(
        leetcode_id=21,
        company="Amazon",
        slug="merge-two-sorted-lists",
        title="Merge Two Sorted Lists",
        difficulty="Easy",
        topics=["Linked Lists", "Recursion"],
        description=(
            "You are given the heads of two sorted linked lists `list1` and `list2`.\n\n"
            "Merge the two lists into one **sorted** list. The list should be made by splicing together the nodes of the first two lists.\n\n"
            "Return the head of the merged linked list."
        ),
        constraints=["The number of nodes in both lists is in the range [0, 50].", "-100 <= Node.val <= 100", "Both list1 and list2 are sorted in non-decreasing order."],
        examples=[
            {"input": "list1 = [1,2,4], list2 = [1,3,4]", "output": "[1,1,2,3,4,4]"},
            {"input": "list1 = [], list2 = []", "output": "[]"}
        ],
        starter_code={
            "python": "# class ListNode:\n#     def __init__(self, val=0, next=None):\n#         self.val = val\n#         self.next = next\nclass Solution:\n    def mergeTwoLists(self, list1, list2):\n        return None\n",
            "cpp": "class Solution {\npublic:\n    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {\n        return nullptr;\n    }\n};",
            "java": "class Solution {\n    public ListNode mergeTwoLists(ListNode list1, ListNode list2) {\n        return null;\n    }\n}",
            "javascript": "var mergeTwoLists = function(list1, list2) {\n    return null;\n};"
        },
        test_cases=[
            {"input": "[[1, 2, 4], [1, 3, 4]]", "expected_output": "[1, 1, 2, 3, 4, 4]", "is_hidden": False},
            {"input": "[[], []]", "expected_output": "[]", "is_hidden": False},
            {"input": "[[], [0]]", "expected_output": "[0]", "is_hidden": True}
        ],
        hints=[
            "Use a dummy sentinel node so you don't need special-case logic for the head.",
            "Maintain a `tail` pointer initialized to `dummy`. Advance whichever of `list1` or `list2` has the smaller value.",
            "Once one list becomes `None`, attach the remainder of the other list directly to `tail.next`.",
            "Return `dummy.next`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def mergeTwoLists(self, list1, list2):\n"
            "        dummy = ListNode()\n"
            "        tail = dummy\n"
            "        while list1 and list2:\n"
            "            if list1.val <= list2.val:\n"
            "                tail.next = list1\n"
            "                list1 = list1.next\n"
            "            else:\n"
            "                tail.next = list2\n"
            "                list2 = list2.next\n"
            "            tail = tail.next\n"
            "        tail.next = list1 or list2\n"
            "        return dummy.next"
        ),
        solution_explanation="Use a dummy head node and iteratively splice the smaller current node until one list is exhausted.",
        optimal_time="O(n + m)",
        optimal_space="O(1)",
        estimated_time="15 min",
        acceptance_rate=64.8
    ),
    make_problem(
        leetcode_id=160,
        company="Amazon",
        slug="intersection-of-two-linked-lists",
        title="Intersection of Two Linked Lists",
        difficulty="Easy",
        topics=["Linked Lists", "Two Pointers", "Hash Table"],
        description=(
            "Given the heads of two singly linked-lists `headA` and `headB`, return the node at which the two lists intersect. If the two linked lists have no intersection at all, return `null`.\n\n"
            "The test cases are generated such that there are no cycles anywhere in the entire linked structure. Note that the linked lists must **retain their original structure** after the function returns."
        ),
        constraints=["1 <= m, n <= 3 * 10^4", "1 <= Node.val <= 10^5", "intersectVal is 0 if listA and listB do not intersect."],
        examples=[
            {"input": "intersectVal = 8, listA = [4,1,8,4,5], listB = [5,6,1,8,4,5], skipA = 2, skipB = 3", "output": "Intersected at '8'", "explanation": "The intersected node's value is 8 (reference equality)."},
            {"input": "intersectVal = 0, listA = [2,6,4], listB = [1,5], skipA = 3, skipB = 2", "output": "No intersection (null)"}
        ],
        starter_code={
            "python": "class Solution:\n    def getIntersectionNode(self, headA, headB):\n        return None\n",
            "cpp": "class Solution {\npublic:\n    ListNode *getIntersectionNode(ListNode *headA, ListNode *headB) {\n        return nullptr;\n    }\n};",
            "java": "public class Solution {\n    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {\n        return null;\n    }\n}",
            "javascript": "var getIntersectionNode = function(headA, headB) {\n    return null;\n};"
        },
        test_cases=[
            {"input": "[8, [4, 1, 8, 4, 5], [5, 6, 1, 8, 4, 5], 2, 3]", "expected_output": "8", "is_hidden": False},
            {"input": "[0, [2, 6, 4], [1, 5], 3, 2]", "expected_output": "null", "is_hidden": False},
            {"input": "[2, [1, 9, 1, 2, 4], [3, 2, 4], 3, 1]", "expected_output": "2", "is_hidden": True}
        ],
        hints=[
            "Remember intersection is by node reference (`a is b`), not just node value.",
            "If pointer `pA` traverses A then B, and `pB` traverses B then A, both travel exactly `lenA + lenB` steps.",
            "If the lists intersect, `pA` and `pB` will meet at the intersection node on their second pass.",
            "If they don't intersect, both reach `None` simultaneously at the end."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def getIntersectionNode(self, headA, headB):\n"
            "        pA, pB = headA, headB\n"
            "        while pA is not pB:\n"
            "            pA = pA.next if pA else headB\n"
            "            pB = pB.next if pB else headA\n"
            "        return pA"
        ),
        solution_explanation="Two pointers switch to the opposite list's head upon reaching `None`, equalizing path lengths in O(m + n) time and O(1) space.",
        optimal_time="O(m + n)",
        optimal_space="O(1)",
        estimated_time="15 min",
        acceptance_rate=58.3
    ),
    make_problem(
        leetcode_id=234,
        company="Amazon",
        slug="palindrome-linked-list",
        title="Palindrome Linked List",
        difficulty="Easy",
        topics=["Linked Lists", "Two Pointers", "Stack"],
        description="Given the `head` of a singly linked list, return `true` if it is a palindrome or `false` otherwise.",
        constraints=["The number of nodes in the list is in the range [1, 10^5].", "0 <= Node.val <= 9"],
        examples=[
            {"input": "head = [1,2,2,1]", "output": "true"},
            {"input": "head = [1,2]", "output": "false"}
        ],
        starter_code={
            "python": "class Solution:\n    def isPalindrome(self, head) -> bool:\n        return False\n",
            "cpp": "class Solution {\npublic:\n    bool isPalindrome(ListNode* head) {\n        return false;\n    }\n};",
            "java": "class Solution {\n    public boolean isPalindrome(ListNode head) {\n        return false;\n    }\n}",
            "javascript": "var isPalindrome = function(head) {\n    return false;\n};"
        },
        test_cases=[
            {"input": "[[1, 2, 2, 1]]", "expected_output": "true", "is_hidden": False},
            {"input": "[[1, 2]]", "expected_output": "false", "is_hidden": False},
            {"input": "[[1]]", "expected_output": "true", "is_hidden": True}
        ],
        hints=[
            "You can copy values to an array in O(n) space, or achieve O(1) space by modifying the second half.",
            "Use slow and fast pointers to find the middle of the linked list.",
            "Reverse the second half of the linked list in-place.",
            "Compare the first half and reversed second half node by node."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def isPalindrome(self, head) -> bool:\n"
            "        slow = fast = head\n"
            "        while fast and fast.next:\n"
            "            slow = slow.next\n"
            "            fast = fast.next.next\n"
            "        prev = None\n"
            "        while slow:\n"
            "            nxt = slow.next\n"
            "            slow.next = prev\n"
            "            prev = slow\n"
            "            slow = nxt\n"
            "        left, right = head, prev\n"
            "        while right:\n"
            "            if left.val != right.val:\n"
            "                return False\n"
            "            left = left.next\n"
            "            right = right.next\n"
            "        return True"
        ),
        solution_explanation="Find the midpoint with Floyd's slow/fast pointers, reverse the second half in-place, and compare both halves.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="20 min",
        acceptance_rate=53.5
    ),
    make_problem(
        leetcode_id=1046,
        company="Amazon",
        slug="last-stone-weight",
        title="Last Stone Weight",
        difficulty="Easy",
        topics=["Heap", "Arrays"],
        description=(
            "You are given an array of integers `stones` where `stones[i]` is the weight of the `i`-th stone.\n\n"
            "We are playing a game with the stones. On each turn, we choose the **heaviest two stones** and smash them together. Suppose the heaviest two stones have weights `x` and `y` with `x <= y`. The result of this smash is:\n"
            "- If `x == y`, both stones are destroyed, and\n"
            "- If `x != y`, the stone of weight `x` is destroyed, and the stone of weight `y` has new weight `y - x`.\n\n"
            "At the end of the game, there is **at most one** stone left. Return the weight of the last remaining stone. If there are no stones left, return `0`."
        ),
        constraints=["1 <= stones.length <= 30", "1 <= stones[i] <= 1000"],
        examples=[
            {"input": "stones = [2,7,4,1,8,1]", "output": "1", "explanation": "Combine 7 and 8 -> 1, then 2 and 4 -> 2, then 2 and 1 -> 1, then 1 and 1 -> 0, leaving [1]."},
            {"input": "stones = [1]", "output": "1"}
        ],
        starter_code={
            "python": "class Solution:\n    def lastStoneWeight(self, stones: list[int]) -> int:\n        return 0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int lastStoneWeight(vector<int>& stones) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int lastStoneWeight(int[] stones) {\n        return 0;\n    }\n}",
            "javascript": "var lastStoneWeight = function(stones) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[[2, 7, 4, 1, 8, 1]]", "expected_output": "1", "is_hidden": False},
            {"input": "[[1]]", "expected_output": "1", "is_hidden": False},
            {"input": "[[2, 2]]", "expected_output": "0", "is_hidden": True}
        ],
        hints=[
            "You repeatedly need the two largest stones efficiently.",
            "Use a Max-Heap (in Python, push negated values into `heapq`).",
            "Pop the two heaviest stones `y` and `x`. If `y != x`, push `y - x` back.",
            "Return the remaining stone or `0` if the heap is empty."
        ],
        solution_code_py=(
            "import heapq\n"
            "class Solution:\n"
            "    def lastStoneWeight(self, stones: list[int]) -> int:\n"
            "        h = [-s for s in stones]\n"
            "        heapq.heapify(h)\n"
            "        while len(h) > 1:\n"
            "            y = -heapq.heappop(h)\n"
            "            x = -heapq.heappop(h)\n"
            "            if y != x:\n"
            "                heapq.heappush(h, -(y - x))\n"
            "        return -h[0] if h else 0"
        ),
        solution_explanation="Maintain a max-heap of stone weights; repeatedly smash the two heaviest and push back any positive difference.",
        optimal_time="O(n log n)",
        optimal_space="O(n)",
        estimated_time="15 min",
        acceptance_rate=65.4
    ),

    # ==================== AMAZON MEDIUM ====================
    make_problem(
        leetcode_id=86,
        company="Amazon",
        slug="partition-list",
        title="Partition List",
        difficulty="Medium",
        topics=["Linked Lists", "Two Pointers"],
        description=(
            "Given the `head` of a linked list and a value `x`, partition it such that all nodes **less than** `x` come before nodes **greater than or equal** to `x`.\n\n"
            "You should **preserve** the original relative order of the nodes in each of the two partitions."
        ),
        constraints=["The number of nodes in the list is in the range [0, 200].", "-100 <= Node.val <= 100", "-200 <= x <= 200"],
        examples=[
            {"input": "head = [1,4,3,2,5,2], x = 3", "output": "[1,2,2,4,3,5]"},
            {"input": "head = [2,1], x = 2", "output": "[1,2]"}
        ],
        starter_code={
            "python": "class Solution:\n    def partition(self, head, x: int):\n        return None\n",
            "cpp": "class Solution {\npublic:\n    ListNode* partition(ListNode* head, int x) {\n        return nullptr;\n    }\n};",
            "java": "class Solution {\n    public ListNode partition(ListNode head, int x) {\n        return null;\n    }\n}",
            "javascript": "var partition = function(head, x) {\n    return null;\n};"
        },
        test_cases=[
            {"input": "[[1, 4, 3, 2, 5, 2], 3]", "expected_output": "[1, 2, 2, 4, 3, 5]", "is_hidden": False},
            {"input": "[[2, 1], 2]", "expected_output": "[1, 2]", "is_hidden": False},
            {"input": "[[], 0]", "expected_output": "[]", "is_hidden": True}
        ],
        hints=[
            "Maintain two separate lists: `before` (values < x) and `after` (values >= x).",
            "Use dummy heads `before_head` and `after_head` to append nodes in order.",
            "Remember to terminate `after.next = None` to avoid creating a cycle!",
            "Connect `before.next = after_head.next` and return `before_head.next`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def partition(self, head, x: int):\n"
            "        before_head = ListNode(0)\n"
            "        after_head = ListNode(0)\n"
            "        before, after = before_head, after_head\n"
            "        while head:\n"
            "            if head.val < x:\n"
            "                before.next = head\n"
            "                before = before.next\n"
            "            else:\n"
            "                after.next = head\n"
            "                after = after.next\n"
            "            head = head.next\n"
            "        after.next = None\n"
            "        before.next = after_head.next\n"
            "        return before_head.next"
        ),
        solution_explanation="Split nodes into two dummy-headed lists (`< x` and `>= x`) and concatenate them while clearing `after.next`.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="20 min",
        acceptance_rate=56.7
    ),
    make_problem(
        leetcode_id=2104,
        company="Amazon",
        slug="sum-of-subarray-ranges",
        title="Sum of Subarray Ranges",
        difficulty="Medium",
        topics=["Arrays", "Stack", "Monotonic Stack"],
        description=(
            "You are given an integer array `nums`. The **range** of a subarray of `nums` is the difference between the largest and smallest element in the subarray.\n\n"
            "Return the **sum of all** subarray ranges of `nums`."
        ),
        constraints=["1 <= nums.length <= 1000", "-10^9 <= nums[i] <= 10^9"],
        examples=[
            {"input": "nums = [1,2,3]", "output": "4", "explanation": "Subarray ranges: [1]=0, [2]=0, [3]=0, [1,2]=1, [2,3]=1, [1,2,3]=2. Sum = 4."},
            {"input": "nums = [1,3,3]", "output": "4"}
        ],
        starter_code={
            "python": "class Solution:\n    def subArrayRanges(self, nums: list[int]) -> int:\n        return 0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    long long subArrayRanges(vector<int>& nums) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public long subArrayRanges(int[] nums) {\n        return 0;\n    }\n}",
            "javascript": "var subArrayRanges = function(nums) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[[1, 2, 3]]", "expected_output": "4", "is_hidden": False},
            {"input": "[[1, 3, 3]]", "expected_output": "4", "is_hidden": False},
            {"input": "[[4, -2, -3, 4, 1]]", "expected_output": "59", "is_hidden": True}
        ],
        hints=[
            "Notice that `sum(max - min) = sum(max) - sum(min)` over all subarrays.",
            "You can compute `sum(max)` and `sum(min)` independently using a monotonic stack.",
            "For each element `nums[i]`, count how many subarrays have `nums[i]` as their maximum (and minimum), using strict inequality on one side and non-strict on the other to break ties.",
            "The contribution of `nums[i]` as max is `nums[i] * left_count * right_count`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def subArrayRanges(self, nums: list[int]) -> int:\n"
            "        n = len(nums)\n"
            "        def sum_contrib(is_max):\n"
            "            stack = []\n"
            "            total = 0\n"
            "            for i in range(n + 1):\n"
            "                while stack and (i == n or (nums[stack[-1]] < nums[i] if is_max else nums[stack[-1]] > nums[i])):\n"
            "                    mid = stack.pop()\n"
            "                    left = stack[-1] if stack else -1\n"
            "                    total += nums[mid] * (mid - left) * (i - mid)\n"
            "                stack.append(i)\n"
            "            return total\n"
            "        return sum_contrib(True) - sum_contrib(False)"
        ),
        solution_explanation="Decompose into `sum(subarray max) - sum(subarray min)` and compute each in O(n) via monotonic stacks.",
        optimal_time="O(n)",
        optimal_space="O(n)",
        estimated_time="25 min",
        acceptance_rate=60.5
    ),
    make_problem(
        leetcode_id=1094,
        company="Amazon",
        slug="car-pooling",
        title="Car Pooling",
        difficulty="Medium",
        topics=["Arrays", "Sorting", "Heap", "Prefix Sum"],
        description=(
            "There is a car with `capacity` empty seats. The vehicle only drives east (i.e., it cannot turn around and drive west).\n\n"
            "You are given the integer `capacity` and an array `trips` where `trips[i] = [numPassengers_i, from_i, to_i]` indicates that the `i`-th trip has `numPassengers_i` passengers and the locations to pick them up and drop them off are `from_i` and `to_i` respectively.\n\n"
            "Return `true` if it is possible to pick up and drop off all passengers for all the given trips, or `false` otherwise."
        ),
        constraints=["1 <= trips.length <= 1000", "trips[i].length == 3", "1 <= numPassengers_i <= 100", "0 <= from_i < to_i <= 1000", "1 <= capacity <= 10^5"],
        examples=[
            {"input": "trips = [[2,1,5],[3,3,7]], capacity = 4", "output": "false"},
            {"input": "trips = [[2,1,5],[3,3,7]], capacity = 5", "output": "true"}
        ],
        starter_code={
            "python": "class Solution:\n    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:\n        return False\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    bool carPooling(vector<vector<int>>& trips, int capacity) {\n        return false;\n    }\n};",
            "java": "class Solution {\n    public boolean carPooling(int[][] trips, int capacity) {\n        return false;\n    }\n}",
            "javascript": "var carPooling = function(trips, capacity) {\n    return false;\n};"
        },
        test_cases=[
            {"input": "[[[2, 1, 5], [3, 3, 7]], 4]", "expected_output": "false", "is_hidden": False},
            {"input": "[[[2, 1, 5], [3, 3, 7]], 5]", "expected_output": "true", "is_hidden": False},
            {"input": "[[[2, 1, 5], [3, 5, 7]], 3]", "expected_output": "true", "is_hidden": True}
        ],
        hints=[
            "Think of each trip as two events: `+numPassengers` at `from` and `-numPassengers` at `to`.",
            "Since locations are bounded by 1000, a difference array (bucket sweep) of size 1001 tracks net passenger change at every stop.",
            "Accumulate the prefix sum across stops 0..1000; if `current_passengers > capacity` at any point, return `False`.",
            "Note that passengers dropped off at `to` leave before new passengers board at the same stop."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:\n"
            "        diff = [0] * 1001\n"
            "        for p, frm, to in trips:\n"
            "            diff[frm] += p\n"
            "            diff[to] -= p\n"
            "        curr = 0\n"
            "        for delta in diff:\n"
            "            curr += delta\n"
            "            if curr > capacity:\n"
            "                return False\n"
            "        return True"
        ),
        solution_explanation="Difference array / sweep-line over the bounded stop range [0, 1000] checks if occupancy ever exceeds `capacity`.",
        optimal_time="O(n + M)",
        optimal_space="O(M)",
        estimated_time="15 min",
        acceptance_rate=56.0
    ),
    make_problem(
        leetcode_id=658,
        company="Amazon",
        slug="find-k-closest-elements",
        title="Find K Closest Elements",
        difficulty="Medium",
        topics=["Arrays", "Binary Search", "Two Pointers"],
        description=(
            "Given a **sorted** integer array `arr`, two integers `k` and `x`, return the `k` closest integers to `x` in the array. The result should also be sorted in ascending order.\n\n"
            "An integer `a` is closer to `x` than an integer `b` if:\n"
            "- `|a - x| < |b - x|`, or\n"
            "- `|a - x| == |b - x|` and `a < b`"
        ),
        constraints=["1 <= k <= arr.length", "1 <= arr.length <= 10^4", "arr is sorted in ascending order.", "-10^4 <= arr[i], x <= 10^4"],
        examples=[
            {"input": "arr = [1,2,3,4,5], k = 4, x = 3", "output": "[1,2,3,4]"},
            {"input": "arr = [1,1,2,3,4,5], k = 4, x = -1", "output": "[1,1,2,3]"}
        ],
        starter_code={
            "python": "class Solution:\n    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:\n        return []\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    vector<int> findClosestElements(vector<int>& arr, int k, int x) {\n        return {};\n    }\n};",
            "java": "import java.util.*;\nclass Solution {\n    public List<Integer> findClosestElements(int[] arr, int k, int x) {\n        return new ArrayList<>();\n    }\n}",
            "javascript": "var findClosestElements = function(arr, k, x) {\n    return [];\n};"
        },
        test_cases=[
            {"input": "[[1, 2, 3, 4, 5], 4, 3]", "expected_output": "[1, 2, 3, 4]", "is_hidden": False},
            {"input": "[[1, 1, 2, 3, 4, 5], 4, -1]", "expected_output": "[1, 1, 2, 3]", "is_hidden": False},
            {"input": "[[1, 2, 3, 4, 5], 4, 6]", "expected_output": "[2, 3, 4, 5]", "is_hidden": True}
        ],
        hints=[
            "Because `arr` is sorted, the `k` closest elements always form a contiguous subarray of length `k`.",
            "Binary search for the optimal starting index `left` in `[0, len(arr) - k]`.",
            "Compare `x - arr[mid]` vs `arr[mid + k] - x` (do NOT take absolute values, so negative differences shift correctly!).",
            "If `x - arr[mid] > arr[mid + k] - x`, move `left = mid + 1`; otherwise `right = mid`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:\n"
            "        left, right = 0, len(arr) - k\n"
            "        while left < right:\n"
            "            mid = (left + right) // 2\n"
            "            if x - arr[mid] > arr[mid + k] - x:\n"
            "                left = mid + 1\n"
            "            else:\n"
            "                right = mid\n"
            "        return arr[left:left + k]"
        ),
        solution_explanation="Binary search the starting index of the length-`k` window by comparing signed distances at the window boundaries.",
        optimal_time="O(log(n - k) + k)",
        optimal_space="O(1)",
        estimated_time="20 min",
        acceptance_rate=47.7
    ),
    make_problem(
        leetcode_id=215,
        company="Amazon",
        slug="kth-largest-element-in-an-array",
        title="Kth Largest Element in an Array",
        difficulty="Medium",
        topics=["Arrays", "Heap", "Sorting", "Divide and Conquer"],
        description=(
            "Given an integer array `nums` and an integer `k`, return the `k`-th largest element in the array.\n\n"
            "Note that it is the `k`-th largest element in the sorted order, not the `k`-th distinct element.\n\n"
            "Can you solve it without sorting?"
        ),
        constraints=["1 <= k <= nums.length <= 10^5", "-10^4 <= nums[i] <= 10^4"],
        examples=[
            {"input": "nums = [3,2,1,5,6,4], k = 2", "output": "5"},
            {"input": "nums = [3,2,3,1,2,4,5,5,6], k = 4", "output": "4"}
        ],
        starter_code={
            "python": "class Solution:\n    def findKthLargest(self, nums: list[int], k: int) -> int:\n        return 0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int findKthLargest(vector<int>& nums, int k) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int findKthLargest(int[] nums, int k) {\n        return 0;\n    }\n}",
            "javascript": "var findKthLargest = function(nums, k) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[[3, 2, 1, 5, 6, 4], 2]", "expected_output": "5", "is_hidden": False},
            {"input": "[[3, 2, 3, 1, 2, 4, 5, 5, 6], 4]", "expected_output": "4", "is_hidden": False},
            {"input": "[[1], 1]", "expected_output": "1", "is_hidden": True}
        ],
        hints=[
            "Maintaining a Min-Heap of size `k` keeps the `k` largest elements seen so far.",
            "Whenever the heap exceeds size `k`, pop the smallest element.",
            "After scanning all elements, the top of the Min-Heap is the `k`-th largest.",
            "Alternatively, Quickselect achieves O(n) average time (use 3-way partitioning when duplicates are many)."
        ],
        solution_code_py=(
            "import heapq\n"
            "class Solution:\n"
            "    def findKthLargest(self, nums: list[int], k: int) -> int:\n"
            "        h = nums[:k]\n"
            "        heapq.heapify(h)\n"
            "        for x in nums[k:]:\n"
            "            if x > h[0]:\n"
            "                heapq.heapreplace(h, x)\n"
            "        return h[0]"
        ),
        solution_explanation="Keep a size-`k` min-heap; the root holds the `k`-th largest element in O(n log k) time and O(k) space.",
        optimal_time="O(n log k)",
        optimal_space="O(k)",
        estimated_time="20 min",
        acceptance_rate=67.1
    ),
    make_problem(
        leetcode_id=253,
        company="Amazon",
        slug="meeting-rooms-ii",
        title="Meeting Rooms II",
        difficulty="Medium",
        topics=["Arrays", "Sorting", "Heap", "Intervals"],
        description=(
            "Given an array of meeting time intervals `intervals` where `intervals[i] = [start_i, end_i]`, return the minimum number of conference rooms required."
        ),
        constraints=["1 <= intervals.length <= 10^4", "0 <= start_i < end_i <= 10^6"],
        examples=[
            {"input": "intervals = [[0,30],[5,10],[15,20]]", "output": "2"},
            {"input": "intervals = [[7,10],[2,4]]", "output": "1"}
        ],
        starter_code={
            "python": "class Solution:\n    def minMeetingRooms(self, intervals: list[list[int]]) -> int:\n        return 0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int minMeetingRooms(vector<vector<int>>& intervals) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int minMeetingRooms(int[][] intervals) {\n        return 0;\n    }\n}",
            "javascript": "var minMeetingRooms = function(intervals) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[[[0, 30], [5, 10], [15, 20]]]", "expected_output": "2", "is_hidden": False},
            {"input": "[[[7, 10], [2, 4]]]", "expected_output": "1", "is_hidden": False},
            {"input": "[[[1, 5], [5, 10], [2, 6]]]", "expected_output": "2", "is_hidden": True}
        ],
        hints=[
            "Sort meetings by their start time.",
            "Use a Min-Heap storing the end times of currently occupied rooms.",
            "When a new meeting starts, if `heap[0] <= start`, that room is free — pop it before pushing the new end time.",
            "The heap size at the end (or max concurrent rooms via two sorted arrays) is the answer."
        ],
        solution_code_py=(
            "import heapq\n"
            "class Solution:\n"
            "    def minMeetingRooms(self, intervals: list[list[int]]) -> int:\n"
            "        if not intervals:\n"
            "            return 0\n"
            "        intervals.sort(key=lambda x: x[0])\n"
            "        rooms = []\n"
            "        for start, end in intervals:\n"
            "            if rooms and rooms[0] <= start:\n"
            "                heapq.heapreplace(rooms, end)\n"
            "            else:\n"
            "                heapq.heappush(rooms, end)\n"
            "        return len(rooms)"
        ),
        solution_explanation="Sort intervals by start time and track earliest room release times with a min-heap.",
        optimal_time="O(n log n)",
        optimal_space="O(n)",
        estimated_time="20 min",
        acceptance_rate=51.5
    ),
    make_problem(
        leetcode_id=49,
        company="Amazon",
        slug="group-anagrams",
        title="Group Anagrams",
        difficulty="Medium",
        topics=["Strings", "Hash Table", "Sorting"],
        description=(
            "Given an array of strings `strs`, group the **anagrams** together. You can return the answer in **any order**."
        ),
        constraints=["1 <= strs.length <= 10^4", "0 <= strs[i].length <= 100", "strs[i] consists of lowercase English letters."],
        examples=[
            {"input": "strs = [\"eat\",\"tea\",\"tan\",\"ate\",\"nat\",\"bat\"]", "output": "[[\"bat\"],[\"nat\",\"tan\"],[\"ate\",\"eat\",\"tea\"]]"},
            {"input": "strs = [\"\"]", "output": "[[\"\"]]"}
        ],
        starter_code={
            "python": "class Solution:\n    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:\n        return []\n",
            "cpp": "#include <vector>\n#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    vector<vector<string>> groupAnagrams(vector<string>& strs) {\n        return {};\n    }\n};",
            "java": "import java.util.*;\nclass Solution {\n    public List<List<String>> groupAnagrams(String[] strs) {\n        return new ArrayList<>();\n    }\n}",
            "javascript": "var groupAnagrams = function(strs) {\n    return [];\n};"
        },
        test_cases=[
            {"input": "[[\"eat\", \"tea\", \"tan\", \"ate\", \"nat\", \"bat\"]]", "expected_output": "[[\"bat\"], [\"nat\", \"tan\"], [\"ate\", \"eat\", \"tea\"]]", "is_hidden": False},
            {"input": "[[\"\"]]", "expected_output": "[[\"\"]]", "is_hidden": False},
            {"input": "[[\"a\"]]", "expected_output": "[[\"a\"]]", "is_hidden": True}
        ],
        hints=[
            "Two strings are anagrams if they share the same canonical signature.",
            "Either sort each string (`tuple(sorted(s))`) or build a 26-element character count tuple.",
            "Use the canonical key in a hash map `groups[key].append(s)`.",
            "Return `list(groups.values())`."
        ],
        solution_code_py=(
            "from collections import defaultdict\n"
            "class Solution:\n"
            "    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:\n"
            "        groups = defaultdict(list)\n"
            "        for s in strs:\n"
            "            count = [0] * 26\n"
            "            for ch in s:\n"
            "                count[ord(ch) - ord('a')] += 1\n"
            "            groups[tuple(count)].append(s)\n"
            "        return list(groups.values())"
        ),
        solution_explanation="Map each string to its 26-letter frequency tuple (or sorted string) and group matching keys in a hash map.",
        optimal_time="O(n * k)",
        optimal_space="O(n * k)",
        estimated_time="15 min",
        acceptance_rate=69.2
    ),
    make_problem(
        leetcode_id=863,
        company="Amazon",
        slug="all-nodes-distance-k-in-binary-tree",
        title="All Nodes Distance K in Binary Tree",
        difficulty="Medium",
        topics=["Trees", "BFS", "DFS", "Graphs"],
        description=(
            "Given the `root` of a binary tree, the value of a target node `target`, and an integer `k`, return an array of the values of all nodes that have a distance `k` from the target node.\n\n"
            "You can return the answer in **any order**."
        ),
        constraints=["The number of nodes in the tree is in the range [1, 500].", "0 <= Node.val <= 500", "All the values Node.val are unique.", "target is the value of one of the nodes in the tree.", "0 <= k <= 1000"],
        examples=[
            {"input": "root = [3,5,1,6,2,0,8,null,null,7,4], target = 5, k = 2", "output": "[7,4,1]"},
            {"input": "root = [1], target = 1, k = 3", "output": "[]"}
        ],
        starter_code={
            "python": "class Solution:\n    def distanceK(self, root, target, k: int) -> list[int]:\n        return []\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {\n        return {};\n    }\n};",
            "java": "import java.util.*;\nclass Solution {\n    public List<Integer> distanceK(TreeNode root, TreeNode target, int k) {\n        return new ArrayList<>();\n    }\n}",
            "javascript": "var distanceK = function(root, target, k) {\n    return [];\n};"
        },
        test_cases=[
            {"input": "[[3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 5, 2]", "expected_output": "[7, 4, 1]", "is_hidden": False},
            {"input": "[[1], 1, 3]", "expected_output": "[]", "is_hidden": False},
            {"input": "[[3, 5, 1, 6, 2, 0, 8], 5, 0]", "expected_output": "[5]", "is_hidden": True}
        ],
        hints=[
            "In a binary tree you can easily move to `left` and `right`, but you also need to move upward to a node's `parent`.",
            "First run a DFS/BFS from `root` to build a `parent` map (`node -> parent_node`).",
            "Now treat the tree as an undirected graph and start a BFS from `target` with a `visited` set.",
            "Stop expanding after `k` levels and return the values of all nodes at distance `k`."
        ],
        solution_code_py=(
            "from collections import deque\n"
            "class Solution:\n"
            "    def distanceK(self, root, target, k: int) -> list[int]:\n"
            "        parent = {}\n"
            "        def dfs(node, par=None):\n"
            "            if not node:\n"
            "                return\n"
            "            parent[node] = par\n"
            "            dfs(node.left, node)\n"
            "            dfs(node.right, node)\n"
            "        dfs(root)\n"
            "        q = deque([(target, 0)])\n"
            "        seen = {target}\n"
            "        while q:\n"
            "            if q[0][1] == k:\n"
            "                return [node.val for node, _ in q]\n"
            "            curr, dist = q.popleft()\n"
            "            for nei in (curr.left, curr.right, parent.get(curr)):\n"
            "                if nei and nei not in seen:\n"
            "                    seen.add(nei)\n"
            "                    q.append((nei, dist + 1))\n"
            "        return []"
        ),
        solution_explanation="Record parent pointers with DFS, then perform BFS starting from `target` across `left`, `right`, and `parent` neighbors up to distance `k`.",
        optimal_time="O(n)",
        optimal_space="O(n)",
        estimated_time="25 min",
        acceptance_rate=65.0
    ),
    make_problem(
        leetcode_id=114,
        company="Amazon",
        slug="flatten-binary-tree-to-linked-list",
        title="Flatten Binary Tree to Linked List",
        difficulty="Medium",
        topics=["Trees", "Linked Lists", "DFS", "Stack"],
        description=(
            "Given the `root` of a binary tree, flatten the tree into a \"linked list\":\n"
            "- The \"linked list\" should use the same `TreeNode` class where the `right` child pointer points to the next node in the list and the `left` child pointer is always `null`.\n"
            "- The \"linked list\" should be in the same order as a **pre-order traversal** of the binary tree."
        ),
        constraints=["The number of nodes in the tree is in the range [0, 2000].", "-100 <= Node.val <= 100"],
        examples=[
            {"input": "root = [1,2,5,3,4,null,6]", "output": "[1,null,2,null,3,null,4,null,5,null,6]"},
            {"input": "root = []", "output": "[]"}
        ],
        starter_code={
            "python": "class Solution:\n    def flatten(self, root) -> None:\n        # Do not return anything, modify root in-place instead.\n        pass\n",
            "cpp": "class Solution {\npublic:\n    void flatten(TreeNode* root) {\n    }\n};",
            "java": "class Solution {\n    public void flatten(TreeNode root) {\n    }\n}",
            "javascript": "var flatten = function(root) {\n};"
        },
        test_cases=[
            {"input": "[[1, 2, 5, 3, 4, null, 6]]", "expected_output": "[1, 2, 3, 4, 5, 6]", "is_hidden": False},
            {"input": "[[]]", "expected_output": "[]", "is_hidden": False},
            {"input": "[[0]]", "expected_output": "[0]", "is_hidden": True}
        ],
        hints=[
            "Can you flatten the tree in-place with O(1) extra space?",
            "At any node `curr` that has a `left` child, find the rightmost node of `curr.left` (its pre-order predecessor of `curr.right`).",
            "Attach `curr.right` to that rightmost node's `.right`, move `curr.left` to `curr.right`, and set `curr.left = None`.",
            "Advance `curr = curr.right` and repeat."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def flatten(self, root) -> None:\n"
            "        curr = root\n"
            "        while curr:\n"
            "            if curr.left:\n"
            "                pred = curr.left\n"
            "                while pred.right:\n"
            "                    pred = pred.right\n"
            "                pred.right = curr.right\n"
            "                curr.right = curr.left\n"
            "                curr.left = None\n"
            "            curr = curr.right"
        ),
        solution_explanation="Morris-style iterative rewiring attaches each node's right subtree to the rightmost node of its left subtree in O(n) time and O(1) space.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="20 min",
        acceptance_rate=66.1
    ),
    make_problem(
        leetcode_id=1963,
        company="Amazon",
        slug="minimum-number-of-swaps-to-make-the-string-balanced",
        title="Minimum Number of Swaps to Make the String Balanced",
        difficulty="Medium",
        topics=["Strings", "Greedy", "Stack", "Two Pointers"],
        description=(
            "You are given a **0-indexed** string `s` of **even** length `n`. The string consists of exactly `n / 2` opening brackets `'['` and `n / 2` closing brackets `']'`.\n\n"
            "Return the **minimum number of swaps** to make `s` balanced."
        ),
        constraints=["n == s.length", "2 <= n <= 10^6", "n is even.", "s[i] is either '[' or ']'."],
        examples=[
            {"input": "s = \"][][\"", "output": "1", "explanation": "Swap index 0 with index 3 to get \"[[]]\""},
            {"input": "s = \"]]][[[ \"", "output": "2"}
        ],
        starter_code={
            "python": "class Solution:\n    def minSwaps(self, s: str) -> int:\n        return 0\n",
            "cpp": "#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    int minSwaps(string s) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int minSwaps(String s) {\n        return 0;\n    }\n}",
            "javascript": "var minSwaps = function(s) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[\"][][\"]", "expected_output": "1", "is_hidden": False},
            {"input": "[\"]]][[[ \"]".replace(" ", ""), "expected_output": "2", "is_hidden": False},
            {"input": "[\"[]\"]", "expected_output": "0", "is_hidden": True}
        ],
        hints=[
            "Cancel out all already-matched `[]` pairs; the remaining unmatched string always looks like `]]]...[[[`.",
            "Track the running balance (or unmatched closing brackets `max_imbalance`).",
            "One swap fixes up to 2 unmatched closing brackets (`][` -> `[]`).",
            "Thus the answer is `(max_imbalance + 1) // 2`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def minSwaps(self, s: str) -> int:\n"
            "        close = 0\n"
            "        max_close = 0\n"
            "        for ch in s:\n"
            "            if ch == '[':\n"
            "                close -= 1\n"
            "            else:\n"
            "                close += 1\n"
            "                max_close = max(max_close, close)\n"
            "        return (max_close + 1) // 2"
        ),
        solution_explanation="Track peak unmatched closing-bracket imbalance; each optimal swap resolves two unmatched pairs so swaps = `(max_close + 1) // 2`.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="15 min",
        acceptance_rate=74.3
    ),
    make_problem(
        leetcode_id=994,
        company="Amazon",
        slug="rotting-oranges",
        title="Rotting Oranges",
        difficulty="Medium",
        topics=["Graphs", "BFS", "Matrix"],
        description=(
            "You are given an `m x n` `grid` where each cell can have one of three values:\n"
            "- `0` representing an empty cell,\n"
            "- `1` representing a fresh orange, or\n"
            "- `2` representing a rotten orange.\n\n"
            "Every minute, any fresh orange that is **4-directionally adjacent** to a rotten orange becomes rotten.\n\n"
            "Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return `-1`."
        ),
        constraints=["m == grid.length", "n == grid[i].length", "1 <= m, n <= 10", "grid[i][j] is 0, 1, or 2."],
        examples=[
            {"input": "grid = [[2,1,1],[1,1,0],[0,1,1]]", "output": "4"},
            {"input": "grid = [[2,1,1],[0,1,1],[1,0,1]]", "output": "-1"}
        ],
        starter_code={
            "python": "class Solution:\n    def orangesRotting(self, grid: list[list[int]]) -> int:\n        return -1\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int orangesRotting(vector<vector<int>>& grid) {\n        return -1;\n    }\n};",
            "java": "class Solution {\n    public int orangesRotting(int[][] grid) {\n        return -1;\n    }\n}",
            "javascript": "var orangesRotting = function(grid) {\n    return -1;\n};"
        },
        test_cases=[
            {"input": "[[[2, 1, 1], [1, 1, 0], [0, 1, 1]]]", "expected_output": "4", "is_hidden": False},
            {"input": "[[[2, 1, 1], [0, 1, 1], [1, 0, 1]]]", "expected_output": "-1", "is_hidden": False},
            {"input": "[[[0, 2]]]", "expected_output": "0", "is_hidden": True}
        ],
        hints=[
            "All initially rotten oranges spread simultaneously — this is a classic multi-source BFS.",
            "Enqueue all cells with value `2` at minute 0, and count total `fresh` oranges.",
            "Process level by level; each level increments `minutes` when fresh oranges rot.",
            "Return `minutes` if `fresh == 0`, else `-1`."
        ],
        solution_code_py=(
            "from collections import deque\n"
            "class Solution:\n"
            "    def orangesRotting(self, grid: list[list[int]]) -> int:\n"
            "        rows, cols = len(grid), len(grid[0])\n"
            "        q = deque()\n"
            "        fresh = 0\n"
            "        for r in range(rows):\n"
            "            for c in range(cols):\n"
            "                if grid[r][c] == 2:\n"
            "                    q.append((r, c))\n"
            "                elif grid[r][c] == 1:\n"
            "                    fresh += 1\n"
            "        minutes = 0\n"
            "        while q and fresh > 0:\n"
            "            for _ in range(len(q)):\n"
            "                r, c = q.popleft()\n"
            "                for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):\n"
            "                    nr, nc = r + dr, c + dc\n"
            "                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:\n"
            "                        grid[nr][nc] = 2\n"
            "                        fresh -= 1\n"
            "                        q.append((nr, nc))\n"
            "            minutes += 1\n"
            "        return minutes if fresh == 0 else -1"
        ),
        solution_explanation="Multi-source BFS seeded with all initially rotten oranges tracks elapsed minutes level by level.",
        optimal_time="O(m * n)",
        optimal_space="O(m * n)",
        estimated_time="20 min",
        acceptance_rate=54.6
    ),
    make_problem(
        leetcode_id=200,
        company="Amazon",
        slug="number-of-islands",
        title="Number of Islands",
        difficulty="Medium",
        topics=["Graphs", "BFS", "DFS", "Matrix"],
        description=(
            "Given an `m x n` 2D binary grid `grid` which represents a map of `'1'`s (land) and `'0'`s (water), return the number of islands.\n\n"
            "An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water."
        ),
        constraints=["m == grid.length", "n == grid[i].length", "1 <= m, n <= 300", "grid[i][j] is '0' or '1'."],
        examples=[
            {"input": "grid = [[\"1\",\"1\",\"1\",\"1\",\"0\"],[\"1\",\"1\",\"0\",\"1\",\"0\"],[\"1\",\"1\",\"0\",\"0\",\"0\"],[\"0\",\"0\",\"0\",\"0\",\"0\"]]", "output": "1"},
            {"input": "grid = [[\"1\",\"1\",\"0\",\"0\",\"0\"],[\"1\",\"1\",\"0\",\"0\",\"0\"],[\"0\",\"0\",\"1\",\"0\",\"0\"],[\"0\",\"0\",\"0\",\"1\",\"1\"]]", "output": "3"}
        ],
        starter_code={
            "python": "class Solution:\n    def numIslands(self, grid: list[list[str]]) -> int:\n        return 0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int numIslands(vector<vector<char>>& grid) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int numIslands(char[][] grid) {\n        return 0;\n    }\n}",
            "javascript": "var numIslands = function(grid) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[[[\"1\",\"1\",\"1\",\"1\",\"0\"],[\"1\",\"1\",\"0\",\"1\",\"0\"],[\"1\",\"1\",\"0\",\"0\",\"0\"],[\"0\",\"0\",\"0\",\"0\",\"0\"]]]", "expected_output": "1", "is_hidden": False},
            {"input": "[[[\"1\",\"1\",\"0\",\"0\",\"0\"],[\"1\",\"1\",\"0\",\"0\",\"0\"],[\"0\",\"0\",\"1\",\"0\",\"0\"],[\"0\",\"0\",\"0\",\"1\",\"1\"]]]", "expected_output": "3", "is_hidden": False},
            {"input": "[[[\"0\",\"0\"],[\"0\",\"0\"]]]", "expected_output": "0", "is_hidden": True}
        ],
        hints=[
            "Each island corresponds to a connected component of `'1'` cells.",
            "Scan every cell; whenever you see `'1'`, increment the count and run DFS or BFS.",
            "Mark visited land cells as `'0'` to avoid revisiting them.",
            "Check all 4 orthogonal neighbors inside grid bounds."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def numIslands(self, grid: list[list[str]]) -> int:\n"
            "        if not grid:\n"
            "            return 0\n"
            "        rows, cols = len(grid), len(grid[0])\n"
            "        count = 0\n"
            "        def dfs(r, c):\n"
            "            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':\n"
            "                return\n"
            "            grid[r][c] = '0'\n"
            "            dfs(r + 1, c)\n"
            "            dfs(r - 1, c)\n"
            "            dfs(r, c + 1)\n"
            "            dfs(r, c - 1)\n"
            "        for r in range(rows):\n"
            "            for c in range(cols):\n"
            "                if grid[r][c] == '1':\n"
            "                    count += 1\n"
            "                    dfs(r, c)\n"
            "        return count"
        ),
        solution_explanation="Flood-fill each unvisited `'1'` cell via DFS/BFS to sink its connected component and count components.",
        optimal_time="O(m * n)",
        optimal_space="O(m * n)",
        estimated_time="20 min",
        acceptance_rate=59.8
    ),
    make_problem(
        leetcode_id=207,
        company="Amazon",
        slug="course-schedule",
        title="Course Schedule",
        difficulty="Medium",
        topics=["Graphs", "Topological Sort", "BFS", "DFS"],
        description=(
            "There are a total of `numCourses` courses you have to take, labeled from `0` to `numCourses - 1`. You are given an array `prerequisites` where `prerequisites[i] = [a_i, b_i]` indicates that you **must** take course `b_i` first if you want to take course `a_i`.\n\n"
            "Return `true` if you can finish all courses. Otherwise, return `false`."
        ),
        constraints=["1 <= numCourses <= 2000", "0 <= prerequisites.length <= 5000", "prerequisites[i].length == 2", "All the pairs prerequisites[i] are unique."],
        examples=[
            {"input": "numCourses = 2, prerequisites = [[1,0]]", "output": "true", "explanation": "Take course 0 then course 1."},
            {"input": "numCourses = 2, prerequisites = [[1,0],[0,1]]", "output": "false", "explanation": "Cycle between 0 and 1."}
        ],
        starter_code={
            "python": "class Solution:\n    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:\n        return False\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {\n        return false;\n    }\n};",
            "java": "class Solution {\n    public boolean canFinish(int numCourses, int[][] prerequisites) {\n        return false;\n    }\n}",
            "javascript": "var canFinish = function(numCourses, prerequisites) {\n    return false;\n};"
        },
        test_cases=[
            {"input": "[2, [[1, 0]]]", "expected_output": "true", "is_hidden": False},
            {"input": "[2, [[1, 0], [0, 1]]]", "expected_output": "false", "is_hidden": False},
            {"input": "[4, [[1, 0], [2, 1], [3, 2]]]", "expected_output": "true", "is_hidden": True}
        ],
        hints=[
            "Model courses as nodes and prerequisites `[a, b]` as directed edges `b -> a`.",
            "You can finish all courses if and only if the directed graph is a DAG (has no cycle).",
            "Use Kahn's topological sort: track `indegree` of each node and start BFS from all nodes with `indegree == 0`.",
            "Count how many nodes are popped; return `taken == numCourses`."
        ],
        solution_code_py=(
            "from collections import deque\n"
            "class Solution:\n"
            "    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:\n"
            "        adj = [[] for _ in range(numCourses)]\n"
            "        indeg = [0] * numCourses\n"
            "        for a, b in prerequisites:\n"
            "            adj[b].append(a)\n"
            "            indeg[a] += 1\n"
            "        q = deque(i for i in range(numCourses) if indeg[i] == 0)\n"
            "        taken = 0\n"
            "        while q:\n"
            "            u = q.popleft()\n"
            "            taken += 1\n"
            "            for v in adj[u]:\n"
            "                indeg[v] -= 1\n"
            "                if indeg[v] == 0:\n"
            "                    q.append(v)\n"
            "        return taken == numCourses"
        ),
        solution_explanation="Kahn's BFS topological sort detects cycles by checking whether all `numCourses` vertices reach zero in-degree.",
        optimal_time="O(V + E)",
        optimal_space="O(V + E)",
        estimated_time="20 min",
        acceptance_rate=47.3
    ),
    make_problem(
        leetcode_id=5,
        company="Amazon",
        slug="longest-palindromic-substring",
        title="Longest Palindromic Substring",
        difficulty="Medium",
        topics=["Strings", "Two Pointers", "Dynamic Programming"],
        description="Given a string `s`, return the **longest palindromic substring** in `s`.",
        constraints=["1 <= s.length <= 1000", "s consist of only digits and English letters."],
        examples=[
            {"input": "s = \"babad\"", "output": "\"bab\"", "explanation": "\"aba\" is also a valid answer."},
            {"input": "s = \"cbbd\"", "output": "\"bb\""}
        ],
        starter_code={
            "python": "class Solution:\n    def longestPalindrome(self, s: str) -> str:\n        return \"\"\n",
            "cpp": "#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    string longestPalindrome(string s) {\n        return \"\";\n    }\n};",
            "java": "class Solution {\n    public String longestPalindrome(String s) {\n        return \"\";\n    }\n}",
            "javascript": "var longestPalindrome = function(s) {\n    return \"\";\n};"
        },
        test_cases=[
            {"input": "[\"babad\"]", "expected_output": "bab", "is_hidden": False},
            {"input": "[\"cbbd\"]", "expected_output": "bb", "is_hidden": False},
            {"input": "[\"a\"]", "expected_output": "a", "is_hidden": True}
        ],
        hints=[
            "Every palindrome mirrors around a center (either a single character for odd length or between two characters for even length).",
            "Try expanding outward from each of the `2n - 1` possible centers.",
            "Keep track of the longest `[best_l, best_r]` bounds discovered.",
            "Expanding around centers uses O(n^2) time and O(1) extra space."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def longestPalindrome(self, s: str) -> str:\n"
            "        best_l, best_r = 0, 0\n"
            "        def expand(l, r):\n"
            "            while l >= 0 and r < len(s) and s[l] == s[r]:\n"
            "                l -= 1\n"
            "                r += 1\n"
            "            return l + 1, r - 1\n"
            "        for i in range(len(s)):\n"
            "            for l0, r0 in ((i, i), (i, i + 1)):\n"
            "                l, r = expand(l0, r0)\n"
            "                if r - l > best_r - best_l:\n"
            "                    best_l, best_r = l, r\n"
            "        return s[best_l:best_r + 1]"
        ),
        solution_explanation="Expand around all `2n - 1` odd and even centers to find the longest palindrome in O(n^2) time and O(1) space.",
        optimal_time="O(n^2)",
        optimal_space="O(1)",
        estimated_time="20 min",
        acceptance_rate=34.2
    ),
    make_problem(
        leetcode_id=2100,
        company="Amazon",
        slug="find-good-days-to-rob-the-bank",
        title="Find Good Days to Rob the Bank",
        difficulty="Medium",
        topics=["Arrays", "Dynamic Programming", "Prefix Sum"],
        description=(
            "You and a gang of thieves are planning on robbing a bank. You are given a **0-indexed** integer array `security`, where `security[i]` is the number of guards on duty on the `i`-th day. The days are numbered starting from `0`. You are also given an integer `time`.\n\n"
            "The `i`-th day is a **good day** to rob the bank if:\n"
            "1. There are at least `time` days before and after the `i`-th day,\n"
            "2. The number of guards at the bank for the `time` days **before** `i` are **non-increasing** (`security[i - time] >= ... >= security[i]`),\n"
            "3. The number of guards at the bank for the `time` days **after** `i` are **non-decreasing** (`security[i] <= ... <= security[i + time]`).\n\n"
            "Return a list of **all** days (0-indexed) that are good days to rob the bank. The order that the days are returned in does **not** matter."
        ),
        constraints=["1 <= security.length <= 10^5", "0 <= security[i], time <= 10^5"],
        examples=[
            {"input": "security = [5,3,3,3,5,6,2], time = 2", "output": "[2,3]"},
            {"input": "security = [1,1,1,1,1], time = 0", "output": "[0,1,2,3,4]"}
        ],
        starter_code={
            "python": "class Solution:\n    def goodDaysToRobBank(self, security: list[int], time: int) -> list[int]:\n        return []\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    vector<int> goodDaysToRobBank(vector<int>& security, int time) {\n        return {};\n    }\n};",
            "java": "import java.util.*;\nclass Solution {\n    public List<Integer> goodDaysToRobBank(int[] security, int time) {\n        return new ArrayList<>();\n    }\n}",
            "javascript": "var goodDaysToRobBank = function(security, time) {\n    return [];\n};"
        },
        test_cases=[
            {"input": "[[5, 3, 3, 3, 5, 6, 2], 2]", "expected_output": "[2, 3]", "is_hidden": False},
            {"input": "[[1, 1, 1, 1, 1], 0]", "expected_output": "[0, 1, 2, 3, 4]", "is_hidden": False},
            {"input": "[[1, 2, 3, 4, 5, 6], 2]", "expected_output": "[]", "is_hidden": True}
        ],
        hints=[
            "Precompute for every index `i` how many consecutive non-increasing days end at `i` (`left[i]`).",
            "Precompute how many consecutive non-decreasing days start at `i` (`right[i]`).",
            "`left[i] = left[i-1] + 1` if `security[i] <= security[i-1]` else `0`.",
            "Day `i` is valid if `left[i] >= time` and `right[i] >= time`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def goodDaysToRobBank(self, security: list[int], time: int) -> list[int]:\n"
            "        n = len(security)\n"
            "        left = [0] * n\n"
            "        right = [0] * n\n"
            "        for i in range(1, n):\n"
            "            if security[i] <= security[i - 1]:\n"
            "                left[i] = left[i - 1] + 1\n"
            "        for i in range(n - 2, -1, -1):\n"
            "            if security[i] <= security[i + 1]:\n"
            "                right[i] = right[i + 1] + 1\n"
            "        return [i for i in range(time, n - time) if left[i] >= time and right[i] >= time]"
        ),
        solution_explanation="Precompute prefix non-increasing streaks and suffix non-decreasing streaks in two linear passes.",
        optimal_time="O(n)",
        optimal_space="O(n)",
        estimated_time="20 min",
        acceptance_rate=49.5
    ),
    make_problem(
        leetcode_id=55,
        company="Amazon",
        slug="jump-game",
        title="Jump Game",
        difficulty="Medium",
        topics=["Arrays", "Greedy", "Dynamic Programming"],
        description=(
            "You are given an integer array `nums`. You are initially positioned at the array's **first index**, and each element in the array represents your maximum jump length at that position.\n\n"
            "Return `true` if you can reach the last index, or `false` otherwise."
        ),
        constraints=["1 <= nums.length <= 10^4", "0 <= nums[i] <= 10^5"],
        examples=[
            {"input": "nums = [2,3,1,1,4]", "output": "true", "explanation": "Jump 1 step from 0 to 1, then 3 steps to the last index."},
            {"input": "nums = [3,2,1,0,4]", "output": "false", "explanation": "You always arrive at index 3 whose max jump is 0."}
        ],
        starter_code={
            "python": "class Solution:\n    def canJump(self, nums: list[int]) -> bool:\n        return False\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    bool canJump(vector<int>& nums) {\n        return false;\n    }\n};",
            "java": "class Solution {\n    public boolean canJump(int[] nums) {\n        return false;\n    }\n}",
            "javascript": "var canJump = function(nums) {\n    return false;\n};"
        },
        test_cases=[
            {"input": "[[2, 3, 1, 1, 4]]", "expected_output": "true", "is_hidden": False},
            {"input": "[[3, 2, 1, 0, 4]]", "expected_output": "false", "is_hidden": False},
            {"input": "[[0]]", "expected_output": "true", "is_hidden": True}
        ],
        hints=[
            "Track the `farthest` index reachable as you iterate left to right.",
            "If at any index `i`, `i > farthest`, you are stranded and must return `False`.",
            "Update `farthest = max(farthest, i + nums[i])`.",
            "Alternatively, walk backwards shifting the `goal` post whenever `i + nums[i] >= goal`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def canJump(self, nums: list[int]) -> bool:\n"
            "        farthest = 0\n"
            "        for i, jump in enumerate(nums):\n"
            "            if i > farthest:\n"
            "                return False\n"
            "            farthest = max(farthest, i + jump)\n"
            "        return True"
        ),
        solution_explanation="Greedy reachability invariant tracks the maximum reachable index in one linear pass.",
        optimal_time="O(n)",
        optimal_space="O(1)",
        estimated_time="15 min",
        acceptance_rate=38.8
    ),
    make_problem(
        leetcode_id=62,
        company="Amazon",
        slug="unique-paths",
        title="Unique Paths",
        difficulty="Medium",
        topics=["Dynamic Programming", "Math"],
        description=(
            "There is a robot on an `m x n` grid. The robot is initially located at the **top-left corner** (`grid[0][0]`). The robot tries to move to the **bottom-right corner** (`grid[m - 1][n - 1]`). The robot can only move either down or right at any point in time.\n\n"
            "Given the two integers `m` and `n`, return the number of possible unique paths that the robot can take to reach the bottom-right corner."
        ),
        constraints=["1 <= m, n <= 100"],
        examples=[
            {"input": "m = 3, n = 7", "output": "28"},
            {"input": "m = 3, n = 2", "output": "3"}
        ],
        starter_code={
            "python": "class Solution:\n    def uniquePaths(self, m: int, n: int) -> int:\n        return 0\n",
            "cpp": "class Solution {\npublic:\n    int uniquePaths(int m, int n) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int uniquePaths(int m, int n) {\n        return 0;\n    }\n}",
            "javascript": "var uniquePaths = function(m, n) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[3, 7]", "expected_output": "28", "is_hidden": False},
            {"input": "[3, 2]", "expected_output": "3", "is_hidden": False},
            {"input": "[1, 1]", "expected_output": "1", "is_hidden": True}
        ],
        hints=[
            "To reach cell `(r, c)`, the robot must come from `(r - 1, c)` or `(r, c - 1)`.",
            "Thus `dp[r][c] = dp[r - 1][c] + dp[r][c - 1]`.",
            "You can optimize space to a single 1D row of length `n`: `row[c] += row[c - 1]`.",
            "Combinatorially, it is also `C(m + n - 2, m - 1)`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def uniquePaths(self, m: int, n: int) -> int:\n"
            "        row = [1] * n\n"
            "        for _ in range(1, m):\n"
            "            for c in range(1, n):\n"
            "                row[c] += row[c - 1]\n"
            "        return row[-1]"
        ),
        solution_explanation="1D space-optimized dynamic programming accumulates path counts row by row in O(m * n) time and O(n) space.",
        optimal_time="O(m * n)",
        optimal_space="O(n)",
        estimated_time="15 min",
        acceptance_rate=64.7
    ),
    make_problem(
        leetcode_id=146,
        company="Amazon",
        slug="lru-cache",
        title="LRU Cache",
        difficulty="Medium",
        topics=["Linked Lists", "Hash Table", "Design"],
        description=(
            "Design a data structure that follows the constraints of a **Least Recently Used (LRU) cache**.\n\n"
            "Implement the `LRUCache` class:\n"
            "- `LRUCache(int capacity)` Initialize the LRU cache with positive size `capacity`.\n"
            "- `int get(int key)` Return the value of the `key` if the key exists, otherwise return `-1`.\n"
            "- `void put(int key, int value)` Update the value of the `key` if the key exists. Otherwise, add the `key-value` pair to the cache. If the number of keys exceeds the `capacity` from this operation, **evict** the least recently used key.\n\n"
            "The functions `get` and `put` must each run in **O(1)** average time complexity."
        ),
        constraints=["1 <= capacity <= 3000", "0 <= key <= 10^4", "0 <= value <= 10^5", "At most 2 * 10^5 calls will be made to get and put."],
        examples=[
            {
                "input": "[\"LRUCache\",\"put\",\"put\",\"get\",\"put\",\"get\",\"put\",\"get\",\"get\",\"get\"]\n[[2],[1,1],[2,2],[1],[3,3],[2],[4,4],[1],[3],[4]]",
                "output": "[null,null,null,1,null,-1,null,-1,3,4]"
            }
        ],
        starter_code={
            "python": "class LRUCache:\n    def __init__(self, capacity: int):\n        pass\n\n    def get(self, key: int) -> int:\n        return -1\n\n    def put(self, key: int, value: int) -> None:\n        pass\n",
            "cpp": "class LRUCache {\npublic:\n    LRUCache(int capacity) {}\n    int get(int key) { return -1; }\n    void put(int key, int value) {}\n};",
            "java": "class LRUCache {\n    public LRUCache(int capacity) {}\n    public int get(int key) { return -1; }\n    public void put(int key, int value) {}\n}",
            "javascript": "var LRUCache = function(capacity) {};\nLRUCache.prototype.get = function(key) { return -1; };\nLRUCache.prototype.put = function(key, value) {};"
        },
        test_cases=[
            {
                "input": "[[\"LRUCache\", \"put\", \"put\", \"get\", \"put\", \"get\", \"put\", \"get\", \"get\", \"get\"], [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]]",
                "expected_output": "[null, null, null, 1, null, -1, null, -1, 3, 4]",
                "is_hidden": False
            }
        ],
        hints=[
            "You need O(1) lookup by key AND O(1) recency reordering/eviction.",
            "Pair a Hash Map (`key -> node`) with a Doubly Linked List using dummy `head` and `tail` nodes.",
            "On `get` or `put` of an existing key, unlink the node and move it to the most-recent end.",
            "If capacity is exceeded after `put`, evict the node at the least-recent end and delete it from the map."
        ],
        solution_code_py=(
            "class _Node:\n"
            "    def __init__(self, k=0, v=0):\n"
            "        self.k, self.v = k, v\n"
            "        self.prev = self.next = None\n\n"
            "class LRUCache:\n"
            "    def __init__(self, capacity: int):\n"
            "        self.cap = capacity\n"
            "        self.map = {}\n"
            "        self.head, self.tail = _Node(), _Node()\n"
            "        self.head.next, self.tail.prev = self.tail, self.head\n\n"
            "    def _remove(self, node):\n"
            "        node.prev.next = node.next\n"
            "        node.next.prev = node.prev\n\n"
            "    def _add_front(self, node):\n"
            "        node.next = self.head.next\n"
            "        node.prev = self.head\n"
            "        self.head.next.prev = node\n"
            "        self.head.next = node\n\n"
            "    def get(self, key: int) -> int:\n"
            "        if key not in self.map:\n"
            "            return -1\n"
            "        node = self.map[key]\n"
            "        self._remove(node)\n"
            "        self._add_front(node)\n"
            "        return node.v\n\n"
            "    def put(self, key: int, value: int) -> None:\n"
            "        if key in self.map:\n"
            "            self._remove(self.map[key])\n"
            "        node = _Node(key, value)\n"
            "        self.map[key] = node\n"
            "        self._add_front(node)\n"
            "        if len(self.map) > self.cap:\n"
            "            lru = self.tail.prev\n"
            "            self._remove(lru)\n"
            "            del self.map[lru.k]"
        ),
        solution_explanation="Hash Map + Doubly Linked List with sentinel head/tail enables O(1) `get` and `put` operations.",
        optimal_time="O(1) per op",
        optimal_space="O(capacity)",
        estimated_time="30 min",
        acceptance_rate=43.2
    ),

    # ==================== AMAZON HARD ====================
    make_problem(
        leetcode_id=719,
        company="Amazon",
        slug="find-k-th-smallest-pair-distance",
        title="Find K-th Smallest Pair Distance",
        difficulty="Hard",
        topics=["Arrays", "Binary Search", "Two Pointers", "Sorting"],
        description=(
            "The **distance of a pair** of integers `a` and `b` is defined as the absolute difference between `a` and `b`.\n\n"
            "Given an integer array `nums` and an integer `k`, return the `k`-th smallest **distance among all the pairs** `nums[i]` and `nums[j]` where `0 <= i < j < nums.length`."
        ),
        constraints=["n == nums.length", "2 <= n <= 10^4", "0 <= nums[i] <= 10^6", "1 <= k <= n * (n - 1) / 2"],
        examples=[
            {"input": "nums = [1,3,1], k = 1", "output": "0", "explanation": "Pairs: (1,3)->2, (1,1)->0, (3,1)->2. 1st smallest is 0."},
            {"input": "nums = [1,6,1], k = 3", "output": "5"}
        ],
        starter_code={
            "python": "class Solution:\n    def smallestDistancePair(self, nums: list[int], k: int) -> int:\n        return 0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    int smallestDistancePair(vector<int>& nums, int k) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int smallestDistancePair(int[] nums, int k) {\n        return 0;\n    }\n}",
            "javascript": "var smallestDistancePair = function(nums, k) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[[1, 3, 1], 1]", "expected_output": "0", "is_hidden": False},
            {"input": "[[1, 1, 1], 2]", "expected_output": "0", "is_hidden": False},
            {"input": "[[1, 6, 1], 3]", "expected_output": "5", "is_hidden": True}
        ],
        hints=[
            "Notice that pair distances lie in `[0, max(nums) - min(nums)]`.",
            "Sort `nums` first, then binary search on the answer distance `mid`.",
            "For a candidate distance `mid`, count how many pairs have `nums[r] - nums[l] <= mid` in O(n) using two pointers.",
            "Find the smallest `mid` such that `count_pairs(mid) >= k`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def smallestDistancePair(self, nums: list[int], k: int) -> int:\n"
            "        nums.sort()\n"
            "        def count_le(dist):\n"
            "            cnt = 0\n"
            "            l = 0\n"
            "            for r in range(len(nums)):\n"
            "                while nums[r] - nums[l] > dist:\n"
            "                    l += 1\n"
            "                cnt += r - l\n"
            "            return cnt\n"
            "        lo, hi = 0, nums[-1] - nums[0]\n"
            "        while lo < hi:\n"
            "            mid = (lo + hi) // 2\n"
            "            if count_le(mid) >= k:\n"
            "                hi = mid\n"
            "            else:\n"
            "                lo = mid + 1\n"
            "        return lo"
        ),
        solution_explanation="Sort `nums`, binary search on the distance value, and count pairs within distance `mid` using a sliding window.",
        optimal_time="O(n log n + n log W)",
        optimal_space="O(1)",
        estimated_time="30 min",
        acceptance_rate=45.4
    ),
    make_problem(
        leetcode_id=4,
        company="Amazon",
        slug="median-of-two-sorted-arrays",
        title="Median of Two Sorted Arrays",
        difficulty="Hard",
        topics=["Arrays", "Binary Search", "Divide and Conquer"],
        description=(
            "Given two sorted arrays `nums1` and `nums2` of size `m` and `n` respectively, return **the median** of the two sorted arrays.\n\n"
            "The overall run time complexity should be `O(log (m+n))`."
        ),
        constraints=["nums1.length == m", "nums2.length == n", "0 <= m, n <= 1000", "1 <= m + n <= 2000", "-10^6 <= nums1[i], nums2[i] <= 10^6"],
        examples=[
            {"input": "nums1 = [1,3], nums2 = [2]", "output": "2.00000"},
            {"input": "nums1 = [1,2], nums2 = [3,4]", "output": "2.50000"}
        ],
        starter_code={
            "python": "class Solution:\n    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:\n        return 0.0\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    double findMedianSortedArrays(vector<int>& nums1, vector<int>& nums2) {\n        return 0.0;\n    }\n};",
            "java": "class Solution {\n    public double findMedianSortedArrays(int[] nums1, int[] nums2) {\n        return 0.0;\n    }\n}",
            "javascript": "var findMedianSortedArrays = function(nums1, nums2) {\n    return 0.0;\n};"
        },
        test_cases=[
            {"input": "[[1, 3], [2]]", "expected_output": "2.0", "is_hidden": False},
            {"input": "[[1, 2], [3, 4]]", "expected_output": "2.5", "is_hidden": False},
            {"input": "[[], [1]]", "expected_output": "1.0", "is_hidden": True}
        ],
        hints=[
            "Binary search on the partition index `i` of the smaller array `A`.",
            "The partition of `B` is forced: `j = (m + n + 1) // 2 - i`.",
            "A valid partition satisfies `A[i-1] <= B[j]` and `B[j-1] <= A[i]` (using `-inf`/`+inf` sentinels at boundaries).",
            "Once valid, return `max(left)` if total length is odd, or `(max(left) + min(right)) / 2` if even."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:\n"
            "        A, B = nums1, nums2\n"
            "        if len(A) > len(B):\n"
            "            A, B = B, A\n"
            "        m, n = len(A), len(B)\n"
            "        half = (m + n + 1) // 2\n"
            "        lo, hi = 0, m\n"
            "        while lo <= hi:\n"
            "            i = (lo + hi) // 2\n"
            "            j = half - i\n"
            "            a_left = A[i - 1] if i > 0 else float('-inf')\n"
            "            a_right = A[i] if i < m else float('inf')\n"
            "            b_left = B[j - 1] if j > 0 else float('-inf')\n"
            "            b_right = B[j] if j < n else float('inf')\n"
            "            if a_left <= b_right and b_left <= a_right:\n"
            "                if (m + n) % 2 == 1:\n"
            "                    return float(max(a_left, b_left))\n"
            "                return (max(a_left, b_left) + min(a_right, b_right)) / 2.0\n"
            "            elif a_left > b_right:\n"
            "                hi = i - 1\n"
            "            else:\n"
            "                lo = i + 1\n"
            "        return 0.0"
        ),
        solution_explanation="Binary search the partition cut on the smaller array to balance left/right halves in O(log min(m, n)) time.",
        optimal_time="O(log(min(m, n)))",
        optimal_space="O(1)",
        estimated_time="35 min",
        acceptance_rate=41.5
    ),
    make_problem(
        leetcode_id=23,
        company="Amazon",
        slug="merge-k-sorted-lists",
        title="Merge k Sorted Lists",
        difficulty="Hard",
        topics=["Linked Lists", "Heap", "Divide and Conquer"],
        description=(
            "You are given an array of `k` linked-lists `lists`, each linked-list is sorted in ascending order.\n\n"
            "Merge all the linked-lists into one sorted linked-list and return it."
        ),
        constraints=["k == lists.length", "0 <= k <= 10^4", "0 <= lists[i].length <= 500", "-10^4 <= lists[i][j] <= 10^4"],
        examples=[
            {"input": "lists = [[1,4,5],[1,3,4],[2,6]]", "output": "[1,1,2,3,4,4,5,6]"},
            {"input": "lists = []", "output": "[]"}
        ],
        starter_code={
            "python": "class Solution:\n    def mergeKLists(self, lists: list):\n        return None\n",
            "cpp": "#include <vector>\nusing namespace std;\n\nclass Solution {\npublic:\n    ListNode* mergeKLists(vector<ListNode*>& lists) {\n        return nullptr;\n    }\n};",
            "java": "class Solution {\n    public ListNode mergeKLists(ListNode[] lists) {\n        return null;\n    }\n}",
            "javascript": "var mergeKLists = function(lists) {\n    return null;\n};"
        },
        test_cases=[
            {"input": "[[[1, 4, 5], [1, 3, 4], [2, 6]]]", "expected_output": "[1, 1, 2, 3, 4, 4, 5, 6]", "is_hidden": False},
            {"input": "[[]]", "expected_output": "[]", "is_hidden": False},
            {"input": "[[[]]]", "expected_output": "[]", "is_hidden": True}
        ],
        hints=[
            "Avoid merging lists one by one in O(kN) time.",
            "Use a Min-Heap holding the current head node of each non-empty list (include a tie-breaker index in Python tuples).",
            "Pop the smallest node, append to the result, and push `node.next` if it exists.",
            "Alternatively, pairwise merge lists (divide and conquer) in O(N log k) time."
        ],
        solution_code_py=(
            "import heapq\n"
            "class Solution:\n"
            "    def mergeKLists(self, lists: list):\n"
            "        h = []\n"
            "        for i, node in enumerate(lists):\n"
            "            if node:\n"
            "                heapq.heappush(h, (node.val, i, node))\n"
            "        dummy = ListNode()\n"
            "        tail = dummy\n"
            "        while h:\n"
            "            val, idx, node = heapq.heappop(h)\n"
            "            tail.next = node\n"
            "            tail = tail.next\n"
            "            if node.next:\n"
            "                heapq.heappush(h, (node.next.val, idx, node.next))\n"
            "        return dummy.next"
        ),
        solution_explanation="Maintain a size-`k` min-heap over list heads to extract the global minimum node at each step in O(N log k) time.",
        optimal_time="O(N log k)",
        optimal_space="O(k)",
        estimated_time="30 min",
        acceptance_rate=54.2
    ),
    make_problem(
        leetcode_id=295,
        company="Amazon",
        slug="find-median-from-data-stream",
        title="Find Median from Data Stream",
        difficulty="Hard",
        topics=["Heap", "Design", "Sorting"],
        description=(
            "The **median** is the middle value in an ordered integer list. If the size of the list is even, there is no middle value, and the median is the mean of the two middle values.\n\n"
            "Implement the `MedianFinder` class:\n"
            "- `MedianFinder()` initializes the `MedianFinder` object.\n"
            "- `void addNum(int num)` adds the integer `num` from the data stream to the data structure.\n"
            "- `double findMedian()` returns the median of all elements so far."
        ),
        constraints=["-10^5 <= num <= 10^5", "There will be at least one element before calling findMedian.", "At most 5 * 10^4 calls will be made to addNum and findMedian."],
        examples=[
            {
                "input": "[\"MedianFinder\",\"addNum\",\"addNum\",\"findMedian\",\"addNum\",\"findMedian\"]\n[[],[1],[2],[],[3],[]]",
                "output": "[null,null,null,1.5,null,2.0]"
            }
        ],
        starter_code={
            "python": "class MedianFinder:\n    def __init__(self):\n        pass\n\n    def addNum(self, num: int) -> None:\n        pass\n\n    def findMedian(self) -> float:\n        return 0.0\n",
            "cpp": "class MedianFinder {\npublic:\n    MedianFinder() {}\n    void addNum(int num) {}\n    double findMedian() { return 0.0; }\n};",
            "java": "class MedianFinder {\n    public MedianFinder() {}\n    public void addNum(int num) {}\n    public double findMedian() { return 0.0; }\n}",
            "javascript": "var MedianFinder = function() {};\nMedianFinder.prototype.addNum = function(num) {};\nMedianFinder.prototype.findMedian = function() { return 0.0; };"
        },
        test_cases=[
            {
                "input": "[[\"MedianFinder\", \"addNum\", \"addNum\", \"findMedian\", \"addNum\", \"findMedian\"], [[], [1], [2], [], [3], []]]",
                "expected_output": "[null, null, null, 1.5, null, 2.0]",
                "is_hidden": False
            }
        ],
        hints=[
            "Split the stream into two balanced halves: `small` (lower half) and `large` (upper half).",
            "Use a Max-Heap for `small` and a Min-Heap for `large`.",
            "Keep `len(small) == len(large)` or `len(small) == len(large) + 1` and ensure `max(small) <= min(large)`.",
            "Median is either `-small[0]` or `(-small[0] + large[0]) / 2.0`."
        ],
        solution_code_py=(
            "import heapq\n"
            "class MedianFinder:\n"
            "    def __init__(self):\n"
            "        self.small = []  # max-heap via negation\n"
            "        self.large = []  # min-heap\n\n"
            "    def addNum(self, num: int) -> None:\n"
            "        heapq.heappush(self.small, -num)\n"
            "        heapq.heappush(self.large, -heapq.heappop(self.small))\n"
            "        if len(self.large) > len(self.small):\n"
            "            heapq.heappush(self.small, -heapq.heappop(self.large))\n\n"
            "    def findMedian(self) -> float:\n"
            "        if len(self.small) > len(self.large):\n"
            "            return float(-self.small[0])\n"
            "        return (-self.small[0] + self.large[0]) / 2.0"
        ),
        solution_explanation="Two balanced heaps (max-heap for lower half, min-heap for upper half) support O(log n) `addNum` and O(1) `findMedian`.",
        optimal_time="O(log n) add / O(1) find",
        optimal_space="O(n)",
        estimated_time="30 min",
        acceptance_rate=52.3
    ),
    make_problem(
        leetcode_id=818,
        company="Amazon",
        slug="race-car",
        title="Race Car",
        difficulty="Hard",
        topics=["Dynamic Programming", "BFS"],
        description=(
            "Your car starts at position `0` and speed `+1` on an infinite number line. Your car can go into negative positions. Your car drives automatically according to a sequence of instructions `'A'` (accelerate) and `'R'` (reverse):\n"
            "- When you get an instruction `'A'`, your car does: `position += speed`, `speed *= 2`.\n"
            "- When you get an instruction `'R'`, your car does: if your speed is positive then `speed = -1`, otherwise `speed = 1`. Your position stays the same.\n\n"
            "Given a target position `target`, return the length of the shortest sequence of instructions to get there."
        ),
        constraints=["1 <= target <= 10^4"],
        examples=[
            {"input": "target = 3", "output": "2", "explanation": "\"AA\": 0 -> 1 -> 3."},
            {"input": "target = 6", "output": "5", "explanation": "\"AAARA\": 0 -> 1 -> 3 -> 7 -> 7 -> 6."}
        ],
        starter_code={
            "python": "class Solution:\n    def racecar(self, target: int) -> int:\n        return 0\n",
            "cpp": "class Solution {\npublic:\n    int racecar(int target) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int racecar(int target) {\n        return 0;\n    }\n}",
            "javascript": "var racecar = function(target) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[3]", "expected_output": "2", "is_hidden": False},
            {"input": "[6]", "expected_output": "5", "is_hidden": False},
            {"input": "[5]", "expected_output": "7", "is_hidden": True}
        ],
        hints=[
            "Think of `(position, speed)` as graph states and shortest instructions as BFS.",
            "Or use DP: let `dp[t]` be minimum steps to reach `t` starting at 0 with speed +1.",
            "Either accelerate `k` times until `2^k - 1 >= t` (exact match, or overshoot and reverse `dp[2^k - 1 - t]`), or stop short at `2^(k-1) - 1`, reverse, go back `m` steps, reverse again, and solve `dp[t - (2^(k-1) - 1) + (2^m - 1)]`.",
            "DP solves `1 <= target <= 10^4` cleanly and fast."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def racecar(self, target: int) -> int:\n"
            "        dp = [0] * (target + 1)\n"
            "        for t in range(1, target + 1):\n"
            "            k = t.bit_length()\n"
            "            if t == (1 << k) - 1:\n"
            "                dp[t] = k\n"
            "                continue\n"
            "            dp[t] = k + 1 + dp[(1 << k) - 1 - t]\n"
            "            for m in range(k - 1):\n"
            "                dist = (1 << (k - 1)) - (1 << m)\n"
            "                dp[t] = min(dp[t], (k - 1) + 1 + m + 1 + dp[t - dist])\n"
            "        return dp[target]"
        ),
        solution_explanation="Dynamic programming considers overshooting past `target` or reversing before `target` for `m` backward steps.",
        optimal_time="O(T log T)",
        optimal_space="O(T)",
        estimated_time="35 min",
        acceptance_rate=43.8
    ),
    make_problem(
        leetcode_id=32,
        company="Amazon",
        slug="longest-valid-parentheses",
        title="Longest Valid Parentheses",
        difficulty="Hard",
        topics=["Strings", "Stack", "Dynamic Programming"],
        description=(
            "Given a string containing just the characters `'('` and `')'`, return the length of the longest valid (well-formed) parentheses substring."
        ),
        constraints=["0 <= s.length <= 3 * 10^4", "s[i] is '(' or ')'."],
        examples=[
            {"input": "s = \"(()\"", "output": "2", "explanation": "Longest valid substring is \"()\"."},
            {"input": "s = \")()())\"", "output": "4", "explanation": "Longest valid substring is \"()()\"."}
        ],
        starter_code={
            "python": "class Solution:\n    def longestValidParentheses(self, s: str) -> int:\n        return 0\n",
            "cpp": "#include <string>\nusing namespace std;\n\nclass Solution {\npublic:\n    int longestValidParentheses(string s) {\n        return 0;\n    }\n};",
            "java": "class Solution {\n    public int longestValidParentheses(String s) {\n        return 0;\n    }\n}",
            "javascript": "var longestValidParentheses = function(s) {\n    return 0;\n};"
        },
        test_cases=[
            {"input": "[\"(()\"]", "expected_output": "2", "is_hidden": False},
            {"input": "[\")()())\"]", "expected_output": "4", "is_hidden": False},
            {"input": "[\"\"]", "expected_output": "0", "is_hidden": True}
        ],
        hints=[
            "Store indices on the stack instead of characters.",
            "Initialize the stack with `-1` as a sentinel base index before the start of any valid window.",
            "Push index `i` for `'('`. For `')'`, pop the top; if the stack becomes empty, push `i` as the new base.",
            "Otherwise the current valid length is `i - stack[-1]`."
        ],
        solution_code_py=(
            "class Solution:\n"
            "    def longestValidParentheses(self, s: str) -> int:\n"
            "        stack = [-1]\n"
            "        best = 0\n"
            "        for i, ch in enumerate(s):\n"
            "            if ch == '(':\n"
            "                stack.append(i)\n"
            "            else:\n"
            "                stack.pop()\n"
            "                if not stack:\n"
            "                    stack.append(i)\n"
            "                else:\n"
            "                    best = max(best, i - stack[-1])\n"
            "        return best"
        ),
        solution_explanation="Maintain an index stack seeded with `-1` to measure valid parentheses spans in one linear pass.",
        optimal_time="O(n)",
        optimal_space="O(n)",
        estimated_time="30 min",
        acceptance_rate=34.8
    ),
]
