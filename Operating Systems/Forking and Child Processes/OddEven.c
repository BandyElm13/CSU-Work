#include <math.h>
#include <stdlib.h>
#include <stdio.h>

int OddEven(int num) {
    if(num % 2 == 0) {
         printf("OddEven: %d is Even\n", num);
        return num;
    } else if(num % 2 == 1) {
        printf("OddEven: %d is Odd\n", num);
        return num;
    }
}

int main(int argc, char *argv[]) {
    int num = atoi(argv[1]);

    int numnum = OddEven(num);

    return numnum;
}