#include <iostream>
#include <vector>

bool isSorted(const std::vector<int>& numbers) {

    for (std::size_t i = 1; i < numbers.size(); ++i) {

        if (numbers[i - 1] > numbers[i]) {
            return false;
        }
    }

    return true;
}

int main() {

    std::vector<int> test1 = {1, 2, 3, 4, 5};
    std::vector<int> test2 = {1, 3, 2, 4, 5};
    std::vector<int> test3 = {10};
    std::vector<int> test4 = {};

    std::cout << "Test 1: " << isSorted(test1) << std::endl;
    std::cout << "Test 2: " << isSorted(test2) << std::endl;
    std::cout << "Test 3: " << isSorted(test3) << std::endl;
    std::cout << "Test 4: " << isSorted(test4) << std::endl;

    return 0;
}
