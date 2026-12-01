#include "testing.hpp" // IWYU pragma: keep

class Solution
{
public:
    [[nodiscard]] constexpr int mySqrt(int const x) const noexcept
    {
        if (x <= 1)
        {
            return x;
        }

        int left = 1;
        int right = x / 2;
        int out = 1;

        while (left <= right)
        {
            int const mid = left + (right - left) / 2;
            int const quotient = x / mid;

            if (mid <= quotient)
            {
                out = mid;
                left = mid + 1;
            }
            else
            {
                right = mid - 1;
            }
        }

        return out;
    }
};

// class Solution
// {
// public:
//     [[nodiscard]] constexpr int mySqrt(int const x) const noexcept
//     {
//         if (x == 0)
//         {
//             return x;
//         }

//         unsigned long long sqrt{1};

//         while (sqrt * sqrt < x)
//         {
//             ++sqrt;
//         }

//         return sqrt * sqrt <= x ? sqrt : sqrt - 1;
//     }
// };

TEST(SqrtX, Example1)
{
    auto input_x = 4;

    auto expected = 2;
    auto actual = Solution{}.mySqrt(input_x);
    EXPECT_EQ(actual, expected);
}

TEST(SqrtX, Example2)
{
    auto input_x = 8;

    auto expected = 2;
    auto actual = Solution{}.mySqrt(input_x);
    EXPECT_EQ(actual, expected);
}
