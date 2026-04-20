#include <iostream>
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
