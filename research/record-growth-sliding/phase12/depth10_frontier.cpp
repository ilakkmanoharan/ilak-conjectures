// Exact depth-10 frontier count, without simulating uncovered children.
// Replay the depth-9 endpoint DFS and classify each admissible tenth lift by
// its low H binary digits using the independently generated weight table.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <thread>
#include <vector>
using U=uint64_t;
struct Level{U nodes=0,unresolved=0,choices=0;unsigned maxL=0,maxH=0;};
struct Stats{std::vector<Level> levels=std::vector<Level>(10);std::array<U,5> tenth{};unsigned maxJ=0;};
struct Task{mpz_class x;unsigned o,L;uint32_t r;};
std::vector<mpz_class> pow3;std::vector<unsigned> th;
unsigned H,cap,split=4;uint32_t mask;
std::vector<unsigned char> rules;
std::vector<Task> tasks;
inline void step(mpz_class&x,unsigned w){if(w){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);}mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);}
void visit(mpz_class x,unsigned o,unsigned L,unsigned d,uint32_t r,Stats&st,bool partition){
 if(partition&&d==split){tasks.push_back({std::move(x),o,L,r});return;}
 auto&v=st.levels[d];++v.nodes;v.maxL=std::max(v.maxL,L);
 for(unsigned j=L;j<cap;++j){
  unsigned w=mpz_odd_p(x.get_mpz_t())!=0,alt=1-w,oo=o+alt;
  ++v.choices;
  if(oo>=th[j+1]){
   uint32_t child=r+(j<H?(uint32_t(1)<<j):0);
   if(child>mask)std::abort(); // distinct increasing lift indices, so no carry.
   if(d<9){
    mpz_class y=x+pow3[o];step(y,alt);
    visit(std::move(y),oo,j+1,d+1,child,st,partition);
   }else{
    unsigned code=rules[child]; if(code>3)std::abort();
    if(code==1&&j+1>=H)std::abort(); // early failure cannot be admissible beyond H
    ++st.tenth[code];st.maxJ=std::max(st.maxJ,j);
   }
  }
  o+=w;
  if(o<th[j+1]){v.maxH=std::max(v.maxH,j+1);return;}
  step(x,w);
 }
 ++v.unresolved;
}
int main(int argc,char**argv){
 H=argc>1?std::stoul(argv[1]):22; cap=argc>2?std::stoul(argv[2]):4096; unsigned workers=argc>3?std::stoul(argv[3]):8;
 if(H<1||H>24||cap<2||cap>32768||workers<1||workers>32)return 3;
 mask=(uint32_t(1)<<H)-1;rules.resize(uint32_t(1)<<H);
 std::ifstream in(argc>4?argv[4]:"h22/weight-table.bin",std::ios::binary);
 if(!in.read(reinterpret_cast<char*>(rules.data()),rules.size())||in.peek()!=EOF)return 3;
 th.resize(cap+1); pow3.push_back(1);mpz_class p2=1;unsigned o=0;
 for(unsigned j=1;j<=cap;++j){p2*=2;while(pow3.back()<=p2){pow3.push_back(pow3.back()*3);++o;}th[j]=o;}
 while(pow3.size()<=cap)pow3.push_back(pow3.back()*3);
 Stats total;visit(1,0,0,0,0,total,true);
 std::atomic<size_t> next{0};std::vector<Stats> part(workers);std::vector<std::thread> threads;
 for(unsigned k=0;k<workers;++k)threads.emplace_back([&,k]{for(;;){size_t p=next.fetch_add(1);if(p>=tasks.size())break;auto&t=tasks[p];visit(t.x,t.o,t.L,split,t.r,part[k],false);}});
 for(auto&t:threads)t.join();
 for(auto&st:part){for(unsigned d=0;d<=9;++d){auto&v=total.levels[d];auto&w=st.levels[d];v.nodes+=w.nodes;v.unresolved+=w.unresolved;v.choices+=w.choices;v.maxH=std::max(v.maxH,w.maxH);v.maxL=std::max(v.maxL,w.maxL);}for(unsigned i=0;i<5;++i)total.tenth[i]+=st.tenth[i];total.maxJ=std::max(total.maxJ,st.maxJ);}
 U cnt=0;for(auto n:total.tenth)cnt+=n;
 std::cout<<"{\"H\":"<<H<<",\"cap\":"<<cap<<",\"levels\":[";
 for(unsigned d=0;d<=9;++d){auto&v=total.levels[d];if(d)std::cout<<",";std::cout<<"{\"lift_count\":"<<d<<",\"admissible_nodes\":"<<v.nodes<<",\"unresolved\":"<<v.unresolved<<",\"max_first_failure\":"<<v.maxH<<",\"max_last_lift_horizon\":"<<v.maxL<<",\"tested_next_lifts\":"<<v.choices<<"}";}
 std::cout<<"],\"depth10_total\":"<<cnt<<",\"uncovered\":"<<total.tenth[0]<<",\"early_failure\":"<<total.tenth[1]<<",\"same_odd_weight_drop\":"<<total.tenth[2]<<",\"different_odd_weight_drop\":"<<total.tenth[3]<<",\"impossible\":"<<total.tenth[4]<<",\"max_split_j\":"<<total.maxJ<<"}\n";
}
