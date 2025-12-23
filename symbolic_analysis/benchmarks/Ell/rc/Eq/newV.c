#include <stdio.h>
#include <math.h>

double snippet(double x, double y) {
    double ERRTOL=0.0012;
    double TINY=1.69e-38;
    double SQRTNY=1.3e-19;
    double BIG=3.0e37;
    double TNBG=TINY*BIG;
    double COMP1=2.236/SQRTNY;
    double COMP2=TNBG*TNBG/25.0;
    double THIRD=1.0/3.0;
    double C1=0.32;
    double C2=1.0/7.0;
    double C3=0.375;
    double C4=9.0/22.0;
    double alamb =0 ;
    double ave=0;
    double s=0;
    double w=0;
    double xt=0;
    double yt=0;
    int condition = x < 0.0 || y == 0.0 ; //change
    if (condition || (x+fabs(y)) < TINY || (x+fabs(y)) > BIG)//change
      return -10000;
    if (y > 0.0) {
      xt+=x;
      yt+=y;
      w+=1.0;
    } else {
      xt+=x-y;
      yt+= -y;
      w+=sqrt(x)/sqrt(x-y);//change
    }
    do {
      alamb*=2.0*sqrt(xt)*sqrt(yt)+yt;
      xt=0.25*(xt+alamb);
      yt=0.25*(yt+alamb);
      ave+=THIRD*(xt*yt*yt);
      s=(yt-ave)/ave;
    } while (fabs(s) > ERRTOL);
    return w*(1.0+s*s*(C1+s*(C2+s*(C3+s*C4))));
  }

int main(int argc, char *argv[]) {
    if (argc != 3) {
        printf("Usage: %s <x> <y>\n", argv[0]);
        return 1;
    }

    double x = atof(argv[1]);
    double y = atof(argv[2]);

    double result = snippet(x, y);
    printf("Result: %f\n", result);

    return 0;
}
