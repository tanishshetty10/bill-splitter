
#include <stdio.h>

int main()
{
    int g[10][10], visited[10] = {0};
    int q[100], front = 0, rear = -1;
    int n, start, i, j, v;

    printf("Enter number of vertices: ");
    scanf("%d", &n);

    printf("Enter adjacency matrix:\n");
    for(i = 0; i < n; i++)
        for(j = 0; j < n; j++)
            scanf("%d", &g[i][j]);

    printf("Enter starting vertex: ");
    scanf("%d", &start);

    q[++rear] = start;
    visited[start] = 1;

    printf("BFS Traversal: ");

    while(front <= rear)
    {
        v = q[front++];
        printf("%d ", v);

        for(i = 0; i < n; i++)
        {
            if(g[v][i] == 1 && visited[i] == 0)
            {
                q[++rear] = i;
                visited[i] = 1;
            }
        }
    }

    return 0;
}
