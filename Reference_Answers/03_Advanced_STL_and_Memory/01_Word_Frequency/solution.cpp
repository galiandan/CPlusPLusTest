#include <iostream>
#include <fstream>
#include <unordered_map>
#include <vector>
#include <algorithm>
#include <cctype>

using namespace std;

int main() {
    ifstream inFile("article.txt");
    unordered_map<string, int> freq;
    string word;
    
    while (inFile >> word) {
        string cleanWord = "";
        for (char c : word) {
            if (isalpha(c)) cleanWord += tolower(c);
        }
        if (!cleanWord.empty()) freq[cleanWord]++;
    }
    
    vector<pair<string, int>> vec(freq.begin(), freq.end());
    sort(vec.begin(), vec.end(), [](const pair<string, int>& a, const pair<string, int>& b) {
        return a.second > b.second;
    });
    
    for (int i = 0; i < min(5, (int)vec.size()); i++) {
        cout << vec[i].first << ": " << vec[i].second << endl;
    }
    return 0;
}
