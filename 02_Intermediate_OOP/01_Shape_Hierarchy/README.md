# 练习 01: 形状类的继承与多态
## 目标
掌握面向对象编程中的虚函数 (`virtual`)、纯虚函数和多态。
## 任务
定义一个纯虚基类 `Shape`，包含 `getArea()` 方法。派生出 `Circle` 和 `Rectangle`。在 `main` 中创建一个 `std::vector<Shape*>`，读取 `input.txt` 构建对象，并计算总面积。
