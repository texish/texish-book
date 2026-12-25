#include <stdio.h>
#include <stdlib.h>

int is_leap(int year);

int main(int argc, char *argv[])
{
    for (int i = 1; i < argc; i++) {
        int year = atoi(argv[i]);
        printf("%d %s\n", year, is_leap(year) ? "leap" : "common");
    }
    return 0;
}
