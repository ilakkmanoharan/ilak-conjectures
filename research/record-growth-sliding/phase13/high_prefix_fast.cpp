// Exhaust weight-11 seeds in strict 22-bit cylinders with bounded high-tail weight.
// Independent direct prefix generation; no claim about other cylinders.
// No claim about other cylinders.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <iostream>
#include <map>
#include <thread>
#include <vector>
using U=uint64_t;
#ifndef BLOCK_WIDTH
#define BLOCK_WIDTH 12
#endif
static constexpr unsigned B=BLOCK_WIDTH,M=1<<B;
static_assert(B>=4&&B<=15);
struct Block{unsigned a,c,o;uint16_t bits;};
std::array<Block,M> blocks;

struct Stats{U roots=0,leaves=0,unresolved=0,visited=0;unsigned maxh=0,maxL=0;};
struct Task{U x;unsigned o,remain;};
std::vector<Task> tasks;
std::vector<mpz_class> p3;
std::vector<unsigned> th,classes;
std::vector<U> low3;
std::vector<std::array<std::array<unsigned char,M>,B>> patterns;
unsigned H=22,K=11,cap=4096,maxTail=3;
inline void step(mpz_class&x,unsigned w){if(w){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);}mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);}
inline void blockstep(mpz_class&x,const Block&b){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),b.a);mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),b.c);mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),B);}
void prepare(){
 for(unsigned r=0;r<M;++r){auto&b=blocks[r];unsigned x=r;b.a=1;b.c=0;b.o=0;b.bits=0;for(unsigned k=0;k<B;++k){unsigned w=x&1;if(w){b.a*=3;b.c=3*b.c+(1u<<k);++b.o;b.bits|=uint16_t(1)<<k;x=(3*x+1)/2;}else x/=2;}}
 classes.resize(cap+1);std::map<unsigned,unsigned> index;
 for(unsigned j=0;j+B<=cap;++j){unsigned bits=0;for(unsigned k=0;k<B;++k)bits|=(th[j+k+1]-th[j+k])<<k;
  auto it=index.find(bits);
  if(it==index.end()){
   unsigned id=patterns.size();index.emplace(bits,id);patterns.emplace_back();auto&p=patterns.back();
   for(unsigned s=0;s<B;++s)for(unsigned r=0;r<M;++r){int slack=s;unsigned f=0;for(unsigned i=0;i<B;++i){slack+=int((blocks[r].bits>>i)&1)-int((bits>>i)&1);if(slack<0){f=i+1;break;}}p[s][r]=f;}
   classes[j]=id;
  }else classes[j]=it->second;
 }
}
inline unsigned hit(unsigned j,unsigned o,unsigned r){unsigned s=o-th[j];return s<B?patterns[classes[j]][s][r]:0;}
inline void leaf(const mpz_class&x,unsigned o,unsigned j,unsigned alt,unsigned oo,Stats&st){
 ++st.leaves;++st.visited;unsigned L=j+1;st.maxL=std::max(st.maxL,L);
 U xl=U(mpz_get_ui(x.get_mpz_t()))+low3[o];xl=(alt?3*xl+1:xl)>>1;
 unsigned k=L,odd=oo;std::array<unsigned,63/B> hist;unsigned used=0;
 for(;used<63/B&&k+B<=cap;++used){unsigned r=xl&(M-1),f=hit(k,odd,r);if(f){st.maxh=std::max(st.maxh,k+f);return;}hist[used]=r;auto&b=blocks[r];xl=(xl*b.a+b.c)>>B;odd+=b.o;k+=B;}
 mpz_class y=x+p3[o];step(y,alt);for(unsigned i=0;i<used;++i)blockstep(y,blocks[hist[i]]);
 while(k+B<=cap){unsigned r=mpz_get_ui(y.get_mpz_t())&(M-1),f=hit(k,odd,r);if(f){st.maxh=std::max(st.maxh,k+f);return;}auto&b=blocks[r];blockstep(y,b);odd+=b.o;k+=B;}
 while(k<cap){unsigned w=mpz_odd_p(y.get_mpz_t())!=0;++k;odd+=w;if(odd<th[k]){st.maxh=std::max(st.maxh,k);return;}step(y,w);}++st.unresolved;
}
void visit(mpz_class x,unsigned o,unsigned L,unsigned rem,Stats&st){
 ++st.visited;if(!rem){++st.leaves;st.maxL=std::max(st.maxL,L);}
 for(unsigned j=L;j<cap;++j){unsigned w=mpz_odd_p(x.get_mpz_t())!=0;
  if(rem){unsigned alt=1-w,oo=o+alt;if(oo>=th[j+1]){if(rem==1)leaf(x,o,j,alt,oo,st);else{mpz_class y=x+p3[o];step(y,alt);visit(std::move(y),oo,j+1,rem-1,st);}}}
  o+=w;if(o<th[j+1]){if(!rem)st.maxh=std::max(st.maxh,j+1);return;}step(x,w);
 }
 ++st.unresolved;
}
int main(int argc,char**argv){
 maxTail=argc>1?std::stoul(argv[1]):3;unsigned workers=argc>2?std::stoul(argv[2]):8;
 if(maxTail>K||workers<1||workers>32)return 3;
 th.resize(cap+1);p3.push_back(1);mpz_class p2=1;unsigned o=0;
 for(unsigned j=1;j<=cap;++j){p2*=2;while(p3.back()<=p2){p3.push_back(p3.back()*3);++o;}th[j]=o;}
 while(p3.size()<=cap)p3.push_back(p3.back()*3);
 for(auto&p:p3)low3.push_back(U(mpz_get_ui(p.get_mpz_t())));
 prepare();
 for(unsigned r0=0;r0<(1u<<H);++r0){unsigned p=__builtin_popcount(r0);if(p>K||K-p>maxTail)continue;
  U x=r0+1;unsigned oo=0;bool ok=true;
  for(unsigned j=1;j<=H;++j){unsigned w=x&1;oo+=w;if(oo<th[j]){ok=false;break;}x=w?(3*x+1)/2:x/2;}
  if(ok)tasks.push_back({x,oo,K-p});
 }
 std::atomic<size_t> next{0};std::vector<std::vector<Stats>> part(workers,std::vector<Stats>(maxTail+1));std::vector<std::thread> pool;
 for(unsigned i=0;i<workers;++i)pool.emplace_back([&,i]{for(;;){size_t j=next.fetch_add(1);if(j>=tasks.size())break;auto&t=tasks[j];auto&st=part[i][t.remain];++st.roots;visit(mpz_class(static_cast<unsigned long>(t.x)),t.o,H,t.remain,st);}});
 for(auto&t:pool)t.join();std::vector<Stats> total(maxTail+1);
 for(auto&p:part)for(unsigned k=0;k<=maxTail;++k){auto&v=total[k];auto&w=p[k];v.roots+=w.roots;v.leaves+=w.leaves;v.unresolved+=w.unresolved;v.visited+=w.visited;v.maxh=std::max(v.maxh,w.maxh);v.maxL=std::max(v.maxL,w.maxL);}
 std::cout<<"{\"H\":"<<H<<",\"K\":"<<K<<",\"max_tail\":"<<maxTail<<",\"cap\":"<<cap<<",\"rows\":[";
 for(unsigned d=0;d<=maxTail;++d){if(d)std::cout<<",";auto&v=total[d];std::cout<<"{\"tail_weight\":"<<d<<",\"strict_roots\":"<<v.roots<<",\"admissible_children\":"<<v.leaves<<",\"unresolved_nodes\":"<<v.unresolved<<",\"visited\":"<<v.visited<<",\"max_first_failure\":"<<v.maxh<<",\"max_last_lift_horizon\":"<<v.maxL<<"}";}
 std::cout<<"]}\n";
}
