// Independent exact rank-descent replay for the cycle-screen premise.
// Compile: c++ -std=c++17 -O2 rank_prefix.cpp -o /tmp/fda-rank
#include <cstdint>
#include <iostream>
#include <limits>
int main() {
  const uint64_t bound=4000000, cap=10000;
  uint64_t maximum=0, witness=0, checks=0;
  for (uint64_t n=2;n<=bound;++n) {
    uint64_t x=n,k=0;
    while (x>=n && k<cap) {
      if (x&1) {
        __uint128_t y=(3*(__uint128_t)x+1)/2;
        if (y>std::numeric_limits<uint64_t>::max()) { std::cerr<<"overflow\n"; return 2; }
        x=(uint64_t)y;
      } else x/=2;
      ++k;++checks;
    }
    if(x>=n || x==0) {std::cerr<<"failed "<<n<<"\n";return 1;}
    if(k>maximum){maximum=k;witness=n;}
  }
  std::cout<<"{\"verified_prefix\":"<<bound<<",\"cap\":"<<cap<<",\"checked_seeds\":"<<bound-1<<",\"shortcut_steps\":"<<checks<<",\"maximum_rank_exit\":"<<maximum<<",\"first_maximum_witness\":"<<witness<<",\"overflow\":false}\n";
}
