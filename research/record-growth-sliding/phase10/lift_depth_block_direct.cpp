// Independent direct-seed verifier with 12-step residue block jumps.
// Every candidate is tested from its actual integer representative, not from
// the parent's lifted endpoint. Interior failure is checked before each jump.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <iostream>
#include <thread>
#include <vector>
using N=uint64_t;
constexpr unsigned K=12,M=1<<K;
struct Block{unsigned long A=1,C=0;std::array<unsigned,K+1> odd{};};
struct Level{N nodes=0,unresolved=0,choices=0;unsigned maxL=0,maxH=0;};
struct Task{mpz_class r;unsigned L;};
std::vector<unsigned> th,required;
std::vector<Block> blocks(M);
std::vector<Task> tasks;
unsigned depth,cap,split;
inline void step(mpz_class &x,unsigned w){
 if(w){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);}
 mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);
}
unsigned failure(mpz_class x){
 unsigned j=0,o=0;
 while(j+K<=cap){
  unsigned r=mpz_fdiv_ui(x.get_mpz_t(),M);auto &b=blocks[r];
  if(o<required[(j/K)*M+r]){
   for(unsigned k=1;k<=K;++k)if(o+b.odd[k]<th[j+k])return j+k;
   std::abort();
  }
  o+=b.odd[K];j+=K;
  mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),b.A);
  mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),b.C);
  mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),K);
 }
 for(;j<cap;){unsigned w=mpz_odd_p(x.get_mpz_t())!=0;o+=w;++j;if(o<th[j])return j;step(x,w);}
 return cap+1;
}
void visit(const mpz_class&r,unsigned L,unsigned d,std::vector<Level>&levels,bool partition){
 if(partition&&d==split){tasks.push_back({r,L});return;}
 unsigned h=failure(r);if(h<=L)return;
 auto &v=levels[d];++v.nodes;v.maxL=std::max(v.maxL,L);
 if(h==cap+1){++v.unresolved;return;}
 v.maxH=std::max(v.maxH,h);if(d==depth)return;
 mpz_class pow=1;mpz_mul_2exp(pow.get_mpz_t(),pow.get_mpz_t(),L);
 for(unsigned j=L;j<h;++j){++v.choices;mpz_class next=r+pow;visit(next,j+1,d+1,levels,partition);pow*=2;}
}
int main(int argc,char**argv){
 depth=argc>1?std::stoul(argv[1]):9;cap=argc>2?std::stoul(argv[2]):4096;
 unsigned workers=argc>3?std::stoul(argv[3]):8;
 if(depth>11||cap>32768||cap<2||workers<1||workers>32)return 3;
 split=std::min(4u,depth);th.resize(cap+1);
 mpz_class two=1,three=1;unsigned o=0;
 for(unsigned j=1;j<=cap;++j){two*=2;while(three<=two){three*=3;++o;}th[j]=o;}
 for(unsigned r=0;r<M;++r){
  auto &b=blocks[r];unsigned long x=r;
  for(unsigned k=0;k<K;++k){
   unsigned w=x%2;b.odd[k+1]=b.odd[k]+w;
   if(w){b.A*=3;b.C=3*b.C+(1ul<<k);x=(3*x+1)/2;}else x/=2;
  }
  if((b.A*r+b.C)>>K != x)std::abort();
 }
 required.resize((cap/K)*M);
 for(unsigned j=0;j+K<=cap;j+=K)for(unsigned r=0;r<M;++r){
  unsigned m=0;for(unsigned k=1;k<=K;++k)if(th[j+k]>blocks[r].odd[k])m=std::max(m,th[j+k]-blocks[r].odd[k]);
  required[(j/K)*M+r]=m;
 }
 std::vector<Level> total(depth+1);visit(1,0,0,total,true);
 std::atomic<size_t> next{0};std::vector<std::vector<Level>> partial(workers,std::vector<Level>(depth+1));std::vector<std::thread> pool;
 for(unsigned k=0;k<workers;++k)pool.emplace_back([&,k]{for(;;){auto p=next.fetch_add(1);if(p>=tasks.size())break;auto &t=tasks[p];visit(t.r,t.L,split,partial[k],false);}});
 for(auto&t:pool)t.join();
 for(auto&v:partial)for(unsigned d=0;d<=depth;++d){total[d].nodes+=v[d].nodes;total[d].unresolved+=v[d].unresolved;total[d].choices+=v[d].choices;total[d].maxL=std::max(total[d].maxL,v[d].maxL);total[d].maxH=std::max(total[d].maxH,v[d].maxH);}
 int verified=-1;std::cout<<"{\"horizon_cap\":"<<cap<<",\"requested_depth\":"<<depth<<",\"levels\":[";
 for(unsigned d=0;d<=depth;++d){if(d)std::cout<<",";auto v=total[d];std::cout<<"{\"lift_count\":"<<d<<",\"admissible_nodes\":"<<v.nodes<<",\"unresolved\":"<<v.unresolved<<",\"max_last_lift_horizon\":"<<v.maxL<<",\"max_first_failure\":"<<v.maxH<<",\"tested_next_lifts\":"<<v.choices<<"}";if(!v.unresolved&&verified==int(d)-1)verified=d;}
 std::cout<<"],\"all_lift_budgets_through\":"<<verified<<",\"minimum_lifts_on_infinite_ray\":"<<verified+1<<"}\n";
}
