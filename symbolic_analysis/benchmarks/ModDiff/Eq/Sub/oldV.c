#include <stdio.h>

double snippet(void) {
		int a = 5;
		int b = 900;
		int c=a-b;
		return c;
	}

int main(int argc, char *argv[]) {
    double result = snippet();
    printf("Result: %f\n", (double)result);
    
    return 0;
}
