#include "testing.hpp" // IWYU pragma: keep

#include <algorithm>
#include <print>
#include <vector>

class Solution
{
public:
    void merge(std::vector<int>& nums1, int const m, std::vector<int>& nums2, int const n)
    {
        if (n == 0)
        {
            return;
        }

        if (m == 0)
        {
            std::copy(nums2.begin(), nums2.end(), nums1.begin());
            return;
        }

        int idx1{m - 1};
        int idx2{n - 1};
        int idx{m + n - 1};

        while (idx1 >= 0 && idx2 >= 0)
        {
            if (nums1[idx1] >= nums2[idx2])
            {
                nums1[idx--] = nums1[idx1--];
            }
            else
            {
                nums1[idx--] = nums2[idx2--];
            }
        }

        while (idx1 >= 0)
        {
            nums1[idx--] = nums1[idx1--];
        }

        while (idx2 >= 0)
        {
            nums1[idx--] = nums2[idx2--];
        }
    }
};

TEST(MergeSortedArray, Example1)
{
    auto input_nums1 = std::vector<int>{1, 2, 3, 0, 0, 0};
    std::println("input_nums1 is {}", input_nums1);
    auto input_m = 3;
    auto input_nums2 = std::vector<int>{2, 5, 6};
    std::println("input_nums2 is {}", input_nums2);
    auto input_n = 3;

    auto expected = std::vector<int>{1, 2, 2, 3, 5, 6};
    Solution{}.merge(input_nums1, input_m, input_nums2, input_n);
    EXPECT_EQ(input_nums1, expected);
}

TEST(MergeSortedArray, Example2)
{
    auto input_nums1 = std::vector<int>{1};
    std::println("input_nums1 is {}", input_nums1);
    auto input_m = 1;
    auto input_nums2 = std::vector<int>{};
    std::println("input_nums2 is {}", input_nums2);
    auto input_n = 0;

    auto expected = std::vector<int>{1};
    Solution{}.merge(input_nums1, input_m, input_nums2, input_n);
    EXPECT_EQ(input_nums1, expected);
}

TEST(MergeSortedArray, Example3)
{
    auto input_nums1 = std::vector<int>{0};
    std::println("input_nums1 is {}", input_nums1);
    auto input_m = 0;
    auto input_nums2 = std::vector<int>{1};
    std::println("input_nums2 is {}", input_nums2);
    auto input_n = 1;

    auto expected = std::vector<int>{1};
    Solution{}.merge(input_nums1, input_m, input_nums2, input_n);
    EXPECT_EQ(input_nums1, expected);
}

TEST(MergeSortedArray, Example4)
{
    auto input_nums1 = std::vector<int>{4, 5, 6, 0, 0, 0};
    std::println("input_nums1 is {}", input_nums1);
    auto input_m = 3;
    auto input_nums2 = std::vector<int>{1, 2, 3};
    std::println("input_nums2 is {}", input_nums2);
    auto input_n = 3;

    auto expected = std::vector<int>{1, 2, 3, 4, 5, 6};
    Solution{}.merge(input_nums1, input_m, input_nums2, input_n);
    EXPECT_EQ(input_nums1, expected);
}
