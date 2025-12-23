#include <stdio.h>

int snippet(void) {
		int a = 5;
		int b = 900;
		int c=a;
		for (int i=0;i<3;++i)
			c-=b;
		return c;
	}

int main(int argc, char *argv[]) {
    int result = snippet();
    printf("Result: %f\n", (double)result);
    
    return 0;
}
