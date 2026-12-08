// Fig. 13, endless eye watch: the kernel. Double pendulum of two uniform rods (m = 1 kg, l = 1 m, g = 9.8 m/s^2) and its twin,
// classical RK4 in float64, the same equations, constants and step as the Kaggle runs (tools/fig13/eye_time/kaggle_eyetime.py):
//   M(q1 - q2) = [[A, C cos], [C cos, B]],  w = M^-1 p,  dp1/dt = -C w1 w2 sin(q1 - q2) - U1 sin q1,  dp2/dt = +C w1 w2 sin(q1 - q2) - U2 sin q2.
// Kicks are held in blocks of LANE and stepped together, so the compiler uses the vector sin/cos of glibc (libmvec, AVX-512, error
// below 4 units in the last place). Build: gcc -O3 -fopenmp -march=native -ffast-math -fPIC -shared dp_kernel.c -o dp_kernel.so -lm
// (engine.py builds it). Arithmetic differs from the GPU run in the last bits; checks.py and the engine's 2000 s check show that the
// parting steps agree (the twin starts 1e-4 rad away, 12 orders of magnitude above the rounding).
// A kick whose twin gap reaches sqrt(thr2) stops at that step and keeps its state of that step (as on the GPU).
#include <math.h>
#include <stdint.h>
#define LANE 16
static double A,B,C,U1,U2; static int PROJ=0;
void setp(double a,double b,double c,double u1,double u2){A=a;B=b;C=c;U1=u1;U2=u2;}
void setproj(int on){PROJ=on;}
// Energy projection (Hairer, Lubich, Wanner, Geometric Numerical Integration, IV.4): the pendulum conserves its energy exactly, so after
// each RK4 step the state is moved back onto its own energy E0 along grad H: x <- x - (H(x) - E0) grad H / |grad H|^2 (one Newton step;
// the defect left is of order (H - E0)^2). grad H = (-dp1/dt, -dp2/dt, w1, w2) in the order (q1, q2, p1, p2).
static inline void project(double y[4][LANE], const double*e0){
  #pragma omp simd
  for(int j=0;j<LANE;j++){
    double q1=y[0][j],q2=y[1][j],p1=y[2][j],p2=y[3][j];
    double d=q1-q2, cs=cos(d), sn=sin(d), det=A*B-C*C*cs*cs;
    double w1=(B*p1-C*cs*p2)/det, w2=(A*p2-C*cs*p1)/det, e=C*w1*w2*sn;
    double Hn=0.5*(w1*p1+w2*p2)+U1*(1-cos(q1))+U2*(1-cos(q2));
    double g1=e+U1*sin(q1), g2=-e+U2*sin(q2), g3=w1, g4=w2, gg=g1*g1+g2*g2+g3*g3+g4*g4;
    double f=(Hn-e0[j])/gg;
    y[0][j]=q1-f*g1; y[1][j]=q2-f*g2; y[2][j]=p1-f*g3; y[3][j]=p2-f*g4;
  }
}
// one RK4 step of LANE pendulums held in y[4][LANE] (q1,q2,p1,p2)
static inline void step(double y[4][LANE], double h){
  double k[4][4][LANE], z[4][LANE];
  for(int st=0;st<4;st++){
    double f = st==0?0.0:(st==3?h:0.5*h);
    #pragma omp simd
    for(int j=0;j<LANE;j++){
      double q1=y[0][j],q2=y[1][j],p1=y[2][j],p2=y[3][j];
      if(st){q1+=f*k[st-1][0][j];q2+=f*k[st-1][1][j];p1+=f*k[st-1][2][j];p2+=f*k[st-1][3][j];}
      double d=q1-q2, cs=cos(d), sn=sin(d), det=A*B-C*C*cs*cs;
      double w1=(B*p1-C*cs*p2)/det, w2=(A*p2-C*cs*p1)/det, e=C*w1*w2*sn;
      k[st][0][j]=w1;k[st][1][j]=w2;k[st][2][j]=-e-U1*sin(q1);k[st][3][j]=e-U2*sin(q2);
    }
  }
  for(int c=0;c<4;c++){
    #pragma omp simd
    for(int j=0;j<LANE;j++) y[c][j]+=h/6*(k[0][c][j]+2*k[1][c][j]+2*k[2][c][j]+k[3][c][j]);
  }
}
// T1, T2: first step at which the gap reached sqrt(thrA2) = 1e-3 and sqrt(thrB2) = 1e-2 (-1 = not yet). With TS (gap 0.1) they give three
// crossing times t1 < t2 < t3 whose spacing tells the growth law: (t3 - t2)/(t2 - t1) = 1 for exponential growth (chaos), about 10 for
// linear growth (two regular orbits drifting apart in phase, "shear"), 10^(1/p) for growth like t^p.
void advance(double*S,int64_t*TS,int64_t*T1,int64_t*T2,const double*E0,int64_t n,int64_t k0,int64_t nsteps,double h,double thr2,double thrA2,double thrB2){
  #pragma omp parallel for schedule(dynamic,1)
  for(int64_t b=0;b<n;b+=LANE){
    double y[4][LANE], r[4][LANE]; int64_t ts[LANE], t1[LANE], t2[LANE]; int alive=0;
    for(int c=0;c<4;c++) for(int j=0;j<LANE;j++){y[c][j]=S[c*n+b+j]; r[c][j]=S[(c+4)*n+b+j];}
    for(int j=0;j<LANE;j++){ts[j]=TS[b+j]; t1[j]=T1[b+j]; t2[j]=T2[b+j]; alive+=ts[j]<0;}
    if(!alive) continue;
    double y0[4][LANE], r0[4][LANE], ey[LANE], er[LANE];
    for(int j=0;j<LANE;j++){ey[j]=E0[b+j]; er[j]=E0[n+b+j];}
    for(int64_t k=k0+1;k<=k0+nsteps;k++){
      step(y,h); step(r,h); if(PROJ){project(y,ey); project(r,er);} int left=0;
      for(int j=0;j<LANE;j++){
        if(ts[j]>=0) continue;
        double gap=(y[0][j]-r[0][j])*(y[0][j]-r[0][j])+(y[1][j]-r[1][j])*(y[1][j]-r[1][j])+(y[2][j]-r[2][j])*(y[2][j]-r[2][j])+(y[3][j]-r[3][j])*(y[3][j]-r[3][j]);
        if(t1[j]<0 && gap>=thrA2) t1[j]=k;
        if(t2[j]<0 && gap>=thrB2) t2[j]=k;
        if(gap>=thr2){ts[j]=k; for(int c=0;c<4;c++){y0[c][j]=y[c][j]; r0[c][j]=r[c][j];}} else left++;
      }
      if(!left) break;
    }
    // a parted kick keeps the state of its parting step (stops there, as on the GPU)
    for(int j=0;j<LANE;j++) if(ts[j]>=0 && TS[b+j]<0) for(int c=0;c<4;c++){y[c][j]=y0[c][j]; r[c][j]=r0[c][j];}
    for(int c=0;c<4;c++) for(int j=0;j<LANE;j++){ if(TS[b+j]<0){S[c*n+b+j]=y[c][j]; S[(c+4)*n+b+j]=r[c][j];}}
    for(int j=0;j<LANE;j++){TS[b+j]=ts[j]; T1[b+j]=t1[j]; T2[b+j]=t2[j];}
  }
}
