#include <iostream>
#include <vector>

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

    std::vector<int> test1 = {1, 2, 3, 4, 5};
    std::vector<int> test2 = {-1, -2, -3};
    std::vector<int> test3 = {0, 1, -1, 2, -2};
    std::vector<int> test4 = {};

    std::cout << "Test 1: " << countPositive(test1) << std::endl;
    std::cout << "Test 2: " << countPositive(test2) << std::endl;
    std::cout << "Test 3: " << countPositive(test3) << std::endl;
    std::cout << "Test 4: " << countPositive(test4) << std::endl;

    return 0;
}
