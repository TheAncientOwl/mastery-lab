#include <cstddef>
#include <print>
#include "testing.hpp" // IWYU pragma: keep

#include "ListNode.hpp"

/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution
{
public:
    ListNode* deleteDuplicates(ListNode* head)
    {
        if (!head || !head->next)
        {
            return head;
        };

        ListNode* curr{head};
        ListNode* prev{curr};
        curr = curr->next;
        while (curr)
        {
            if (prev->val == curr->val)
            {
                auto const curr_placeholder{curr};
                prev->next = curr->next;
                curr = curr->next;
                // delete curr_placeholder;
            }
            else
            {
                prev = curr;
                curr = curr->next;
            }
        }

        return head;
    }
};

TEST(RemoveDuplicatesFromSortedList, Example1)
{
    ListNodeTestUtils::Arena<ListNode> list_nodes;
    auto input_head = list_nodes.make_list({1, 1, 2});

    auto expected = std::vector<int>{1, 2};
    auto actual = Solution{}.deleteDuplicates(input_head);
    list_nodes.track(actual);
    EXPECT_EQ(list_nodes.values(actual), expected);
}

TEST(RemoveDuplicatesFromSortedList, Example2)
{
    ListNodeTestUtils::Arena<ListNode> list_nodes;
    auto input_head = list_nodes.make_list({1, 1, 2, 3, 3});

    auto expected = std::vector<int>{1, 2, 3};
    auto actual = Solution{}.deleteDuplicates(input_head);
    list_nodes.track(actual);
    EXPECT_EQ(list_nodes.values(actual), expected);
}

TEST(RemoveDuplicatesFromSortedList, Example3)
{
    ListNodeTestUtils::Arena<ListNode> list_nodes;
    auto input_head = list_nodes.make_list({1, 1});

    auto expected = std::vector<int>{1};
    auto actual = Solution{}.deleteDuplicates(input_head);
    list_nodes.track(actual);
    EXPECT_EQ(list_nodes.values(actual), expected);
}
