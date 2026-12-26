// Exhaust all 11-lift seeds with >= 7 or 8 low lift bits in the first 22 positions,
// by disjoint exact surviving dyadic cylinders. Independent direct prefix generation.
// No claim about other cylinders.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <iostream>
#include <thread>
#include <vector>
using U=uint64_t;
struct Stats{U roots=0,leaves=0,unresolved=0,visited=0;unsigned maxh=0,maxL=0;};
struct Task{U x;unsigned o,remain;};
std::vector<Task> tasks;
std::vector<mpz_class> p3;
std::vector<unsigned> th;
unsigned H=22,K=11,cap=4096,maxTail=3;
inline void step(mpz_class&x,unsigned w){if(w){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);}mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);}
void visit(mpz_class x,unsigned o,unsigned L,unsigned rem,Stats&st){
 ++st.visited;if(!rem){++st.leaves;st.maxL=std::max(st.maxL,L);}
 for(unsigned j=L;j<cap;++j){unsigned w=mpz_odd_p(x.get_mpz_t())!=0;
  if(rem){unsigned alt=1-w,oo=o+alt;if(oo>=th[j+1]){mpz_class y=x+p3[o];step(y,alt);visit(std::move(y),oo,j+1,rem-1,st);}}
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
