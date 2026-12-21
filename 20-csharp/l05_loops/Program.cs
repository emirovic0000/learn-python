using System;

class Program
{
    static void Main()
    {
        for (int i = 0; i < 5; i++)
        {
            Console.WriteLine(i);
        }
        Console.WriteLine("--");
        int k = 0;
        while (k < 10)
        {
            k++;
            if (k % 2 == 0)
            {
                continue;
            }
            if (k > 7)
            {
                break;
            }
            Console.WriteLine(k);
        }
    }
}
