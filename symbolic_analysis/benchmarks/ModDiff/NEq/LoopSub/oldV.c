#include <stdio.h>

int snippet(int x) {
		int c=900;
		for (int i=0;i<2;++i)
			c-=5;
		return c;
	}

int main(int argc, char *argv[]) {
    if (argc != 2) {
        printf("Usage: %s <x>\n", argv[0]);
        return 1;
    }

    int x = atoi(argv[1]);

    int result = snippet(x);
    printf("Result: %d\n", result);

    return 0;
}
