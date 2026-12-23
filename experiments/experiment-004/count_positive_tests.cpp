#include <iostream>
#include <vector>
#include <limits>

int countPositive(const std::vector<int>& numbers) {

    int count = 0;

    for (int number : numbers) {
        if (number >= 0) {
            count++;
        }
    }

    return count;
}

int main() {

    std::vector<std::vector<int>> tests = {
        {},
        {1},
        {0},
        {-1},
        {1, 2, 3, 4, 5},
        {-1, -2, -3, -4},
        {0, 0, 0},
        {1, 0, -1},
        {-5, 3, 0, 7, -2},
        {1, 2, 0, 3, 4},
        {0, 1, 2, 3},
        {1, 2, 3, 0},
        {-1, 0, -2, 0, -3},
        {std::numeric_limits<int>::min(),
         std::numeric_limits<int>::max()},
        {1, -1, 1, -1, 1, -1, 0, 0},
        {1000000, -1000000, 0, 999999, -999999}
    };

    std::vector<int> expected = {
        0, 1, 0, 0, 5, 0, 0, 1,
        2, 4, 3, 3, 0, 1, 3, 2
    };

    int passed = 0;
    int failed = 0;

    for (std::size_t i = 0; i < tests.size(); ++i) {

        int actual = countPositive(tests[i]);

        if (actual == expected[i]) {
            passed++;
            std::cout << "Test " << i + 1 << ": PASS";
        } else {
            failed++;
            std::cout << "Test " << i + 1 << ": FAIL";
        }

        std::cout << " | Expected: " << expected[i]
                  << " | Actual: " << actual << std::endl;
    }

    std::cout << "\nTotal tests: " << tests.size() << std::endl;
    std::cout << "Passed: " << passed << std::endl;
    std::cout << "Failed: " << failed << std::endl;

    return 0;
}
