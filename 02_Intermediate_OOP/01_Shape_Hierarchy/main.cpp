#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

double Pi = 3.1415927;

class Shape
{
  public:
    virtual int getArea() = 0;
    // TODO: 定义虚析构函数和纯虚函数 getArea()
    virtual ~Shape()
    {
    }
};

class Circle : public Shape
{
  public:
    Circle(double R)
    {
        this->R = R;
    }
    double R;
    virtual int getArea() override
    {
        return R * R * Pi;
    }
};

// TODO: 实现 Circle 和 Rectangle
class Rectangle : public Shape
{
  public:
    Rectangle(double l, double w)
    {
        this->l = l;
        this->w = w;
    }
    double l;
    double w;
    virtual int getArea() override
    {
        return l * w;
    }
};

int main()
{
    std::string type;
    std::fstream fs;
    fs.open("input.txt", std::ios::in);
    int totalArea = 0;
    while (fs >> type)
    {
        if (type == "Circle")
        {
            double R;
            fs >> R;
            Shape* shape = new Circle(R);
            std::cout << "Circle的面积为：" << shape->getArea() << std::endl;
            totalArea += shape->getArea();
            delete shape;
        }
        if (type == "Rectangle")
        {
            double l, w;
            fs >> l >> w;
            Shape* shape = new Rectangle(l, w);
            std::cout << "Rectangle的面积为：" << shape->getArea() << std::endl;
            totalArea += shape->getArea();
            delete shape;
        }
    }
    std::cout << "总面积为：" << totalArea << std::endl;
    fs.close();
    return 0;
}
