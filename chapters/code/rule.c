int is_leap(int year)
{
    /* tag::rule[] */
    if (year % 400 == 0) return 1;
    if (year % 100 == 0) return 0;
    return year % 4 == 0;
    /* end::rule[] */
}
