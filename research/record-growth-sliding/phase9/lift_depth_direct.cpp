// Independent audit of the endpoint DFS: recompute parity from each actual seed.
// GMP supplies exact arbitrary-size integers. No affine shortcut for candidates.
#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using N=uint64_t;
struct Level{N nodes=0,unresolved=0,choices=0;unsigned maxL=0,maxH=0;};
std::vector<Level> levels;
std::vector<unsigned> thresholds;
unsigned cap,depth;
unsigned first_failure(mpz_class x){
  unsigned o=0;
  for(unsigned h=1;h<=cap;++h){
    if(mpz_odd_p(x.get_mpz_t())){
      ++o;
      if(o<thresholds[h])return h;
      mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);
      mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);
    }else if(o<thresholds[h])return h;
    mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);
  }
  return cap+1;
}
void visit(const mpz_class &r,unsigned L,unsigned d){
  unsigned h=first_failure(r);
  if(h<=L)return; // the lifted representative did not survive its prefix
  auto &v=levels[d];++v.nodes;v.maxL=std::max(v.maxL,L);
  if(h==cap+1){++v.unresolved;return;}
  v.maxH=std::max(v.maxH,h);
  if(d==depth)return;
  mpz_class step=1;mpz_mul_2exp(step.get_mpz_t(),step.get_mpz_t(),L);
  for(unsigned j=L;j<h;++j){
    ++v.choices;
    mpz_class next=r+step;
    visit(next,j+1,d+1);
    step*=2;
  }
}
int main(int argc,char**argv){
  depth=argc>1?std::stoul(argv[1]):7;
  cap=argc>2?std::stoul(argv[2]):4096;
  if(depth>12||cap>32768||cap<2)return 3;
  levels.resize(depth+1);thresholds.resize(cap+1);
  mpz_class two=1,three=1;unsigned o=0;
  for(unsigned j=1;j<=cap;++j){
    two*=2;while(three<=two){three*=3;++o;}
    thresholds[j]=o;
  }
  visit(mpz_class(1),0,0);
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
