// Direct, arbitrary-precision extraction of all actual depth-11 children
// whose low H residue is in the exact rank-tie table. Prune only when
// no registered target can extend the current fixed low bits.
#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using U=uint64_t;
unsigned H=22,cap=4096,depth=11;
std::vector<unsigned char> rules;
std::vector<std::vector<unsigned char>> possible;
std::vector<mpz_class> powers;
std::vector<unsigned> th;
struct Count{U visited=0,unresolved=0;unsigned maxh=0;};
std::vector<Count> counts;
inline void step(mpz_class&x,unsigned w){if(w){mpz_mul_ui(x.get_mpz_t(),x.get_mpz_t(),3);mpz_add_ui(x.get_mpz_t(),x.get_mpz_t(),1);}mpz_fdiv_q_2exp(x.get_mpz_t(),x.get_mpz_t(),1);}
void visit(const mpz_class&seed,mpz_class x,unsigned o,unsigned L,unsigned d,unsigned r){
 auto &st=counts[d];++st.visited;
 for(unsigned j=L;j<cap;++j){
   unsigned w=mpz_odd_p(x.get_mpz_t())!=0,alt=1-w,oo=o+alt;
   if(d<depth&&oo>=th[j+1]){
     unsigned r2=r|(j<H?1u<<j:0u),l=std::min(H,j+1);
     if(possible[l][r2]&&(d+1<depth||rules[r2]==5)){
       mpz_class child; // The representative lift is addition, not an OR on seed bits.
       child=seed+(mpz_class(1)<<j);
       mpz_class y=x+powers[o];step(y,alt);visit(child,std::move(y),oo,j+1,d+1,r2);
     }
   }
   o+=w;
   if(o<th[j+1]){
     st.maxh=std::max(st.maxh,j+1);
     if(d==depth)std::cout<<seed.get_str()<<" "<<j+1<<" "<<r<<" "<<L<<"\n";
     return;
   }
   step(x,w);
 }
 ++st.unresolved;
}
int main(int argc,char**argv){
 H=argc>1?std::stoul(argv[1]):22;cap=argc>2?std::stoul(argv[2]):4096;
 if(H>26||cap<2||cap>32768)return 3;
 rules.resize(1u<<H);std::ifstream in(argc>3?argv[3]:"h22/rank-table-K11.bin",std::ios::binary);
 if(!in.read(reinterpret_cast<char*>(rules.data()),rules.size())||in.peek()!=EOF)return 3;
 possible.resize(H+1);for(unsigned l=0;l<=H;++l)possible[l].resize(1u<<l);
 for(unsigned r=0;r<(1u<<H);++r)if(rules[r]==5)for(unsigned l=0;l<=H;++l)possible[l][r&((1u<<l)-1)]=1;
 th.resize(cap+1);powers.push_back(1);mpz_class p2=1;unsigned o=0;
 for(unsigned j=1;j<=cap;++j){p2*=2;while(powers.back()<=p2){powers.push_back(powers.back()*3);++o;}th[j]=o;}
 while(powers.size()<=cap)powers.push_back(powers.back()*3);
 counts.resize(depth+1);visit(1,1,0,0,0,0);
 for(unsigned i=0;i<=depth;++i)std::cerr<<"depth "<<i<<" visited "<<counts[i].visited<<" unresolved "<<counts[i].unresolved<<" maxh "<<counts[i].maxh<<"\n";
 return std::any_of(counts.begin(),counts.end(),[](auto&s){return s.unresolved!=0;})?4:0;
}
