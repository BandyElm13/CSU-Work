#include <math.h>
#include <stdlib.h>
#include <stdio.h>

long long factorio(int num) {
    if (num == 0 || num == 1) {
        return 1;
    }
    return (long long) num * factorio(num - 1);
}

 int main(int argc, char *argv[]) {
    int num = atoi(argv[1]);
    long long numnum = factorio(num);
    printf("Factorial: %d = %lld\n", num, numnum);
    if (numnum > 255) {
        return (int) (numnum % 255);
    }
    return (int) numnum;
 }