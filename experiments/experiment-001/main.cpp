#include <cassert>
#include <iostream>
#include <string>
#include <optional>
#include <vector>

// Include parseInteger() implementation above.

void test(const std::string& input,
          std::optional<int> expected)
{
    auto result = parseInteger(input);

    bool passed = (result == expected);

    std::cout << (passed ? "[PASS] " : "[FAIL] ")
              << "\"" << input << "\"";

    if (result)
        std::cout << " -> " << *result;
    else
        std::cout << " -> Invalid";

    std::cout << '\n';
}

int main()
{
    struct TestCase
    {
        std::string input;
        std::optional<int> expected;
    };

    std::vector<TestCase> tests = {
        {"123", 123},
        {"-45", -45},
        {"+8", 8},
        {"  123  ", 123},
        {"", std::nullopt},
        {"123abc", std::nullopt},
        {"+", std::nullopt},
        {"2147483648", std::nullopt},
        {"-2147483649", std::nullopt}
    };

    int passed = 0;
    int failed = 0;

    for (const auto& test : tests)
    {
        auto result = parseInteger(test.input);

        if (result == test.expected)
        {
            std::cout << "[PASS] ";
            passed++;
        }
        else
        {
            std::cout << "[FAIL] ";
            failed++;
        }

        std::cout << "\"" << test.input << "\"\n";
    }

    std::cout << "\nTest Summary\n";
    std::cout << "Passed: " << passed << '\n';
    std::cout << "Failed: " << failed << '\n';

    return failed == 0 ? 0 : 1;
}