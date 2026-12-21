#include <iostream>

int main()
{
    for (int i = 0; i < 5; i++)
    {
        std::cout << i << '\n';
    }
    std::cout << "--\n";
    int i = 0;
    while (i < 10)
    {
        i++;
        if (i % 2 == 0)
        {
            continue;
        }
        if (i > 7)
        {
            break;
        }
        std::cout << i << '\n';
    }
    return 0;
}
