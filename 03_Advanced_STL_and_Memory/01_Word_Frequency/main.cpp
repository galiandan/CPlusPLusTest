#include <algorithm>
#include <cctype>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <vector>

int main()
{
    std::vector<std::pair<std::string, int>> v;
    std::unordered_map<std::string, int> hashmap;
    std::fstream fs;

    std::string filePath = __FILE__;
    size_t pos = filePath.find_last_of("/\\");
    std::string dirPath =
        (pos == std::string::npos) ? "." : filePath.substr(0, pos);

    fs.open(dirPath + "/article.txt", std::ios::in);

    if (!fs.is_open())
    {
        fs.clear();
        fs.open("article.txt", std::ios::in);

        if (!fs.is_open())
        {
            std::cerr << "文件打开失败！请检查 article.txt 路径" << std::endl;
            return 1;
        }
    }

    std::string word;

    while (fs >> word)
    {
        std::string cleaned_word = "";
        for (char c : word)
        {
            if (!std::ispunct(c))
            {
                cleaned_word += std::tolower(c);
            }
        }

        if (!cleaned_word.empty())
        {
            hashmap[cleaned_word]++;
        }
    }
    fs.close();

    for (const auto& x : hashmap)
    {
        v.push_back(x);
    }

    std::sort(v.begin(), v.end(),
              [](const std::pair<std::string, int>& a,
                 const std::pair<std::string, int>& b)
              {
                  if (a.second == b.second)
                      return a.first < b.first;

                  return a.second > b.second;
              });

    auto endIt = v.begin() + std::min(static_cast<int>(v.size()), 5);

    std::for_each(v.begin(), endIt, [](const std::pair<std::string, int>& a)
                  { std::cout << a.first << ":" << a.second << std::endl; });

    return 0;
}
