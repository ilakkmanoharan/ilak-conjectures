// Independent endpoint-based DFS for finite lift budgets.
// No seed-size bound; all arithmetic is exact arbitrary precision.
#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using cpp_int=mpz_class;
using N=uint64_t;
struct Level{N nodes=0,unresolved=0,choices=0;unsigned maxL=0,maxH=0;};
std::vector<Level> levels;
std::vector<cpp_int> pow3;
std::vector<unsigned> th;
unsigned cap,depth;
void visit(cpp_int x,unsigned o,unsigned L,unsigned d){
  auto &v=levels[d];++v.nodes;v.maxL=std::max(v.maxL,L);
  for(unsigned j=L;j<cap;++j){
    const unsigned w=static_cast<unsigned>(mpz_odd_p(x.get_mpz_t()) != 0);
    if(d<depth){
      ++v.choices;
      // r -> r+2^j changes the endpoint by 3^o and flips the parity.
      const unsigned alt=1-w, oo=o+alt;
      if(oo>=th[j+1]){
        cpp_int y=x+pow3[o];
        if(alt)y=(3*y+1)/2;else y/=2;
        visit(std::move(y),oo,j+1,d+1);
      }
    }
    o+=w;
    if(o<th[j+1]){
      v.maxH=std::max(v.maxH,j+1);
      return;
    }
    if(w)x=(3*x+1)/2;else x/=2;
  }
  ++v.unresolved;
}
int main(int argc,char**argv){
  depth=argc>1?std::stoul(argv[1]):7;
  cap=argc>2?std::stoul(argv[2]):4096;
  if(depth>12||cap>32768||cap<2)return 3;
  levels.resize(depth+1);th.resize(cap+1);pow3.push_back(1);
  cpp_int p2=1;unsigned o=0;
  for(unsigned j=1;j<=cap;++j){
    p2*=2;while(pow3.back()<=p2){pow3.push_back(pow3.back()*3);++o;}
    th[j]=o;
  }
  // Odd count may exceed the threshold; cache every power up to cap.
  while(pow3.size()<=cap)pow3.push_back(pow3.back()*3);
  visit(1,0,0,0);
  int verified=-1;
  std::cout<<"{\"horizon_cap\":"<<cap<<",\"requested_depth\":"<<depth<<",\"levels\":[";
  for(unsigned d=0;d<=depth;++d){
    if(d)std::cout<<",";
    auto v=levels[d];
    std::cout<<"{\"lift_count\":"<<d<<",\"admissible_nodes\":"<<v.nodes
      <<",\"unresolved\":"<<v.unresolved<<",\"max_last_lift_horizon\":"<<v.maxL
      <<",\"max_first_failure\":"<<v.maxH<<",\"tested_next_lifts\":"<<v.choices<<"}";
    if(!v.unresolved && verified==int(d)-1)verified=d;
  }
  std::cout<<"],\"all_lift_budgets_through\":"<<verified
    <<",\"minimum_lifts_on_infinite_ray\":"<<verified+1<<"}\n";
}
