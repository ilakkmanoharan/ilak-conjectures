// Actual canonical child audit. The certificate table was produced by a
// separate exact word/CRT enumeration; this code directly checks each hit.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <vector>
using N=uint64_t;
constexpr unsigned cap=4096,T=8;
std::vector<mpz_class> p3; std::vector<unsigned> th;
struct Cert{unsigned t,s;unsigned long a,b,e,A,C,D;};
std::array<std::unordered_map<unsigned long,Cert>,1<<T> rules;
std::vector<unsigned long> mods;
struct Stats{N edges=0,early=0,eligible=0,covered=0,lower_budget=0,same_budget=0,within9=0,div3=0,div3covered=0,transfer_unresolved=0;unsigned maxh=0,maxbound=0;};
std::vector<Stats> S;
unsigned depth;
inline unsigned parity(const mpz_class&x){return mpz_odd_p(x.get_mpz_t())!=0;}
inline void step(mpz_class &x,unsigned w){
 if(w){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);}
 mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);
}
unsigned failure(mpz_class x){
 unsigned o=0;
 for(unsigned j=1;j<=cap;++j){unsigned w=parity(x);o+=w;if(o<th[j])return j;step(x,w);}
 return cap+1;
}
void audit(const mpz_class& n,unsigned h,unsigned d){
 auto& s=S[d];++s.edges;s.maxh=std::max(s.maxh,h);
 if(h<=T){++s.early;return;}
 ++s.eligible; bool div3=mpz_divisible_ui_p(n.get_mpz_t(),3); if(div3)++s.div3;
 unsigned r=mpz_fdiv_ui(n.get_mpz_t(),1<<T);if(!r)std::abort();
 mpz_class q=n>>T;const Cert* c=nullptr;
 for(auto mod:mods){
  unsigned long res=mpz_fdiv_ui(q.get_mpz_t(),mod);
  auto it=rules[r].find(mod+res);if(it!=rules[r].end()){c=&it->second;break;}
 }
 if(!c)return;
 ++s.covered;if(div3)++s.div3covered;
 mpz_class x=(c->a*n+c->b)/c->e, numerator=c->D*x-c->C;
 if(numerator%c->A!=0)std::abort();
 mpz_class m=numerator/c->A;
 if(m<=0||m>=n||mpz_class(c->A)*c->e<mpz_class(c->a)*c->D)std::abort();
 // Replay both prefix paths, including every strict inequality.
 mpz_class u=n,v=m;unsigned o=0;
 for(unsigned k=1;k<=c->t;++k){unsigned w=parity(u);o+=w;if(o<th[k])std::abort();step(u,w);}
 o=0;for(unsigned k=1;k<=c->s;++k){unsigned w=parity(v);o+=w;if(o<th[k])std::abort();step(v,w);}
 if(u!=x||v!=x)std::abort();
 mpz_class mm=m-1;unsigned b=mpz_popcount(mm.get_mpz_t());
 if(b<d)++s.lower_budget;else if(b==d)++s.same_budget;
 if(b<=9)++s.within9;
 unsigned hm=failure(m);
 if(hm>cap){++s.transfer_unresolved;return;}
 if(hm<=c->s||h>c->t+hm-c->s)std::abort();
 s.maxbound=std::max(s.maxbound,c->t+hm-c->s);
}
struct F{mpz_class x;unsigned o,j;};
unsigned visit(mpz_class x,unsigned o,unsigned L,unsigned d,const mpz_class& r){
 std::vector<F> frames;unsigned h=0;
 for(unsigned j=L;j<cap;++j){
  if(d<depth)frames.push_back({x,o,j});
  unsigned w=parity(x);o+=w;if(o<th[j+1]){h=j+1;break;}step(x,w);
 }
 if(!h){std::cerr<<"unresolved node";std::exit(3);}
 if(d)audit(r,h,d);
 for(auto& f:frames){
  unsigned w=parity(f.x),alt=1-w;if(f.o+alt<th[f.j+1])continue;
  mpz_class y=f.x+p3[f.o];step(y,alt);
  mpz_class b=1;b<<=f.j;visit(y,f.o+alt,f.j+1,d+1,r+b);
 }
 return h;
}
int main(int argc,char**argv){
 depth=argc>1?std::stoul(argv[1]):7;if(depth>8)return 3;
 std::ifstream in(argc>2?argv[2]:"rules-8-20.tsv");if(!in)return 3;
 unsigned r;unsigned long mod,q;Cert c;
 while(in>>r>>mod>>q>>c.t>>c.s>>c.a>>c.b>>c.e>>c.A>>c.C>>c.D)rules[r].emplace(mod+q,c);
 for(unsigned long m=1;m<=3486784401UL;m*=3)mods.push_back(m);
 th.resize(cap+1);p3.push_back(1);mpz_class p2=1;unsigned o=0;
 for(unsigned j=1;j<=cap;++j){p2*=2;while(p3.back()<=p2){p3.push_back(p3.back()*3);++o;}th[j]=o;}
 while(p3.size()<=cap)p3.push_back(p3.back()*3);
 S.resize(depth+1);visit(1,0,0,0,1);
 std::cout<<"{\"depth\":"<<depth<<",\"forward_horizon\":8,\"replacement_max_length\":20,\"levels\":[";
 for(unsigned d=1;d<=depth;++d){if(d>1)std::cout<<",";auto&s=S[d];
 std::cout<<"{\"d\":"<<d<<",\"edges\":"<<s.edges<<",\"early\":"<<s.early<<",\"eligible\":"<<s.eligible<<",\"covered\":"<<s.covered<<",\"lower_lift_budget\":"<<s.lower_budget<<",\"same_lift_budget\":"<<s.same_budget<<",\"within_known_depth9\":"<<s.within9<<",\"div3\":"<<s.div3<<",\"div3covered\":"<<s.div3covered<<",\"transfer_unresolved\":"<<s.transfer_unresolved<<",\"max_h\":"<<s.maxh<<",\"max_transfer_bound\":"<<s.maxbound<<"}";
 }
 std::cout<<"]}\n";
}
