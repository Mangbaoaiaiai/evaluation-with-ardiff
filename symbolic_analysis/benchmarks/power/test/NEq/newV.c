#include <stdio.h>

int snippet(int x, int y) {
        int result = 0; 
        int path = 0;
        if (x > 0) {
            if (y == x * x) {
                path = 1;
            } 
            else {
                path = 2;
            }
            if (y > 8) {
                if (path == 1)
                    result = 3;
                if (path == 2)
                    result = 13+5;//change
            } 
            else {
                if (path == 1)
                    result = 4;
                if (path == 2)
                    result = 14;
            }
        }
        result = result + 10;//change
        return result;
    }

int main(int argc, char *argv[]) {
    if (argc != 3) {
        printf("Usage: %s <x> <y>\n", argv[0]);
        return 1;
    }

    int x = atoi(argv[1]);
    int y = atoi(argv[2]);

    int result = snippet(x, y);
    printf("Result: %d\n", result);

    return 0;
}
