#include <fstream>
#include <iostream>
#include <vector>

using namespace std;

void reverseArray(int* arr, int size)
{
    // TODO: 使用指针算术运算反转数组
    int* left = arr;
    int* right = arr + size - 1;
    while (left < right)
    {
        int temp = *left;
        *left = *right;
        *right = temp;
        left++;
        right--;
    }
}

int main()
{
    // TODO: 读取 input.txt 并调用 reverseArray
    vector<int> v;
    int temp;
    std::fstream fs("/home/CIO/Code/CPlusPLusTest/01_Beginner_Basics/"
                    "02_Pointer_Manipulation/input.txt");
    while (fs >> temp)
    {
        v.push_back(temp);
    }
    reverseArray(v.data(), v.size());
    for (int i : v)
        cout << i << " ";
    return 0;
}
