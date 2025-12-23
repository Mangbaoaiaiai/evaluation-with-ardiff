#include <stdio.h>

double snippet(double a, double b) {
        if (b < a)//change
            return a;//change
        else
            return b;//change
    }

int main(int argc, char *argv[]) {
    if (argc != 3) {
        printf("Usage: %s <a> <b>\n", argv[0]);
        return 1;
    }

    double a = atof(argv[1]);
    double b = atof(argv[2]);

    double result = snippet(a, b);
    printf("Result: %f\n", result);

    return 0;
}
