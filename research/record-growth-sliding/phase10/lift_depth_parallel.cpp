// Exact arbitrary-precision parallel lift-depth enumeration.
// Partition at depth 4; disjoint prefixes, per-worker counts, deterministic merge.
#include <gmpxx.h>
#include <algorithm>
#include <atomic>
#include <cstdint>
#include <iostream>
#include <thread>
#include <vector>
using N=uint64_t;
struct Level{N nodes=0,unresolved=0,choices=0;unsigned maxL=0,maxH=0;};
struct Task{mpz_class x;unsigned o,L;};
std::vector<mpz_class> pow3;
std::vector<unsigned> th;
unsigned cap,depth,split;
std::vector<Task> tasks;
inline void step(mpz_class &x,unsigned w){
 if(w){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);}
 mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);
}
void visit(mpz_class x,unsigned o,unsigned L,unsigned d,std::vector<Level>&levels,bool partition){
 if(partition && d==split){tasks.push_back({std::move(x),o,L});return;}
 auto &v=levels[d];++v.nodes;v.maxL=std::max(v.maxL,L);
 for(unsigned j=L;j<cap;++j){
  unsigned w=mpz_odd_p(x.get_mpz_t())!=0;
  if(d<depth){
   ++v.choices; unsigned alt=1-w,oo=o+alt;
   if(oo>=th[j+1]){
    mpz_class y=x+pow3[o];step(y,alt);
    visit(std::move(y),oo,j+1,d+1,levels,partition);
   }
  }
  o+=w;
  if(o<th[j+1]){v.maxH=std::max(v.maxH,j+1);return;}
  step(x,w);
 }
 ++v.unresolved;
}
int main(int argc,char**argv){
 depth=argc>1?std::stoul(argv[1]):9;
 cap=argc>2?std::stoul(argv[2]):4096;
 unsigned workers=argc>3?std::stoul(argv[3]):8;
 if(depth>11||cap>32768||cap<2||workers<1||workers>32)return 3;
 split=std::min(4u,depth);
 th.resize(cap+1);pow3.push_back(1);mpz_class p2=1;unsigned o=0;
 for(unsigned j=1;j<=cap;++j){p2*=2;while(pow3.back()<=p2){pow3.push_back(pow3.back()*3);++o;}th[j]=o;}
 while(pow3.size()<=cap)pow3.push_back(pow3.back()*3);
 std::vector<Level> total(depth+1);
 visit(1,0,0,0,total,true);
 std::atomic<size_t> next{0};
 std::vector<std::vector<Level>> partial(workers,std::vector<Level>(depth+1));
 std::vector<std::thread> threads;
 for(unsigned k=0;k<workers;++k)threads.emplace_back([&,k]{
  for(;;){size_t p=next.fetch_add(1);if(p>=tasks.size())break;
   auto &t=tasks[p];visit(t.x,t.o,t.L,split,partial[k],false);
  }
 });
 for(auto &t:threads)t.join();
 for(auto &v:partial)for(unsigned d=0;d<=depth;++d){
  total[d].nodes+=v[d].nodes;total[d].unresolved+=v[d].unresolved;total[d].choices+=v[d].choices;
  total[d].maxL=std::max(total[d].maxL,v[d].maxL);total[d].maxH=std::max(total[d].maxH,v[d].maxH);
 }
 int verified=-1;std::cout<<"{\"horizon_cap\":"<<cap<<",\"requested_depth\":"<<depth<<",\"levels\":[";
 for(unsigned d=0;d<=depth;++d){if(d)std::cout<<",";auto v=total[d];
  std::cout<<"{\"lift_count\":"<<d<<",\"admissible_nodes\":"<<v.nodes<<",\"unresolved\":"<<v.unresolved<<",\"max_last_lift_horizon\":"<<v.maxL<<",\"max_first_failure\":"<<v.maxH<<",\"tested_next_lifts\":"<<v.choices<<"}";
  if(!v.unresolved&&verified==int(d)-1)verified=d;
 }
 std::cout<<"],\"all_lift_budgets_through\":"<<verified<<",\"minimum_lifts_on_infinite_ray\":"<<verified+1<<"}\n";
}
