// Exact arbitrary-precision lift enumeration with a low-word leaf fast path.
// Every parity/failure test is exact; low bits are discarded only when no longer
// known. The fallback reconstructs the full endpoint and applies recorded blocks.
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
struct Level{U nodes=0,unresolved=0,choices=0;unsigned maxL=0,maxH=0;};
struct Stats{std::vector<Level> v;U lowfail=0,fullfallback=0;explicit Stats(unsigned d):v(d+1){}};
struct Task{mpz_class x;unsigned o,L;};
std::vector<mpz_class> pow3;std::vector<U> low3;
std::vector<unsigned> th,classes;
std::vector<std::array<std::array<unsigned char,M>,B>> patterns;
unsigned cap,depth,split;
std::vector<Task> tasks;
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
 auto&v=st.v[depth];++v.nodes; unsigned L=j+1;v.maxL=std::max(v.maxL,L);
 U xl=U(mpz_get_ui(x.get_mpz_t()))+low3[o];
 xl=(alt?3*xl+1:xl)>>1;
 unsigned k=L,odd=oo;
 std::array<unsigned,63/B> hist;unsigned used=0;
 for(;used<63/B&&k+B<=cap;++used){
  unsigned r=xl&(M-1),f=hit(k,odd,r);
  if(f){v.maxH=std::max(v.maxH,k+f);++st.lowfail;return;}
  hist[used]=r;auto&b=blocks[r];xl=(xl*b.a+b.c)>>B;odd+=b.o;k+=B;
 }
 // Full reconstruction is needed only when the 63 known bits are exhausted.
 ++st.fullfallback;
 mpz_class y=x+pow3[o];step(y,alt);
 for(unsigned i=0;i<used;++i)blockstep(y,blocks[hist[i]]);
 while(k+B<=cap){
  unsigned r=mpz_get_ui(y.get_mpz_t())&(M-1),f=hit(k,odd,r);
  if(f){v.maxH=std::max(v.maxH,k+f);return;}
  auto&b=blocks[r];blockstep(y,b);odd+=b.o;k+=B;
 }
 while(k<cap){unsigned w=mpz_odd_p(y.get_mpz_t())!=0;++k;odd+=w;if(odd<th[k]){v.maxH=std::max(v.maxH,k);return;}step(y,w);}
 ++v.unresolved;
}
void visit(mpz_class x,unsigned o,unsigned L,unsigned d,Stats&st,bool partition){
 if(partition&&d==split){tasks.push_back({std::move(x),o,L});return;}
 auto&v=st.v[d];++v.nodes;v.maxL=std::max(v.maxL,L);
 for(unsigned j=L;j<cap;++j){unsigned w=mpz_odd_p(x.get_mpz_t())!=0;
  if(d<depth){++v.choices;unsigned alt=1-w,oo=o+alt;if(oo>=th[j+1]){
   if(d+1==depth)leaf(x,o,j,alt,oo,st);
   else{mpz_class y=x+pow3[o];step(y,alt);visit(std::move(y),oo,j+1,d+1,st,partition);}
  }}
  o+=w;if(o<th[j+1]){v.maxH=std::max(v.maxH,j+1);return;}step(x,w);
 }
 ++v.unresolved;
}
int main(int argc,char**argv){
 depth=argc>1?std::stoul(argv[1]):10;cap=argc>2?std::stoul(argv[2]):4096;unsigned workers=argc>3?std::stoul(argv[3]):8;
 if(depth<1||depth>11||cap<2||cap>32768||workers<1||workers>32)return 3;
 split=std::min(4u,depth-1);th.resize(cap+1);pow3.push_back(1);mpz_class p2=1;unsigned o=0;
 for(unsigned j=1;j<=cap;++j){p2*=2;while(pow3.back()<=p2){pow3.push_back(pow3.back()*3);++o;}th[j]=o;}
 while(pow3.size()<=cap)pow3.push_back(pow3.back()*3);
 for(auto&p:pow3)low3.push_back(U(mpz_get_ui(p.get_mpz_t())));
 static_assert(sizeof(unsigned long)==8,"64-bit GMP unsigned long required");
 prepare();Stats total(depth);visit(1,0,0,0,total,true);
 std::atomic<size_t> next{0};std::vector<Stats> part;for(unsigned i=0;i<workers;++i)part.emplace_back(depth);
 std::vector<std::thread> pool;for(unsigned k=0;k<workers;++k)pool.emplace_back([&,k]{for(;;){size_t i=next.fetch_add(1);if(i>=tasks.size())break;auto&t=tasks[i];visit(t.x,t.o,t.L,split,part[k],false);}});
 for(auto&t:pool)t.join();for(auto&st:part){for(unsigned d=0;d<=depth;++d){auto&v=total.v[d];auto&w=st.v[d];v.nodes+=w.nodes;v.unresolved+=w.unresolved;v.choices+=w.choices;v.maxL=std::max(v.maxL,w.maxL);v.maxH=std::max(v.maxH,w.maxH);}total.lowfail+=st.lowfail;total.fullfallback+=st.fullfallback;}
 int verified=-1;std::cout<<"{\"horizon_cap\":"<<cap<<",\"requested_depth\":"<<depth<<",\"levels\":[";
 for(unsigned d=0;d<=depth;++d){if(d)std::cout<<",";auto v=total.v[d];std::cout<<"{\"lift_count\":"<<d<<",\"admissible_nodes\":"<<v.nodes<<",\"unresolved\":"<<v.unresolved<<",\"max_last_lift_horizon\":"<<v.maxL<<",\"max_first_failure\":"<<v.maxH<<",\"tested_next_lifts\":"<<v.choices<<"}";if(!v.unresolved&&verified==int(d)-1)verified=d;}
 std::cout<<"],\"all_lift_budgets_through\":"<<verified<<",\"minimum_lifts_on_infinite_ray\":"<<verified+1<<",\"low_word_leaf_failures\":"<<total.lowfail<<",\"full_gmp_leaf_fallbacks\":"<<total.fullfallback<<"}\n";
}
