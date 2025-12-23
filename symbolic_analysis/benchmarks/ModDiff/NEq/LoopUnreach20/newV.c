#include <stdio.h>

int snippet(int x) {
		if (x>=18 && x<22) {
			int c = 1;
			if (x < 0) {
				for (int i = 1; i <= 20; ++i)
					c -= x;
			}
			return c;
		}
		return 0;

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
