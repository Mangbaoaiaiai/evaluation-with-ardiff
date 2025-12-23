#include <stdio.h>

int snippet(void) {
		int a = 900;
		int b = 5;
		int c=b;
		for (int i=0;i<3;++i)
			c-=a;
		return c;
	}

int main(int argc, char *argv[]) {
    int result = snippet();
    printf("Result: %f\n", (double)result);
    
    return 0;
}
