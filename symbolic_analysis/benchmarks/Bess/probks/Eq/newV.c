#include <stdio.h>
#include <math.h>

double snippet(double alam) {
        double EPS1=1.0e-6;
        double EPS2=1.0e-16;
        double j = 0;
        double a2 =0;
        double fac=2.0;
        double sum=0.0;
        double term =0;
        double termbf=0.0;
        a2 = -2.0*alam*alam;
        for (j=1;j<=alam;j++) {
            term=2.0*exp(a2*j*j);//change
            sum += term;
            if (j >= EPS1 || j >=EPS2)
                return sum;
            termbf=fabs(term);
        }
        return fac-1.0;//change
    }

int main(int argc, char *argv[]) {
    if (argc != 2) {
        printf("Usage: %s <alam>\n", argv[0]);
        return 1;
    }

    double alam = atof(argv[1]);

    double result = snippet(alam);
    printf("Result: %f\n", result);

    return 0;
}
