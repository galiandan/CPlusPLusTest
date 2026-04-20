#include <iostream>
#include <fstream>
#include <vector>

using namespace std;

void reverseArray(int* arr, int size) {
    int* left = arr;
    int* right = arr + size - 1;
    while (left < right) {
        int temp = *left;
        *left = *right;
        *right = temp;
        left++;
        right--;
    }
}

int main() {
    ifstream inFile("input.txt");
    vector<int> nums;
    int val;
    while (inFile >> val) nums.push_back(val);
    
    reverseArray(nums.data(), nums.size());
    
    for (int n : nums) cout << n << " ";
    cout << endl;
    return 0;
}
