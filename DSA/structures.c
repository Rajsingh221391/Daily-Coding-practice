/*Write a C program that:
1. Defines a structure named Employee.
2. Contains three members:
   - id — integer
   - name — character array of size 30
   - salary — float
3. Declares one structure variable named e1.
4. Takes all three values from the user.
5. Displays the entered information.*/

#include <stdio.h>

struct employee
{
    int id;
    char name[30];
    float salary;
};

int main(void)
{
    struct employee e1;

    printf("Enter the employee name:");
    fgets(e1.name,sizeof(e1.name),stdin);
    printf("Enter the id number of the employee:");
    scanf("%d", &e1.id);
    printf("Enter the salary of the employee:");
    scanf("%f", &e1.salary);

    printf("%s", e1.name);
    printf("%d\n", e1.id);
    printf("%.2f\n", e1.salary);
}