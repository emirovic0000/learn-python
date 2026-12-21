#include <iostream>

int main()
{
    int x = -3;
    if (x > 0)
    {
        std::cout << "Positive\n";
    }
    else if (x == 0)
    {
        std::cout << "Zero\n";
    }
    else
    {
        std::cout << "Negative\n";
    }
    int age = 20;
    bool member = false;
    if (age >= 18 && !member)
    {
        std::cout << "Adult guest\n";
    }
    if (age < 13 || member)
    {
        std::cout << "Discount\n";
    }
    else
    {
        std::cout << "Full price\n";
    }
    return 0;
}
