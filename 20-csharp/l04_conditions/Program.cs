using System;

class Program
{
    static void Main()
    {
        int x = -3;
        if (x > 0)
        {
            Console.WriteLine("Positive");
        }
        else if (x == 0)
        {
            Console.WriteLine("Zero");
        }
        else
        {
            Console.WriteLine("Negative");
        }
        int age = 20;
        bool member = false;
        if (age >= 18 && !member)
        {
            Console.WriteLine("Adult guest");
        }
        if (age < 13 || member)
        {
            Console.WriteLine("Discount");
        }
        else
        {
            Console.WriteLine("Full price");
        }
    }
}
