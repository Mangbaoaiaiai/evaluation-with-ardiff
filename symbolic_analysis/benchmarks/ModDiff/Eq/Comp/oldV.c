#include <stdio.h>

double snippet(void) {
		int x=2;
		int y=3;
		int z =0;
		if (x>y)
		    z =1;
		else
			z =0;
		if (z!=1) {
			int tmp=y;
			y=x;
			x=tmp;
		}
		return y;
	}

int main(int argc, char *argv[]) {
    double result = snippet();
    printf("Result: %f\n", (double)result);
    
    return 0;
}
