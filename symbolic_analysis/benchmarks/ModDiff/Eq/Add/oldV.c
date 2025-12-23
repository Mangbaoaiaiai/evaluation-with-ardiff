#include <stdio.h>

double snippet(int a, int b) {
        int c = a + b;
        return c;
    }

int main(int argc, char *argv[]) {
    if (argc != 3) {
        printf("Usage: %s <a> <b>\n", argv[0]);
        return 1;
    }

    int a = atoi(argv[1]);
    int b = atoi(argv[2]);

    double result = snippet(a, b);
    printf("Result: %f\n", result);

    return 0;
}
