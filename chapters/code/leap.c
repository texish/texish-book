#include <stdio.h>
#include <stdlib.h>

/* Is this a leap year in our calendar? */
int is_leap(int year)
{
    // tag::rule[]
    if (year % 400 == 0) return 1;
    if (year % 100 == 0) return 0;
    return year % 4 == 0;
    // end::rule[]
}

int main(int argc, char *argv[])
{
    for (int i = 1; i < argc; i++) {
        int year = atoi(argv[i]);
        printf("%d %s\n", year, is_leap(year) ? "leap" : "common");
    }
    return 0;
}
