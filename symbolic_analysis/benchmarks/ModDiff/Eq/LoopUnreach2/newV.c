#include <stdio.h>

int snippet(int a, int b) {
		int c=0;
		if (a<0) {
			if (a==b) {
				for (int i = 1; i <= a; ++i)
					c += b;
			}
		}
		return c;
	}

int main(int argc, char *argv[]) {
    if (argc != 3) {
        printf("Usage: %s <a> <b>\n", argv[0]);
        return 1;
    }

    int a = atoi(argv[1]);
    int b = atoi(argv[2]);

    int result = snippet(a, b);
    printf("Result: %d\n", result);

    return 0;
}
