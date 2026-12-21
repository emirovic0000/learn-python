#include <iostream>
#include <string>

int main()
{
    int x = 10;
    double y = 3.14;
    std::string s = "ABC";
    bool b = true;
    const int MAX = 100;
    x += 5;
    std::cout << "Result: " << x << '\n';
    std::cout << y << '\n';
    std::cout << s << '\n';
    std::cout << std::boolalpha << b << '\n';
    std::cout << MAX << '\n';
    std::cout << 5 / 2 << '\n';
    return 0;
}
