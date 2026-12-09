#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <unordered_set>
#include <vector>
using namespace std;using U=uint64_t;using I=__int128_t;
struct Canon {
 int n, a[10]{},col[10]{},ord[10]{},end[10]{}; U best=~U(0);
 void dfs(int p,int used,U code){if(p==n){best=min(best,code);return;}if(code>=best)return;int seen=0;for(int j=0;j<n;j++)if(!(used>>j&1)&&col[j]==col[ord[p]]){bool twin=false;for(int k=0;k<n;k++)if(seen>>k&1)if(((a[j]^a[k])&~((1<<j)|(1<<k)))==0){twin=true;break;}if(twin)continue;seen|=1<<j;U c=code;for(int q=0;q<p;q++)if(a[j]>>end[q]&1)c|=U(1)<<(p*(p-1)/2+q);end[p]=j;dfs(p+1,used|1<<j,c);}}
 U run(U g,int nn){n=nn;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(g>>(i*(i-1)/2+j)&1){a[i]|=1<<j;a[j]|=1<<i;}int colors=1;for(int i=0;i<n;i++)ord[i]=i;while(true){U key[10]{};int masks[10]{};for(int i=0;i<n;i++)masks[col[i]]|=1<<i;for(int i=0;i<n;i++){key[i]=col[i];for(int c=0;c<colors;c++)key[i]=(key[i]<<4)|__builtin_popcount(a[i]&masks[c]);}sort(ord,ord+n,[&](int i,int j){return key[i]<key[j];});int nc=0;for(int i=0;i<n;i++){if(i==0||key[ord[i]]!=key[ord[i-1]])nc++;col[ord[i]]=nc-1;}if(nc==colors)break;colors=nc;}dfs(0,0,0);return best;}
};
int signature(const int *a,int n,int mask){I M[10][10]{};int v[10],s=0,m=0;for(int i=0;i<n;i++)if(mask>>i&1)v[s++]=i;for(int i=0;i<s;i++){int deg=__builtin_popcount(a[v[i]]&mask);m+=deg;M[i][i]=deg-2;for(int j=0;j<i;j++)M[i][j]=M[j][i]=(a[v[i]]>>v[j])&1;}m/=2;int pos=0,neg=0;I prev=1;for(int p=0;p<s;p++){int d=p;while(d<s&&!M[d][d])d++;if(d==s){int i=p,j=p;bool found=false;for(i=p;i<s&&!found;i++)for(j=i+1;j<s;j++)if(M[i][j]){found=true;break;}if(!found)break;--i;for(int k=p;k<s;k++)if(k!=i){M[i][k]+=M[j][k];M[k][i]=M[i][k];}M[i][i]=2*M[i][j];d=i;}
 if(d!=p){for(int k=p;k<s;k++)swap(M[p][k],M[d][k]);for(int k=p;k<s;k++)swap(M[k][p],M[k][d]);}I pivot=M[p][p];assert(pivot);if((pivot>0)==(prev>0))pos++;else neg++;for(int i=p+1;i<s;i++)for(int j=i;j<s;j++){I num=pivot*M[i][j]-M[i][p]*M[p][j];assert(num%prev==0);M[i][j]=M[j][i]=num/prev;}prev=pivot;}
 int zero=s-pos-neg;return 2*pos+zero-m;}
// Second exact arithmetic method: Newton identities and Descartes' rule for real-rooted polynomials.
int signature_poly(const int *a,int n,int mask){
 int v[10],s=0,m=0;for(int i=0;i<n;i++)if(mask>>i&1)v[s++]=i;
 long long A[10][10]{},P[10][10]{},T[10][10]{},tr[11]{},coef[11]{};coef[0]=1;
 for(int i=0;i<s;i++){int deg=__builtin_popcount(a[v[i]]&mask);m+=deg;A[i][i]=deg-2;P[i][i]=1;for(int j=0;j<i;j++)A[i][j]=A[j][i]=(a[v[i]]>>v[j])&1;}
 m/=2;
 for(int k=1;k<=s;k++){for(int i=0;i<s;i++)for(int j=0;j<s;j++){long long sum=0;for(int h=0;h<s;h++)sum+=P[i][h]*A[h][j];T[i][j]=sum;}for(int i=0;i<s;i++)for(int j=0;j<s;j++)P[i][j]=T[i][j];for(int i=0;i<s;i++)tr[k]+=P[i][i];I sum=0;for(int j=1;j<=k;j++)sum+=(I)coef[k-j]*tr[j];assert(sum%k==0);coef[k]=(long long)(-sum/k);assert((I)coef[k]==-sum/k);}
 int pos=0,neg=0,prevp=0,prevn=0,last=0;for(int k=0;k<=s;k++)if(coef[k]){int sign=coef[k]>0?1:-1,signn=(k%2)?-sign:sign;if(prevp&&sign!=prevp)pos++;if(prevn&&signn!=prevn)neg++;prevp=sign;prevn=signn;last=k;}int zero=s-last;assert(pos+neg==last);return 2*pos+zero-m;
}
int main(){vector<U> old{0};int expected[]={0,1,1,2,6,21,112,853,11117,261080};for(int n=1;n<=10;n++){if(n>1){unordered_set<U> next;next.reserve(n==10?100000:expected[n]*2);for(U g:old)for(int b=1;b<(1<<(n-1));b++){if(n==10 && __builtin_popcountll(g)+__builtin_popcount((unsigned)b)-n+1>2)continue;U h=g|(U(b)<<((n-1)*(n-2)/2));next.insert(Canon().run(h,n));}old.assign(next.begin(),next.end());sort(old.begin(),old.end());}if(n<=9)assert(old.size()==(size_t)expected[n]);int badCore=0,badSharp=0,maxsig=-100,equalities=0;for(U g:old){int a[10]{};for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(g>>(i*(i-1)/2+j)&1){a[i]|=1<<j;a[j]|=1<<i;}int mask=(1<<n)-1,c=__builtin_popcountll(g)-n+1,sg=signature(a,n,mask),core=mask;while(true){int next=core;for(int i=0;i<n;i++)if(core>>i&1 && __builtin_popcount(a[i]&core)<2)next&=~(1<<i);if(next==core)break;core=next;}int sc=signature(a,n,core);assert(sg==signature_poly(a,n,mask));assert(sc==signature_poly(a,n,core));if(sg>max(0,sc)){badCore++;cout<<"core witness "<<n<<" "<<g<<" "<<sg<<" "<<sc<<endl;}if(2*sg==c+1)equalities++;if(2*sg>c+1){badSharp++;cout<<"sharp witness "<<n<<" "<<g<<endl;}maxsig=max(maxsig,sg);}cout<<n<<(n==10?" (c<=2)":"")<<" graphs="<<old.size()<<" core_violations="<<badCore<<" sharp_violations="<<badSharp<<" maximum_signature="<<maxsig<<" sharp_equalities="<<equalities<<endl;}}
