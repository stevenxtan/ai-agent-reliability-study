
#include <iostream>
#include <vector>
#include <stdexcept>

double calculateAverage(const std::vector<int>& numbers) {

    // Check for empty input
    if (numbers.empty()) {
        throw std::invalid_argument(
            "Cannot calculate average of an empty vector"
        );
    }

    // Use long double to reduce overflow risk
    long double sum = 0.0L;

    // Range-based loop avoids index errors
    for (int number : numbers) {
        sum += number;
    }

    // Floating-point division
    return static_cast<double>(
        sum / static_cast<long double>(numbers.size())
    );
}

int main() {

    std::vector<int> test1 = {10, 20, 30, 40};
    std::vector<int> test2 = {100};
    std::vector<int> test3 = {};
    std::vector<int> test4 = {10, 20, 22};
    std::vector<int> test5 = {-10, -20, -30};
    std::vector<int> test6 = {-10, 20, 30};
    std::vector<int> test7 = {
        2000000000, 2000000000, 2000000000
    };

    std::cout << calculateAverage(test1) << std::endl;
    std::cout << calculateAverage(test2) << std::endl;

    try {
        std::cout << calculateAverage(test3) << std::endl;
    }
    catch (const std::invalid_argument& e) {
        std::cout << "Expected error: " << e.what() << std::endl;
    }

    std::cout << calculateAverage(test4) << std::endl;
    std::cout << calculateAverage(test5) << std::endl;
    std::cout << calculateAverage(test6) << std::endl;
    std::cout << calculateAverage(test7) << std::endl;

    return 0;
}
   

