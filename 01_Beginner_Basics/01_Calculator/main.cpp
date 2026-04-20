#include <fstream>
#include <iostream>
#include <string>

int main()
{
    // TODO: 从 input.txt 读取并计算
    double a;
    double b;
    char s;
    std::ifstream fs("/home/CIO/Code/CPlusPLusTest/01_Beginner_Basics/"
                     "01_Calculator/input.txt");
    if (!fs.is_open())
    {
        std::cout << "无法打开文件！请检查运行路径。" << std::endl;
        return 1;
    }
    while (fs >> a >> s >> b)
    {
        switch (s)
        {
        case '+':
            std::cout << a + b << std::endl;
            break;
        case '-':
            std::cout << a - b << std::endl;
            break;
        case '*':
            std::cout << a * b << std::endl;
            break;
        case '/':
            if (b == 0)
            {
                std::cout << "Error: Division by zero" << std::endl;
                continue;
            }
            else
            {
                std::cout << a / b << std::endl;
            }
            break;
        }
    }
    return 0;
}
