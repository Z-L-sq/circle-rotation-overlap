// Exact integer check for the circular overlap bound 5/27.
// C++17, standard library only. Run from the directory of circle_weights.txt.
// The first row has four positive beta weights. Each of the next 800 rows has
// a4,...,a8, |c|, w4,...,w8, gamma. The table was discovered numerically.
// Its validity follows solely from this exhaustive integer verification.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
using namespace std;

using Word = uint32_t;
using Int = int64_t;
using Key = array<int,6>;
using Row = array<Int,6>;
constexpr Word limit = 1u<<16;
constexpr Word mask = limit-1;
array<int,limit> ones{};
array<Key,limit> key{};
array<Row,limit> coeff{};
array<int,limit> center{};

void require(bool ok, string const &message) {
    if(!ok) throw runtime_error(message);
}
// Result bit i equals input bit i+k (indices modulo 16).
inline Word shift(Word x, int k) {
    k &= 15;
    return ((x>>k) | (x<<(16-k))) & mask;
}
bool representative(Word p) {
    for(int k=0;k<16;++k) {
        Word a=shift(p,k);
        if(a<p || (mask^a)<p) return false;
    }
    return true;
}

int main(int argc,char** argv) try {
    ifstream in(argc>1?argv[1]:"circle_weights.txt");
    array<Int,4> beta{};
    for(Int &b:beta) {
        require(bool(in>>b),"Cannot read beta.");
        require(0<b && b<=1000000,"Invalid beta.");
    }
    map<Key,Row> table;
    for(int i=0;i<800;++i) {
        Key a{};
        Row row{};
        for(int &v:a) require(bool(in>>v),"Missing key.");
        for(int j=0;j<6;++j) {
            require(bool(in>>row[j]),"Missing coefficient.");
            require(row[j]>=-1000000 && row[j]<=1000000,"Out of range.");
            if(j<5) require(row[j]>=0,"A w coefficient is negative.");
        }
        require(table.emplace(a,row).second,"Duplicate key.");
    }
    string more;
    require(!(in>>more),"Unexpected data after the table.");

    for(Word p=0;p<limit;++p) ones[p]=ones[p>>1]+int(p&1u);
    for(Word p=0;p<limit;++p) {
        for(int k=4;k<=8;++k) {
            int d=ones[p^shift(p,k)];
            require(d%2==0,"Odd self-distance.");
            key[p][k-4]=(d-10)/2;
        }
        center[p]=ones[p]-8;
        key[p][5]=abs(center[p]);
        coeff[p]=table.at(key[p]);
        coeff[p][5]*=(center[p]>0)-(center[p]<0);
    }

    // Each summand uses factors bounded by 10^6 and 300. The entire sum
    // fits easily in a signed 64-bit integer, even with all signs positive.
    Int worst=-(Int(1)<<60), count=0;
    int reps=0;
    Word worstP=0,worstQ=0;
    for(Word p=0;p<limit;++p) {
        if(!representative(p)) continue;
        ++reps;
        // d_k(p,q) = popcount(shift(p,16-k) XOR q).
        array<Word,4> first{},second{};
        for(int j=0;j<4;++j) {
            int k=4+j;
            first[j]=shift(p,16-k);
            second[j]=shift(p,k+1);
        }
        for(Word q=0;q<limit;++q) {
            Int score=0;
            for(int j=0;j<4;++j) {
                int pair_sum=ones[first[j]^q]+ones[second[j]^q];
                if(pair_sum%2) throw runtime_error("Odd cross-distance sum.");
                int b=(pair_sum-20)/2;
                score+=beta[j]*(27*b-2);
            }
            for(int j=0;j<5;++j) {
                score+=coeff[p][j]*(27*key[q][j]-1);
                score+=coeff[q][j]*(27*key[p][j]-1);
            }
            score+=27*(coeff[p][5]*center[q]+coeff[q][5]*center[p]);
            if(score>worst) {worst=score;worstP=p;worstQ=q;}
            ++count;
        }
    }
    cout<<"Keys: "<<table.size()<<". Representatives: "<<reps
        <<". Ordered pairs checked: "<<count<<".\n";
    cout<<"Maximum integer score: "<<worst<<" at "<<worstP<<", "<<worstQ<<".\n";
    require(reps==2068 && count==135528448LL,"Incorrect coverage.");
    require(worst<=0,"Inequality failed.");
    cout<<"Passed. The averaging argument gives C >= 5/27.\n";
    return 0;
} catch(exception const& ex) {
    cerr<<"ERROR: "<<ex.what()<<"\n";
    return 1;
}
