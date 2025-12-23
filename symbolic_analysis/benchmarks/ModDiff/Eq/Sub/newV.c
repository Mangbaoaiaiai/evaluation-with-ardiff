#include <stdio.h>

double snippet(void) {
		int a = 900;
		int b = 5;
		int c=b-a;
		return c;
	}

int main(int argc, char *argv[]) {
    double result = snippet();
    printf("Result: %f\n", (double)result);
    
    return 0;
}
