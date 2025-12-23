#include <stdio.h>

double snippet(double a) {
        double result = 0;//change
        result = a*a;//change
        return result;//change
    }

int main(int argc, char *argv[]) {
    if (argc != 2) {
        printf("Usage: %s <a>\n", argv[0]);
        return 1;
    }

    double a = atof(argv[1]);

    double result = snippet(a);
    printf("Result: %f\n", result);

    return 0;
}
