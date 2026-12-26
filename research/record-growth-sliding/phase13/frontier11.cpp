// Count every admissible child of the exhausted depth-10 lift tree.
// Uses a block lookup to count alternate survival masks at all tested splits.
// It does NOT compute the failures of the depth-11 children.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <fstream>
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
struct Entry{uint16_t mask;unsigned char fail,count;};
struct Level{U nodes=0,unresolved=0,choices=0;unsigned maxL=0,maxH=0;};
struct Stats{std::vector<Level> v;std::array<U,7> next{};U lowfail=0,fullfallback=0;explicit Stats(unsigned d):v(d+1){}};
struct Task{mpz_class x;unsigned o,L,r;};
std::vector<mpz_class> pow3;std::vector<U> low3;
std::vector<unsigned> th,classes;
std::vector<std::array<std::array<Entry,M>,B>> patterns;
unsigned cap,depth,split,H;
std::vector<unsigned char> rules;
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
   for(unsigned s=0;s<B;++s)for(unsigned r=0;r<M;++r){
    int slack=s;unsigned f=0,mask=0;
    for(unsigned i=0;i<B;++i){
      int w=(blocks[r].bits>>i)&1,delta=(bits>>i)&1;
      if(slack+1-w-delta>=0)mask|=1u<<i;
      slack+=w-delta;
      if(slack<0){f=i+1;break;}
    }
    p[s][r]=Entry{uint16_t(mask),static_cast<unsigned char>(f),static_cast<unsigned char>(__builtin_popcount(mask))};
   }
   classes[j]=id;
  }else classes[j]=it->second;
 }
}
inline Entry hit(unsigned j,unsigned o,unsigned r){unsigned s=o-th[j];return s<B?patterns[classes[j]][s][r]:Entry{uint16_t(M-1),0,static_cast<unsigned char>(B)};}
inline void tally(Entry e,unsigned k,unsigned r,unsigned& bulk,Stats&st){
 if(k>=H){bulk+=e.count;return;}
 unsigned mask=e.mask;
 while(mask){unsigned i=__builtin_ctz(mask);mask&=mask-1;unsigned j=k+i;if(j>=H){++bulk;continue;}
  unsigned code=rules[r|(1u<<j)];
  if(code==1||code>6)std::abort();
  ++st.next[code];
 }
}
inline void leaf(const mpz_class&x,unsigned o,unsigned j,unsigned alt,unsigned oo,unsigned r,Stats&st){
 auto&v=st.v[depth];++v.nodes; unsigned L=j+1;v.maxL=std::max(v.maxL,L);
 U xl=U(mpz_get_ui(x.get_mpz_t()))+low3[o];xl=(alt?3*xl+1:xl)>>1;
 unsigned k=L,odd=oo,bulk=0;const unsigned code=rules[r];
 std::array<unsigned,63/B> hist;unsigned used=0;
 auto finish=[&](unsigned h,bool low){v.maxH=std::max(v.maxH,h);v.choices+=h-L;if(low)++st.lowfail;if(bulk){if(code==0||code==1||code>6)std::abort();st.next[code]+=bulk;}};
 for(;used<63/B&&k+B<=cap;++used){
  unsigned res=xl&(M-1);Entry e=hit(k,odd,res);tally(e,k,r,bulk,st);
  if(e.fail){finish(k+e.fail,true);return;}
  hist[used]=res;auto&b=blocks[res];xl=(xl*b.a+b.c)>>B;odd+=b.o;k+=B;
 }
 ++st.fullfallback;
 mpz_class y=x+pow3[o];step(y,alt);
 for(unsigned i=0;i<used;++i)blockstep(y,blocks[hist[i]]);
 while(k+B<=cap){
  unsigned res=mpz_get_ui(y.get_mpz_t())&(M-1);Entry e=hit(k,odd,res);tally(e,k,r,bulk,st);
  if(e.fail){finish(k+e.fail,false);return;}
  auto&b=blocks[res];blockstep(y,b);odd+=b.o;k+=B;
 }
 while(k<cap){unsigned w=mpz_odd_p(y.get_mpz_t())!=0;
  if(odd+1-w>=th[k+1]){if(k>=H)++bulk;else{unsigned z=rules[r|(1u<<k)];if(z==1||z>6)std::abort();++st.next[z];}}
  ++k;odd+=w;if(odd<th[k]){finish(k,false);return;}step(y,w);
 }
 ++v.unresolved;v.choices+=cap-L;if(bulk){if(code==0||code==1||code>6)std::abort();st.next[code]+=bulk;}
}
void visit(mpz_class x,unsigned o,unsigned L,unsigned d,unsigned r,Stats&st,bool partition){
 if(partition&&d==split){tasks.push_back({std::move(x),o,L,r});return;}
 auto&v=st.v[d];++v.nodes;v.maxL=std::max(v.maxL,L);
 for(unsigned j=L;j<cap;++j){unsigned w=mpz_odd_p(x.get_mpz_t())!=0;
  if(d<depth){++v.choices;unsigned alt=1-w,oo=o+alt;if(oo>=th[j+1]){
   unsigned r2=r|(j<H?1u<<j:0u);
   if(d+1==depth)leaf(x,o,j,alt,oo,r2,st);
   else{mpz_class y=x+pow3[o];step(y,alt);visit(std::move(y),oo,j+1,d+1,r2,st,partition);}
  }}
  o+=w;if(o<th[j+1]){v.maxH=std::max(v.maxH,j+1);return;}step(x,w);
 }
 ++v.unresolved;
}
int main(int argc,char**argv){
 depth=argc>1?std::stoul(argv[1]):10;cap=argc>2?std::stoul(argv[2]):4096;unsigned workers=argc>3?std::stoul(argv[3]):8;
 H=argc>4?std::stoul(argv[4]):22;
 if(depth<1||depth>10||cap<2||cap>32768||workers<1||workers>32||H>26)return 3;
 rules.resize(1u<<H);
 std::ifstream in(argc>5?argv[5]:"h22/rank-table-K11.bin",std::ios::binary);
 if(!in.read(reinterpret_cast<char*>(rules.data()),rules.size())||in.peek()!=EOF)return 3;
 split=std::min(4u,depth-1);th.resize(cap+1);pow3.push_back(1);mpz_class p2=1;unsigned o=0;
 for(unsigned j=1;j<=cap;++j){p2*=2;while(pow3.back()<=p2){pow3.push_back(pow3.back()*3);++o;}th[j]=o;}
 while(pow3.size()<=cap)pow3.push_back(pow3.back()*3);
 for(auto&p:pow3)low3.push_back(U(mpz_get_ui(p.get_mpz_t())));
 static_assert(sizeof(unsigned long)==8);
 prepare();Stats total(depth);visit(1,0,0,0,0,total,true);
 std::atomic<size_t> next{0};std::vector<Stats> part;for(unsigned i=0;i<workers;++i)part.emplace_back(depth);
 std::vector<std::thread> pool;for(unsigned k=0;k<workers;++k)pool.emplace_back([&,k]{for(;;){size_t i=next.fetch_add(1);if(i>=tasks.size())break;auto&t=tasks[i];visit(t.x,t.o,t.L,split,t.r,part[k],false);}});
 for(auto&t:pool)t.join();for(auto&st:part){for(unsigned d=0;d<=depth;++d){auto&v=total.v[d];auto&w=st.v[d];v.nodes+=w.nodes;v.unresolved+=w.unresolved;v.choices+=w.choices;v.maxL=std::max(v.maxL,w.maxL);v.maxH=std::max(v.maxH,w.maxH);}total.lowfail+=st.lowfail;total.fullfallback+=st.fullfallback;for(unsigned k=0;k<7;++k)total.next[k]+=st.next[k];}
 U children=0;for(U n:total.next)children+=n;
 std::cout<<"{\"horizon_cap\":"<<cap<<",\"parent_depth\":"<<depth<<",\"rank_table_horizon\":"<<H<<",\"levels\":[";
 for(unsigned d=0;d<=depth;++d){if(d)std::cout<<",";auto v=total.v[d];std::cout<<"{\"lift_count\":"<<d<<",\"admissible_nodes\":"<<v.nodes<<",\"unresolved\":"<<v.unresolved<<",\"max_last_lift_horizon\":"<<v.maxL<<",\"max_first_failure\":"<<v.maxH<<",\"tested_next_lifts\":"<<v.choices<<"}";}
 std::cout<<"],\"next_children\":"<<children<<",\"next_by_rule_code\":[";
 for(unsigned k=0;k<7;++k){if(k)std::cout<<",";std::cout<<total.next[k];}
 std::cout<<"],\"low_word_parent_failures\":"<<total.lowfail<<",\"full_gmp_parent_fallbacks\":"<<total.fullfallback<<"}\n";
}
