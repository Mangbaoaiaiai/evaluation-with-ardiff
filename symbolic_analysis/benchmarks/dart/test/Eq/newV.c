#include <stdio.h>

double snippet(int x, int y) {
        if (x*x*x > 0){
            if(y==10)//change
                return 1000;
        } else {
            if (0)//change
                return -1000;
        }
        return 0;
    }

int main(int argc, char *argv[]) {
    if (argc != 3) {
        printf("Usage: %s <x> <y>\n", argv[0]);
        return 1;
    }

    int x = atoi(argv[1]);
    int y = atoi(argv[2]);

    double result = snippet(x, y);
    printf("Result: %f\n", result);

    return 0;
}
