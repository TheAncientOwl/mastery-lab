import unittest
import tempfile
from pathlib import Path

from logic_fetch import (
    _ensure_output_directory,
    _prepare_cpp_snippet,
    extract_problem_name,
    generate_unit_tests,
)


class GenerateUnitTestsTests(unittest.TestCase):
    def test_extracts_problem_slug_from_url(self):
        self.assertEqual(
            extract_problem_name("https://leetcode.com/problems/two-sum/description/"),
            "two-sum",
        )

    def test_prepares_container_types_without_rewriting_identifiers(self):
        snippet = _prepare_cpp_snippet("std::vector<int> list1; std::list<int> list2;")

        self.assertIn("#include <vector>", snippet)
        self.assertIn("#include <list>", snippet)
        self.assertIn("std::vector<int> list1;", snippet)
        self.assertIn("std::list<int> list2;", snippet)
        self.assertNotIn("std::list1", snippet)
        self.assertNotIn("std::std::", snippet)

    def test_prepares_commented_listnode_stub_from_leetcode(self):
        snippet = _prepare_cpp_snippet(
            """
/**
 * Definition for singly-linked list.
 * struct ListNode { int val; ListNode *next; };
 */
class Solution {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        return list1;
    }
};
"""
        )

        self.assertIn('#include "ListNode.hpp"', snippet)
        self.assertIn("Definition for singly-linked list.", snippet)
        self.assertNotIn("#include <list>", snippet)
        self.assertNotIn("std::list", snippet)

    def test_existing_problem_directory_requires_explicit_force(self):
        with tempfile.TemporaryDirectory() as directory:
            problem_directory = Path(directory) / "problem"
            problem_directory.mkdir()
            solution = problem_directory / "Solution.cpp"
            solution.write_text("existing solution", encoding="utf-8")

            with self.assertRaisesRegex(FileExistsError, "--force"):
                _ensure_output_directory(str(problem_directory), False)

            _ensure_output_directory(str(problem_directory), True)
            self.assertEqual(
                solution.read_text(encoding="utf-8"), "existing solution"
            )

    def test_generates_tests_from_vector_and_scalar_examples(self):
        code = """
class Solution {
public:
    std::vector<int> twoSum(std::vector<int>& nums, int target) {
        return {};
    }
};
"""
        content = """
<pre><strong>Example 1:</strong><br><strong>Input:</strong> nums = [2,7,11,15], target = 9<br><strong>Output:</strong> [0,1]<br><strong>Explanation:</strong> example</pre>
<pre><strong>Example 2:</strong><br><strong>Input:</strong> nums = [3,2,4], target = 6<br><strong>Output:</strong> [1,2]</pre>
"""

        tests = generate_unit_tests(
            code, "[2,7,11,15]\n9\n[3,2,4]\n6", content, "Two Sum"
        )

        self.assertIn("TEST(TwoSum, Example1)", tests)
        self.assertIn("TEST(TwoSum, Example2)", tests)
        self.assertIn("std::vector<int>{2, 7, 11, 15}", tests)
        self.assertIn("Solution{}.twoSum(input_nums, input_target)", tests)
        self.assertIn("auto expected = std::vector<int>{1, 2};", tests)
        self.assertIn("EXPECT_EQ(actual, expected);", tests)

    def test_extracts_examples_from_paragraph_markup(self):
        code = """
class Solution {
public:
    bool isPalindrome(int x) {
        return false;
    }
};
"""
        content = """
<p><strong>Example 1:</strong></p>
<p><strong>Input:</strong> x = 121</p>
<p><strong>Output:</strong> true</p>
<p><strong>Explanation:</strong> It reads the same both ways.</p>
<p><strong>Example 2:</strong></p>
<p><strong>Input:</strong> x = -121</p>
<p><strong>Output:</strong> false</p>
"""

        tests = generate_unit_tests(code, "121\n-121", content)

        self.assertIn("EXPECT_EQ(actual, expected);", tests)
        self.assertIn("auto expected = true;", tests)
        self.assertIn("auto expected = false;", tests)

    def test_stops_example_output_before_constraints(self):
        code = """
class Solution {
public:
    bool isValid(std::string s) {
        return false;
    }
};
"""
        content = """
<pre><strong>Example 1:</strong><br><strong>Input:</strong> s = "()"<br><strong>Output:</strong> true<br><strong>Explanation:</strong> valid</pre>
<pre><strong>Example 2:</strong><br><strong>Input:</strong> s = "(]"<br><strong>Output:</strong> false<br><br><br><br><br><br>&nbsp;<br><br><br> Constraints: <br><br><br>1 &lt;= s.length &lt;= 104</pre>
"""

        tests = generate_unit_tests(code, '"()"\n"(]"', content)

        self.assertIn("auto expected = true;", tests)
        self.assertIn("auto expected = false;", tests)

    def test_generates_assertion_for_in_place_vector_output(self):
        code = """
class Solution {
public:
    void merge(std::vector<int>& nums, int count) {
    }
};
"""
        content = """
<pre><strong>Example 1:</strong><br><strong>Input:</strong> nums = [1,0], count = 1<br><strong>Output:</strong> nums = [1,2]<br><strong>Explanation:</strong> example</pre>
"""

        tests = generate_unit_tests(
            code, "[1,0]\n1", content
        )

        self.assertIn("Solution{}.merge(input_nums, input_count);", tests)
        self.assertIn("auto expected = std::vector<int>{1, 2};", tests)
        self.assertIn("EXPECT_EQ(input_nums, expected);", tests)

    def test_generates_assertions_for_void_merge_array_examples(self):
        code = """
class Solution {
public:
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
    }
};
"""
        content = """
<pre><strong>Example 1:</strong><br><strong>Input:</strong> nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3<br><strong>Output:</strong> [1,2,2,3,5,6]<br><strong>Explanation:</strong> merged array</pre>
<pre><strong>Example 2:</strong><br><strong>Input:</strong> nums1 = [1], m = 1, nums2 = [], n = 0<br><strong>Output:</strong> [1]</pre>
<pre><strong>Example 3:</strong><br><strong>Input:</strong> nums1 = [0], m = 0, nums2 = [1], n = 1<br><strong>Output:</strong> [1]</pre>
"""

        tests = generate_unit_tests(
            _prepare_cpp_snippet(code),
            "[1,2,3,0,0,0]\n3\n[2,5,6]\n3\n[1]\n1\n[]\n0\n[0]\n0\n[1]\n1",
            content,
            "Merge Sorted Array",
        )

        self.assertIn("Solution{}.merge(input_nums1, input_m, input_nums2, input_n);", tests)
        self.assertIn(
            "auto expected = std::vector<int>{1, 2, 2, 3, 5, 6};", tests
        )
        self.assertIn("EXPECT_EQ(input_nums1, expected);", tests)
        self.assertEqual(tests.count("EXPECT_EQ(input_nums1, expected);"), 3)

    def test_generates_return_and_mutated_vector_prefix_assertions(self):
        code = """
class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        return 0;
    }
};
"""
        content = """
<pre><strong>Example 1:</strong><br><strong>Input:</strong> nums = [1,1,2]<br><strong>Output:</strong> 2, nums = [1,2,_]<br><strong>Explanation:</strong> only the first two values matter</pre>
"""

        tests = generate_unit_tests(
            _prepare_cpp_snippet(code),
            "[1,1,2]",
            content,
            "Remove Duplicates from Sorted Array",
        )

        self.assertIn("auto expected = 2;", tests)
        self.assertIn("EXPECT_EQ(actual, expected);", tests)
        self.assertIn("auto expected_nums = std::vector<int>{1, 2};", tests)
        self.assertIn("ASSERT_GE(input_nums.size(), expected_nums.size());", tests)
        self.assertIn("EXPECT_EQ(actual_nums_prefix, expected_nums);", tests)

    def test_generates_nested_vector_of_strings(self):
        code = """
class Solution {
public:
    std::string longestCommonPrefix(std::vector<std::string>& values) {
        return {};
    }
};
"""
        content = """
<pre><strong>Example 1:</strong><br><strong>Input:</strong> values = ["flower","flow","flight"]<br><strong>Output:</strong> "fl"</pre>
"""

        tests = generate_unit_tests(
            code, '["flower","flow","flight"]', content
        )

        self.assertIn(
            'std::vector<std::string>{std::string{"flower"}, '
            'std::string{"flow"}, std::string{"flight"}}',
            tests,
        )
        self.assertIn('auto expected = std::string{"fl"};', tests)

    def test_rejects_unmatched_inputs_and_outputs(self):
        code = """
class Solution {
public:
    int answer(int value) {
        return value;
    }
};
"""
        content = (
            "<pre><strong>Example 1:</strong><br>"
            "<strong>Output:</strong> 1</pre>"
        )

        with self.assertRaisesRegex(ValueError, "match LeetCode example inputs"):
            generate_unit_tests(code, "", content)

    def test_generates_tests_for_linked_list_examples(self):
        code = """
struct ListNode {
    int val;
    ListNode* next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode* next) : val(x), next(next) {}
};

class Solution {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        return list1;
    }
};
"""
        content = """
<pre><strong>Example 1:</strong><br><strong>Input:</strong> list1 = [1,2,4], list2 = [1,3,4]<br><strong>Output:</strong> [1,1,2,3,4,4]</pre>
<pre><strong>Example 2:</strong><br><strong>Input:</strong> list1 = [], list2 = []<br><strong>Output:</strong> []</pre>
"""

        snippet = _prepare_cpp_snippet(code)
        tests = generate_unit_tests(
            snippet,
            "[1,2,4]\n[1,3,4]\n[]\n[]",
            content,
            "Merge Two Sorted Lists",
        )

        self.assertNotIn('#include "ListNode.hpp"', snippet)
        self.assertIn("ListNode* list1", snippet)
        self.assertIn("ListNode* list2", snippet)
        self.assertIn("TEST(MergeTwoSortedLists, Example1)", tests)
        self.assertIn("ListNodeTestUtils::Arena<ListNode> list_nodes;", tests)
        self.assertIn("list_nodes.make_list({1, 2, 4})", tests)
        self.assertIn("list_nodes.make_list({})", tests)
        self.assertIn("list_nodes.track(actual);", tests)
        self.assertIn("list_nodes.values(actual), expected", tests)
        self.assertIn("std::vector<int>{1, 1, 2, 3, 4, 4}", tests)
        self.assertIn("std::vector<int>{}", tests)


if __name__ == "__main__":
    unittest.main()
