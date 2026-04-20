#include <iostream>
#include <fstream>

using namespace std;

int main() {
    ifstream inFile("input.txt");
    if (!inFile) { cerr << "Cannot open input.txt" << endl; return 1; }
    
    double a, b;
    char op;
    while (inFile >> a >> op >> b) {
        switch (op) {
            case '+': cout << a + b << endl; break;
            case '-': cout << a - b << endl; break;
            case '*': cout << a * b << endl; break;
            case '/': 
                if (b == 0) cout << "Error: Division by zero" << endl;
                else cout << a / b << endl;
                break;
            default: cout << "Invalid operator" << endl;
        }
    }
    return 0;
}
