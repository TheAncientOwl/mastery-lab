#include "testing.hpp" // IWYU pragma: keep

#include <vector>

class Solution
{
public:
    std::vector<int> plusOne(std::vector<int> const& digits)
    {
        std::vector<int> out{};

        if (digits.empty())
        {
            return out;
        }

        out.reserve(digits.size() + 1);

        bool carry{true};
        auto const move_carry = [&carry](int digit) -> int {
            digit += carry;

            if (digit >= 10)
            {
                digit %= 10;
                carry = true;
            }
            else
            {
                carry = false;
            }

            return digit;
        };

        out.push_back(move_carry(*digits.rbegin()));

        for (auto rit = digits.rbegin() + 1; rit != digits.rend(); ++rit)
        {
            out.push_back(move_carry(*rit));
        }

        if (carry)
        {
            out.push_back(1);
        }

        return std::vector<int>{out.rbegin(), out.rend()};
    }
};

TEST(PlusOne, Example1)
{
    auto input_digits = std::vector<int>{1, 2, 3};

    auto expected = std::vector<int>{1, 2, 4};
    auto actual = Solution{}.plusOne(input_digits);
    EXPECT_EQ(actual, expected);
}

TEST(PlusOne, Example2)
{
    auto input_digits = std::vector<int>{4, 3, 2, 1};

    auto expected = std::vector<int>{4, 3, 2, 2};
    auto actual = Solution{}.plusOne(input_digits);
    EXPECT_EQ(actual, expected);
}

TEST(PlusOne, Example3)
{
    auto input_digits = std::vector<int>{9, 9, 9, 9};

    auto expected = std::vector<int>{1, 0, 0, 0, 0};
    auto actual = Solution{}.plusOne(input_digits);
    EXPECT_EQ(actual, expected);
}

TEST(PlusOne, Example4)
{
    auto input_digits = std::vector<int>{9};

    auto expected = std::vector<int>{1, 0};
    auto actual = Solution{}.plusOne(input_digits);
    EXPECT_EQ(actual, expected);
}
