#include <math.h>
#include <stdlib.h>
#include <stdio.h>

int perfectSquare(int num) {
    int target = (int) round(sqrt(num));
    if (target * target == num) {
        printf("PerfectSquare: %d is a Perfect Square\n", num);
        return num;
    } else {
        printf("PerfectSquare: %d is Not Perfect Square\n", num);
        return num;
    }
}

int main(int argc, char *argv[]) {
    int num = atoi(argv[1]);

    int numnum = perfectSquare(num);

    return numnum;
}