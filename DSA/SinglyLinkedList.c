
#include <stdio.h>
#include <stdlib.h>

struct Node
{
    int data;
    struct Node *next;
};

int main()
{
    struct Node *head;
    struct Node *second;
    struct Node *temp;

    head = malloc(sizeof(struct Node));
    second = malloc(sizeof(struct Node));

    if (head == NULL || second == NULL)
    {
        free(head);
        free(second);
        return 1;
    }

    head->data = 10;
    second->data = 50;

    head->next = second;
    second->next = NULL;

    temp = head;

    while (temp != NULL)
    {
        printf("%d -> ", temp->data);
        temp = temp->next;
    }

    printf("NULL\n");

    free(second);
    free(head);

    return 0;
}

