/* Küçük 3B FDTD çözücü (düzgün olmayan ağ, 1. derece Mur, PEC maskesi, dirençli gerilim portu).
   Derleme: gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC -o fdtd.so fdtd.c -lm
   Python arayüzü: fdtd_pcb.py */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define ID(i,j,k) (((size_t)(i)*(ny+1)+(j))*(nz+1)+(k))
static const double C0=299792458.0, E0=8.8541878128e-12, M0=1.25663706212e-6;

/* er, sg: hücre (nx*ny*nz). px/py/pz: kenar PEC maskeleri ((nx+1)*(ny+1)*(nz+1)).
   dft: 6 alan x 2 (re,im) x N ; tek frekans fd. */
int coz(int nx,int ny,int nz,const double*dx,const double*dy,const double*dz,
        const float*er,const float*sg,const unsigned char*px,const unsigned char*py,const unsigned char*pz,
        int ip,int jp,int k0,int k1,double R,double f0,double bw,double dt,int nt,double fd,
        double*vs,double*u,float*dft)
{
  size_t N=(size_t)(nx+1)*(ny+1)*(nz+1);
  float *F[6],*CA[3],*CB[3];
  for(int m=0;m<6;m++)F[m]=calloc(N,4);
  for(int m=0;m<3;m++){CA[m]=calloc(N,4);CB[m]=calloc(N,4);}
  float*Ex=F[0],*Ey=F[1],*Ez=F[2],*Hx=F[3],*Hy=F[4],*Hz=F[5];
  #define CE(a,i,j,k) ((a)[((size_t)(i)*ny+(j))*nz+(k)])
  #define CL(v,n) ((v)<0?0:((v)>(n)-1?(n)-1:(v)))
  for(int i=0;i<=nx;i++)for(int j=0;j<=ny;j++)for(int k=0;k<=nz;k++){
    size_t q=ID(i,j,k);int I=CL(i,nx),J=CL(j,ny),K=CL(k,nz),Im=CL(i-1,nx),Jm=CL(j-1,ny),Km=CL(k-1,nz);
    double e[3],s[3];
    e[0]=(CE(er,I,J,K)+CE(er,I,Jm,K)+CE(er,I,J,Km)+CE(er,I,Jm,Km))/4;s[0]=(CE(sg,I,J,K)+CE(sg,I,Jm,K)+CE(sg,I,J,Km)+CE(sg,I,Jm,Km))/4;
    e[1]=(CE(er,I,J,K)+CE(er,Im,J,K)+CE(er,I,J,Km)+CE(er,Im,J,Km))/4;s[1]=(CE(sg,I,J,K)+CE(sg,Im,J,K)+CE(sg,I,J,Km)+CE(sg,Im,J,Km))/4;
    e[2]=(CE(er,I,J,K)+CE(er,Im,J,K)+CE(er,I,Jm,K)+CE(er,Im,Jm,K))/4;s[2]=(CE(sg,I,J,K)+CE(sg,Im,J,K)+CE(sg,I,Jm,K)+CE(sg,Im,Jm,K))/4;
    const unsigned char*P[3]={px,py,pz};
    for(int m=0;m<3;m++){double a=s[m]*dt/(2*e[m]*E0);CA[m][q]=P[m][q]?0:(1-a)/(1+a);CB[m][q]=P[m][q]?0:dt/(e[m]*E0)/(1+a);}
  }
  int np=k1-k0;double Rc=R/np;double*cs=calloc(np,8);
  double wx=(dx[ip-1]+dx[ip])/2,wy=(dy[jp-1]+dy[jp])/2;
  for(int k=k0;k<k1;k++){size_t q=ID(ip,jp,k);double e=(CE(er,ip,jp,k)+CE(er,ip-1,jp,k)+CE(er,ip,jp-1,k)+CE(er,ip-1,jp-1,k))/4*E0;
    double a=dt*dz[k]/(2*Rc*e*wx*wy);CA[2][q]=(1-a)/(1+a);CB[2][q]=dt/e/(1+a);cs[k-k0]=dt/(Rc*e*wx*wy)/(1+a)/np;}
  float*ix=malloc(4*(nx+1)),*iy=malloc(4*(ny+1)),*iz=malloc(4*(nz+1)),*jx=malloc(4*(nx+1)),*jy=malloc(4*(ny+1)),*jz=malloc(4*(nz+1));
  #define INV(n,d,i1,i2) for(int i=0;i<=n;i++){i1[i]=i<n?1/d[i]:0;i2[i]=(i>0&&i<n)?2/(d[i-1]+d[i]):0;}
  INV(nx,dx,ix,jx) INV(ny,dy,iy,jy) INV(nz,dz,iz,jz)
  float cm=dt/M0;double t0=4.0/(M_PI*bw)*1.6,ta=1.0/(M_PI*bw)*1.6;
  size_t sx=(size_t)(ny+1)*(nz+1),sy=nz+1;
  double kx0=(C0*dt-dx[0])/(C0*dt+dx[0]),kx1=(C0*dt-dx[nx-1])/(C0*dt+dx[nx-1]);
  double ky0=(C0*dt-dy[0])/(C0*dt+dy[0]),ky1=(C0*dt-dy[ny-1])/(C0*dt+dy[ny-1]);
  double kz0=(C0*dt-dz[0])/(C0*dt+dz[0]),kz1=(C0*dt-dz[nz-1])/(C0*dt+dz[nz-1]);
  size_t Bx=2*sx*4,By=(size_t)(nx+1)*(nz+1)*8,Bz=(size_t)(nx+1)*(ny+1)*8;
  float*mx=malloc(Bx*4),*my=malloc(By*4),*mz=malloc(Bz*4);
  for(int n=0;n<nt;n++){
    double t=(n+0.5)*dt;double g=(t-t0)/ta;double v=exp(-g*g)*sin(2*M_PI*f0*(t-t0));vs[n]=v;
    #pragma omp parallel for schedule(static)
    for(int i=0;i<nx+1;i++)for(int j=0;j<ny+1;j++){size_t q=ID(i,j,0);
      if(j<ny)for(int k=0;k<nz;k++)Hx[q+k]-=cm*((Ez[q+k+sy]-Ez[q+k])*iy[j]-(Ey[q+k+1]-Ey[q+k])*iz[k]);
      if(i<nx)for(int k=0;k<nz;k++)Hy[q+k]-=cm*((Ex[q+k+1]-Ex[q+k])*iz[k]-(Ez[q+k+sx]-Ez[q+k])*ix[i]);
      if(i<nx&&j<ny)for(int k=0;k<nz+1;k++)Hz[q+k]-=cm*((Ey[q+k+sx]-Ey[q+k])*ix[i]-(Ex[q+k+sy]-Ex[q+k])*iy[j]);
    }
    /* Mur için eski değerler */
    #define SV(buf,o,A,q0,q1,l) {buf[8*(l)+o]=A[q0];buf[8*(l)+o+1]=A[q1];}
    for(int j=0;j<=ny;j++)for(int k=0;k<=nz;k++){size_t l=(size_t)j*(nz+1)+k;SV(mx,0,Ey,ID(0,j,k),ID(1,j,k),l)SV(mx,2,Ez,ID(0,j,k),ID(1,j,k),l)SV(mx,4,Ey,ID(nx,j,k),ID(nx-1,j,k),l)SV(mx,6,Ez,ID(nx,j,k),ID(nx-1,j,k),l)}
    for(int i=0;i<=nx;i++)for(int k=0;k<=nz;k++){size_t l=(size_t)i*(nz+1)+k;SV(my,0,Ex,ID(i,0,k),ID(i,1,k),l)SV(my,2,Ez,ID(i,0,k),ID(i,1,k),l)SV(my,4,Ex,ID(i,ny,k),ID(i,ny-1,k),l)SV(my,6,Ez,ID(i,ny,k),ID(i,ny-1,k),l)}
    for(int i=0;i<=nx;i++)for(int j=0;j<=ny;j++){size_t l=(size_t)i*(ny+1)+j;SV(mz,0,Ex,ID(i,j,0),ID(i,j,1),l)SV(mz,2,Ey,ID(i,j,0),ID(i,j,1),l)SV(mz,4,Ex,ID(i,j,nz),ID(i,j,nz-1),l)SV(mz,6,Ey,ID(i,j,nz),ID(i,j,nz-1),l)}
    #pragma omp parallel for schedule(static)
    for(int i=0;i<=nx;i++)for(int j=0;j<=ny;j++){size_t q=ID(i,j,0);
      if(i<nx&&j>0&&j<ny)for(int k=1;k<nz;k++)Ex[q+k]=CA[0][q+k]*Ex[q+k]+CB[0][q+k]*((Hz[q+k]-Hz[q+k-sy])*jy[j]-(Hy[q+k]-Hy[q+k-1])*jz[k]);
      if(j<ny&&i>0&&i<nx)for(int k=1;k<nz;k++)Ey[q+k]=CA[1][q+k]*Ey[q+k]+CB[1][q+k]*((Hx[q+k]-Hx[q+k-1])*jz[k]-(Hz[q+k]-Hz[q+k-sx])*jx[i]);
      if(i>0&&i<nx&&j>0&&j<ny)for(int k=0;k<nz;k++)Ez[q+k]=CA[2][q+k]*Ez[q+k]+CB[2][q+k]*((Hy[q+k]-Hy[q+k-sx])*jx[i]-(Hx[q+k]-Hx[q+k-sy])*jy[j]);
    }
    for(int k=k0;k<k1;k++)Ez[ID(ip,jp,k)]+=cs[k-k0]*v;
    #define MR(buf,o,A,q0,q1,l,c) A[q0]=buf[8*(l)+o+1]+(c)*(A[q1]-buf[8*(l)+o]);
    for(int j=0;j<=ny;j++)for(int k=0;k<=nz;k++){size_t l=(size_t)j*(nz+1)+k;MR(mx,0,Ey,ID(0,j,k),ID(1,j,k),l,kx0)MR(mx,2,Ez,ID(0,j,k),ID(1,j,k),l,kx0)MR(mx,4,Ey,ID(nx,j,k),ID(nx-1,j,k),l,kx1)MR(mx,6,Ez,ID(nx,j,k),ID(nx-1,j,k),l,kx1)}
    for(int i=0;i<=nx;i++)for(int k=0;k<=nz;k++){size_t l=(size_t)i*(nz+1)+k;MR(my,0,Ex,ID(i,0,k),ID(i,1,k),l,ky0)MR(my,2,Ez,ID(i,0,k),ID(i,1,k),l,ky0)MR(my,4,Ex,ID(i,ny,k),ID(i,ny-1,k),l,ky1)MR(my,6,Ez,ID(i,ny,k),ID(i,ny-1,k),l,ky1)}
    for(int i=0;i<=nx;i++)for(int j=0;j<=ny;j++){size_t l=(size_t)i*(ny+1)+j;MR(mz,0,Ex,ID(i,j,0),ID(i,j,1),l,kz0)MR(mz,2,Ey,ID(i,j,0),ID(i,j,1),l,kz0)MR(mz,4,Ex,ID(i,j,nz),ID(i,j,nz-1),l,kz1)MR(mz,6,Ey,ID(i,j,nz),ID(i,j,nz-1),l,kz1)}
    double s=0;for(int k=k0;k<k1;k++)s+=Ez[ID(ip,jp,k)]*dz[k];u[n]=s;
    if(dft&&n%8==0){double te=(n+1)*dt,th=(n+0.5)*dt;
      #pragma omp parallel for
      for(int m=0;m<6;m++){double w=2*M_PI*fd*(m<3?te:th);float c=cos(w),sn=-sin(w);float*re=dft+2*m*N,*im=re+N;for(size_t q=0;q<N;q++){re[q]+=F[m][q]*c;im[q]+=F[m][q]*sn;}}}
  }
  for(int m=0;m<6;m++)free(F[m]);for(int m=0;m<3;m++){free(CA[m]);free(CB[m]);}
  free(mx);free(my);free(mz);free(ix);free(iy);free(iz);free(jx);free(jy);free(jz);free(cs);return 0;
}
