from backend.runner import execute_code

# 1. Python Security check
sec_res = execute_code("python", "import os\nclass Solution:\n    def missingNumber(self, nums): return 0", [{"input": "[[0,1]]", "expected_output": "2"}], "missing-number")
assert sec_res["status"] == "Compile Error", sec_res

# 2. Unsupported language check (JavaScript removed)
js_res = execute_code("javascript", "var x = 1;", [{"input": "[1]", "expected_output": "1"}], "missing-number")
assert js_res["status"] == "Compile Error", js_res

# 3. Python Helper method before/after main method & tuple return
py_helper = """
class Solution:
    def dfs_helper(self, x):
        return x
    def twoSum(self, nums, target):
        return (0, 1)
"""
res_py_helper = execute_code("python", py_helper, [{"input": "[[2,7,11,15], 9]", "expected_output": "[0, 1]"}], "two-sum")
assert res_py_helper["status"] == "Accepted", res_py_helper

# 4. Python Custom Run
res_custom = execute_code("python", py_helper, [{"input": "[[2,7,11,15], 9]", "expected_output": "Custom Run"}], "two-sum")
assert res_custom["status"] == "Accepted", res_custom

# 5. C++ Correctness: Number of Islands (#200)
islands_tests = [
    {"input": '[[["1","1","0"],["0","1","0"],["0","0","1"]]]', "expected_output": "2"}
]
cpp_islands = """
class Solution {
    void dfs(vector<vector<char>>& g, int r, int c) {
        if (r < 0 || r >= (int)g.size() || c < 0 || c >= (int)g[0].size() || g[r][c] != '1') return;
        g[r][c] = '0';
        dfs(g, r + 1, c); dfs(g, r - 1, c); dfs(g, r, c + 1); dfs(g, r, c - 1);
    }
public:
    int numIslands(vector<vector<char>>& grid) {
        int count = 0;
        for (int r = 0; r < (int)grid.size(); ++r)
            for (int c = 0; c < (int)grid[0].size(); ++c)
                if (grid[r][c] == '1') { ++count; dfs(grid, r, c); }
        return count;
    }
};
"""
res_cpp_islands = execute_code("cpp", cpp_islands, islands_tests, "number-of-islands")
assert res_cpp_islands["status"] == "Accepted", res_cpp_islands

# 6. C++ Linked List Cycle II (#142)
cycle_tests = [
    {"input": "[[3, 2, 0, -4], 1]", "expected_output": "1"},
    {"input": "[[1], -1]", "expected_output": "-1"}
]
cpp_cycle = """
class Solution {
public:
    ListNode *detectCycle(ListNode *head) {
        ListNode *slow = head, *fast = head;
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {
                ListNode *p = head;
                while (p != slow) { p = p->next; slow = slow->next; }
                return p;
            }
        }
        return nullptr;
    }
};
"""
res_cpp_cycle = execute_code("cpp", cpp_cycle, cycle_tests, "linked-list-cycle-ii")
assert res_cpp_cycle["status"] == "Accepted", res_cpp_cycle

# 7. C++ LRU Cache (#146)
lru_tests = [
    {"input": '[["LRUCache","put","put","get","put","get"],[[2],[1,1],[2,2],[1],[3,3],[2]]]', "expected_output": "[null, null, null, 1, null, -1]"}
]
cpp_lru = """
class LRUCache {
    int cap;
    list<pair<int,int>> lst;
    unordered_map<int, list<pair<int,int>>::iterator> mp;
public:
    LRUCache(int capacity) : cap(capacity) {}
    int get(int key) {
        auto it = mp.find(key);
        if (it == mp.end()) return -1;
        lst.splice(lst.begin(), lst, it->second);
        return it->second->second;
    }
    void put(int key, int value) {
        auto it = mp.find(key);
        if (it != mp.end()) {
            it->second->second = value;
            lst.splice(lst.begin(), lst, it->second);
            return;
        }
        if ((int)lst.size() == cap) {
            mp.erase(lst.back().first);
            lst.pop_back();
        }
        lst.emplace_front(key, value);
        mp[key] = lst.begin();
    }
};
"""
res_cpp_lru = execute_code("cpp", cpp_lru, lru_tests, "lru-cache")
assert res_cpp_lru["status"] == "Accepted", res_cpp_lru

print("ALL RUNNER VALIDATION TESTS PASSED!")
