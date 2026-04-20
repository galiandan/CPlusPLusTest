import os

files = {
    # ================= 01_Beginner_Basics =================
    "01_Beginner_Basics/01_Calculator/README.md": """# 练习 01: 简易计算器
## 目标
掌握基本的输入输出 `cin`/`cout`，以及控制流语句 `switch` 或 `if-else`。
## 任务
读取 `input.txt` 中的多行表达式（格式：操作数1 运算符 操作数2），计算并输出结果。支持 `+`, `-`, `*`, `/`。处理除零错误。
""",
    "01_Beginner_Basics/01_Calculator/input.txt": """10 + 5
20 * 3
15 / 0
8 - 12
""",
    "01_Beginner_Basics/01_Calculator/main.cpp": """#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main() {
    // TODO: 从 input.txt 读取并计算
    return 0;
}
""",
    "Reference_Answers/01_Beginner_Basics/01_Calculator/solution.cpp": """#include <iostream>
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
""",

    "01_Beginner_Basics/02_Pointer_Manipulation/README.md": """# 练习 02: 指针与数组操作
## 目标
掌握原生数组的指针遍历、指针算术运算以及就地(in-place)反转。
## 任务
读取 `input.txt` 中的整数数组，使用**指针**（而不是下标 `[]`）将数组反转，并打印结果。
""",
    "01_Beginner_Basics/02_Pointer_Manipulation/input.txt": """1 2 3 4 5 6 7 8 9 10
""",
    "01_Beginner_Basics/02_Pointer_Manipulation/main.cpp": """#include <iostream>
#include <fstream>

using namespace std;

void reverseArray(int* arr, int size) {
    // TODO: 使用指针算术运算反转数组
}

int main() {
    // TODO: 读取 input.txt 并调用 reverseArray
    return 0;
}
""",
    "Reference_Answers/01_Beginner_Basics/02_Pointer_Manipulation/solution.cpp": """#include <iostream>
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
""",

    # ================= 02_Intermediate_OOP =================
    "02_Intermediate_OOP/01_Shape_Hierarchy/README.md": """# 练习 01: 形状类的继承与多态
## 目标
掌握面向对象编程中的虚函数 (`virtual`)、纯虚函数和多态。
## 任务
定义一个纯虚基类 `Shape`，包含 `getArea()` 方法。派生出 `Circle` 和 `Rectangle`。在 `main` 中创建一个 `std::vector<Shape*>`，读取 `input.txt` 构建对象，并计算总面积。
""",
    "02_Intermediate_OOP/01_Shape_Hierarchy/input.txt": """Circle 5.0
Rectangle 4.0 6.0
Circle 2.0
""",
    "02_Intermediate_OOP/01_Shape_Hierarchy/main.cpp": """#include <iostream>
#include <vector>

using namespace std;

class Shape {
public:
    // TODO: 定义虚析构函数和纯虚函数 getArea()
};

// TODO: 实现 Circle 和 Rectangle

int main() {
    // TODO: 读取 input.txt，利用多态计算总面积
    return 0;
}
""",
    "Reference_Answers/02_Intermediate_OOP/01_Shape_Hierarchy/solution.cpp": """#include <iostream>
#include <fstream>
#include <vector>
#include <string>

using namespace std;

class Shape {
public:
    virtual ~Shape() {}
    virtual double getArea() const = 0;
};

class Circle : public Shape {
    double radius;
public:
    Circle(double r) : radius(r) {}
    double getArea() const override { return 3.14159265 * radius * radius; }
};

class Rectangle : public Shape {
    double width, height;
public:
    Rectangle(double w, double h) : width(w), height(h) {}
    double getArea() const override { return width * height; }
};

int main() {
    ifstream inFile("input.txt");
    vector<Shape*> shapes;
    string type;
    while (inFile >> type) {
        if (type == "Circle") {
            double r; inFile >> r;
            shapes.push_back(new Circle(r));
        } else if (type == "Rectangle") {
            double w, h; inFile >> w >> h;
            shapes.push_back(new Rectangle(w, h));
        }
    }
    
    double totalArea = 0;
    for (Shape* s : shapes) {
        totalArea += s->getArea();
        delete s; // 记得释放内存
    }
    cout << "Total Area: " << totalArea << endl;
    return 0;
}
""",

    # ================= 03_Advanced_STL_and_Memory =================
    "03_Advanced_STL_and_Memory/01_Word_Frequency/README.md": """# 练习 01: 词频统计
## 目标
掌握 `std::unordered_map`, `std::vector` 和 `std::sort` 的高级用法。
## 任务
读取 `article.txt` 中的长文本，忽略标点符号，统计所有单词的出现次数。输出出现频率最高的 Top 5 单词及其次数。
""",
    "03_Advanced_STL_and_Memory/01_Word_Frequency/article.txt": """Hello world! This is a test article. 
This article is designed to test the word frequency program. 
Hello again, world. Program program program.
""",
    "03_Advanced_STL_and_Memory/01_Word_Frequency/main.cpp": """#include <iostream>
#include <fstream>
#include <unordered_map>
#include <vector>
#include <algorithm>

using namespace std;

int main() {
    // TODO: 实现词频统计逻辑
    return 0;
}
""",
    "Reference_Answers/03_Advanced_STL_and_Memory/01_Word_Frequency/solution.cpp": """#include <iostream>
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
""",

    # ================= 05_Engineering_Projects =================
    "05_Engineering_Projects/01_Thread_Pool/README.md": """# 工程实践 01: 并发线程池
## 目标
掌握 C++11 `<thread>`, `<mutex>`, `<condition_variable>`。
## 任务
实现一个简单的 `ThreadPool` 类，能够接收并执行异步任务。
""",
    "05_Engineering_Projects/01_Thread_Pool/main.cpp": """#include <iostream>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <vector>
#include <queue>
#include <functional>

class ThreadPool {
    // TODO: 实现线程池
};

int main() {
    // TODO: 测试线程池
    return 0;
}
""",
    "Reference_Answers/05_Engineering_Projects/01_Thread_Pool/solution.cpp": """#include <iostream>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <vector>
#include <queue>
#include <functional>

class ThreadPool {
public:
    ThreadPool(size_t threads) : stop(false) {
        for(size_t i = 0; i < threads; ++i)
            workers.emplace_back([this] {
                for(;;) {
                    std::function<void()> task;
                    {
                        std::unique_lock<std::mutex> lock(this->queue_mutex);
                        this->condition.wait(lock, [this]{ return this->stop || !this->tasks.empty(); });
                        if(this->stop && this->tasks.empty()) return;
                        task = std::move(this->tasks.front());
                        this->tasks.pop();
                    }
                    task();
                }
            });
    }
    
    template<class F>
    void enqueue(F&& f) {
        {
            std::unique_lock<std::mutex> lock(queue_mutex);
            tasks.emplace(std::forward<F>(f));
        }
        condition.notify_one();
    }
    
    ~ThreadPool() {
        {
            std::unique_lock<std::mutex> lock(queue_mutex);
            stop = true;
        }
        condition.notify_all();
        for(std::thread &worker: workers) worker.join();
    }
private:
    std::vector<std::thread> workers;
    std::queue<std::function<void()>> tasks;
    std::mutex queue_mutex;
    std::condition_variable condition;
    bool stop;
};

int main() {
    ThreadPool pool(4);
    for(int i = 0; i < 8; ++i) {
        pool.enqueue([i] {
            std::cout << "Task " << i << " is running in thread " << std::this_thread::get_id() << std::endl;
        });
    }
    return 0;
}
"""
}

# 自动补全剩余模块占位（为了简洁，略去部分详细代码，保留结构）
extras = [
    "02_Intermediate_OOP/02_Library_System",
    "03_Advanced_STL_and_Memory/02_Smart_Pointer_Impl",
    "04_Modern_CPP_Features/01_Lambda_Algorithms",
    "04_Modern_CPP_Features/02_Move_Semantics",
    "05_Engineering_Projects/02_Simple_HTTP_Server",
    "05_Engineering_Projects/03_JSON_Parser"
]

for ex in extras:
    files[f"{ex}/README.md"] = f"# {ex.split('/')[-1]}\nTODO: Add detailed description here.\n"
    files[f"{ex}/main.cpp"] = "// TODO: Implement\nint main() { return 0; }\n"
    files[f"Reference_Answers/{ex}/solution.cpp"] = "// TODO: Reference Solution\n"

for filepath, content in files.items():
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w') as f:
        f.write(content)

print("Course structure and files generated successfully!")
