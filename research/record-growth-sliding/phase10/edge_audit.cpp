// Exact parent-child certificate audit on reachable admissible nodes.
// Separate from the depth-nine completeness computation.
#include <gmpxx.h>
#include <array>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using N=uint64_t;
constexpr unsigned cap=4096,K=128;
unsigned depth;
std::vector<mpz_class> pow3;
std::vector<unsigned> th;
struct Frame{mpz_class x;unsigned o,j;};
struct Stats{N edges=0,term=0,near8=0,downmatch=0,upmatch=0,terminal_two_even=0;std::array<N,4> budget{},terminal_budget{},near_budget{};unsigned maxdelay=0;mpz_class lagparent,lagchild;unsigned lagh=0,laghc=0,lagj=0;};
Stats stats;
inline unsigned parity(const mpz_class&x){return mpz_odd_p(x.get_mpz_t())!=0;}
inline void step(mpz_class &x,unsigned w){
 if(w){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);}
 mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);
}
unsigned budget_failure(mpz_class x,unsigned d,unsigned w){
 // B=3^(1-w)*2^(d-1): certificate is 3^(a+1-w)<=2^(k-d+1).
 unsigned a=0;
 for(unsigned k=1;k<=K;++k){
  unsigned v=parity(x);a+=v;
  if(k>=d-1 && a+1-w<th[k-d+1])return k;
  step(x,v);
 }
 return K+1;
}
unsigned visit(mpz_class x,unsigned o,unsigned L,unsigned d,const mpz_class&r){
 std::vector<Frame> frames;
 unsigned h=0;
 for(unsigned j=L;j<cap;++j){
  if(d<depth)frames.push_back({x,o,j});
  unsigned w=parity(x);o+=w;
  if(o<th[j+1]){h=j+1;break;}
  step(x,w);
 }
 if(!h){std::cerr<<"Unresolved cap";std::exit(3);}
 if(d==depth)return h;
 for(auto &f:frames){
  unsigned j=f.j,w=parity(f.x),a=f.o,alt=1-w;
  if(a+alt<th[j+1])continue;
  mpz_class y=f.x+pow3[a],p=f.x;step(y,alt);step(p,w);
  mpz_class lift=1;mpz_mul_2exp(lift.get_mpz_t(),lift.get_mpz_t(),j);mpz_class n=r+lift;
  unsigned hc=visit(y,a+alt,j+1,d+1,n);
  ++stats.edges;unsigned dist=h-j;
  if(dist==1)++stats.term;if(dist<=8)++stats.near8;
  mpz_class delta=y-p;
  if(mpz_divisible_2exp_p(delta.get_mpz_t(),dist-1)){
   if(w){++stats.downmatch;if(hc>h)std::abort();}
   else {++stats.upmatch;if(hc<=h)std::abort();}
  }
  if(dist==1 && mpz_divisible_2exp_p(y.get_mpz_t(),2)){++stats.terminal_two_even;if(hc>h+2)std::abort();}
  unsigned k=budget_failure(y,dist,w);
  if(k<=K && hc>j+1+k)std::abort();
  for(unsigned b=0;b<4;++b){unsigned cut=8u<<(b+((b>0)?1:0)); // 8,32,64,128
    if(k<=cut){++stats.budget[b];if(dist==1)++stats.terminal_budget[b];if(dist<=8)++stats.near_budget[b];}
  }
  if(hc>h && hc-h>stats.maxdelay){stats.maxdelay=hc-h;stats.lagparent=r;stats.lagchild=n;stats.lagh=h;stats.laghc=hc;stats.lagj=j;}
 }
 return h;
}
int main(int argc,char**argv){
 depth=argc>1?std::stoul(argv[1]):7;
 if(depth>8)return 3;
 th.resize(cap+1);th[0]=1;pow3.push_back(1);mpz_class p2=1;unsigned o=0;
 for(unsigned j=1;j<=cap;++j){p2*=2;while(pow3.back()<=p2){pow3.push_back(pow3.back()*3);++o;}th[j]=o;}
 while(pow3.size()<=cap)pow3.push_back(pow3.back()*3);
 visit(1,0,0,0,1);
 std::cout<<"{\"depth\":"<<depth<<",\"edges\":"<<stats.edges<<",\"terminal\":"<<stats.term<<",\"near8\":"<<stats.near8
 <<",\"downward_matching_certificates\":"<<stats.downmatch<<",\"upward_matching_survive_parent_horizon\":"<<stats.upmatch<<",\"terminal_two_even_certificates\":"<<stats.terminal_two_even
 <<",\"budget_rows\":[";
 for(unsigned b=0;b<4;++b){if(b)std::cout<<",";unsigned cut=8u<<(b+((b>0)?1:0));
  std::cout<<"{\"lookahead\":"<<cut<<",\"all_edges\":"<<stats.budget[b]<<",\"terminal\":"<<stats.terminal_budget[b]<<",\"near8\":"<<stats.near_budget[b]<<"}";
 }
 std::cout<<"],\"max_delay\":"<<stats.maxdelay<<",\"lag_witness\":{\"parent\":\""<<stats.lagparent<<"\",\"child\":\""<<stats.lagchild<<"\",\"parent_h\":"<<stats.lagh<<",\"child_h\":"<<stats.laghc<<",\"lift_j\":"<<stats.lagj<<"}}\n";
}
