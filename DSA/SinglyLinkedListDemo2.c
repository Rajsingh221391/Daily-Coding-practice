#include <stdio.h>
#include <stdlib.h>
struct node
{
    int data;
    struct node *next;
};

int main()
{
    struct node *head = NULL;
    struct node *temp = NULL;
    struct node *newNode;

    int n;//number of nodes

    printf("Enter the numebr of the nodes:");
    scanf("%d", &n);

    for (int i = 0; i < n;i++)
    {
        newNode = malloc(sizeof(struct node));

        if(newNode==NULL)
        {
            printf("Memory allocation failed!");
            return 1;
        }

        printf("Enter the data to be filled in the node %d:",i+1);
        scanf("%d", &newNode->data);

        newNode->next = NULL;

        if(head==NULL)
        {
            head = newNode;
        }
        else
        {
            temp->next = newNode;
        }
        temp = newNode;
    }

    printf("Linked list:");

    temp = head;

    while(temp!=NULL)
    {
        printf("%d->", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");

    //free the current node and jump to next node to free it.
    temp = head;
    while(temp!=NULL)
    {
        struct node *nextNode = temp->next;
        free(temp);
        temp = nextNode;
    }
    return 0;
}
