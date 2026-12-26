// Exact coefficient-survival frontier, not a proof of Collatz.
// Build: c++ -O3 -std=c++17 coefficient_scan.cpp -o /tmp/fda-coeff
#include "thresholds.hpp"
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <stdexcept>
#include <limits>
int main(int argc, char**argv) {
  const uint64_t B=argc>1?std::stoull(argv[1]):20000000;
  const unsigned H=512;
  uint64_t tests=0, steps=0, unresolved=0, maxstate=0;
  unsigned longest=0;
  struct Record{uint64_t seed;unsigned survives,first_new;};
  std::vector<Record> records;
  for(uint64_t n=1;n<=B;n++){
    uint64_t x=n; unsigned o=0, j=0;
    maxstate=std::max(maxstate,x);
    for(j=1;j<=H;j++){
      const bool w=x%2; o+=w;
      if(w){__uint128_t y=(__uint128_t(3)*x+1)/2;
        if(y>std::numeric_limits<uint64_t>::max()) {std::cerr<<"overflow "<<n<<" "<<j<<"\n";return 2;}
        x=uint64_t(y);
      }else x/=2;
      maxstate=std::max(maxstate,x);
      ++steps;
      if(o<minodd[j])break;
    }
    ++tests;
    const unsigned h=std::min(j-1,H);
    if(j==H+1) ++unresolved;
    if(h>longest){records.push_back({n,h,longest+1});longest=h;}
  }
  std::cout<<"{\"seed_bound\":"<<B<<",\"horizon_cap\":"<<H
    <<",\"seeds_checked\":"<<tests<<",\"shortcut_steps\":"<<steps
    <<",\"max_state\":"<<maxstate<<",\"survival_records\":[";
  bool first=true;
  for(auto r:records){if(!first)std::cout<<",";first=false;
      std::cout<<"{\"first_horizon\":"<<r.first_new<<",\"last_horizon\":"<<r.survives
      <<",\"least_seed\":"<<r.seed<<"}";}
  std::cout<<"],\"maximum_survival_horizon\":"<<longest
    <<",\"unresolved_at_cap\":"<<unresolved<<",\"overflow\":false}\n";
}
