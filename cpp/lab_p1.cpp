#include <iostream>
using namespace std;

struct Student
{
    int roll;
    float marks;
};

Student getStudent()
{
    Student s;

    cout << "Enter roll number: ";
    cin >> s.roll;

    cout << "Enter marks: ";
    cin >> s.marks;

    return s;
}

int main()
{
    Student s1;

    s1 = getStudent();

    cout << "\nStudent Details\n";
    cout << "Roll: " << s1.roll << endl;
    cout << "Marks: " << s1.marks << endl;

    return 0;
}