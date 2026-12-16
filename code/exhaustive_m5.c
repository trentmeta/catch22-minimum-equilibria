// Solver-free exhaustive check (added in final independent review), m=5, T=4, p0 util normalized [4,3,2,1].
// Enumerates slot-symmetry representatives: if slot1 nonterminal, slot0<=slot1
// (swapping both-nonterminal slots is a situation relabelling preserving
// labelled and quotient NE counts); slot1 terminal: any slot0.
// Class filters: slot0 nonterminal; terminal move only to owner util 2/3;
// terminal reachable from every position; every terminal realized.
// Searches for labelled NE <= K (and quotient NE <= K) counterexample.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
int owners_[5];
int succ_[5][2];
int util_[3][4];
int outcomes_[32];
int opt_s0[35], opt_s1[35], nopt;
long long succ_checked=0, succ_valid=0, games_checked=0;
int Kglob;
int utilA_[5]={4,3,2,1,0};
int outcome_of(int sigma){
  int v=0;
  for(int step=0;step<20;step++){
    if(v>=5) return v-5;
    int bit=(sigma>>v)&1;
    v=succ_[v][bit];
  }
  return 4;
}
int reachable_ok(){
  int reach[5]={0,0,0,0,0};
  for(int v=0;v<5;v++) if(succ_[v][0]>=5||succ_[v][1]>=5) reach[v]=1;
  for(int it=0;it<5;it++)
    for(int v=0;v<5;v++) if(!reach[v])
      for(int k=0;k<2;k++){int w=succ_[v][k]; if(w<5&&reach[w]) reach[v]=1;}
  for(int v=0;v<5;v++) if(!reach[v]) return 0;
  return 1;
}
// returns 1 if counterexample (labelled<=K or quotient<=K), sets counts
int check_game(int *lab,int *quo){
  int coin[5]; for(int v=0;v<5;v++) coin[v]=(succ_[v][0]==succ_[v][1]);
  int seen[32]={0}; int lc=0,qc=0;
  for(int sigma=0;sigma<32;sigma++){
    int o=outcomes_[sigma]; int imp=0;
    for(int i=0;i<3&&!imp;i++){
      int mine[5],nm=0;
      for(int v=0;v<5;v++) if(owners_[v]==i) mine[nm++]=v;
      int cur = (o==4?0:util_[i][o]);
      for(int alt=0;alt<(1<<nm);alt++){
        int dev=sigma;
        for(int j=0;j<nm;j++){ if((alt>>j)&1) dev|=(1<<mine[j]); else dev&=~(1<<mine[j]); }
        int do_=outcomes_[dev]; int du=(do_==4?0:util_[i][do_]);
        if(du>cur){imp=1;break;}
      }
    }
    if(!imp){
      lc++;
      int canon=sigma; for(int v=0;v<5;v++) if(coin[v]) canon&=~(1<<v);
      if(!seen[canon]){seen[canon]=1;qc++;}
      if(lc>Kglob && qc>Kglob){*lab=lc;*quo=qc;return 0;}
    }
  }
  *lab=lc;*quo=qc;
  return (lc<=Kglob||qc<=Kglob);
}
int perms[24][4]; int nperm=0;
void gen_perms(){
  int a[4]={1,2,3,4};
  // simple recursion via loops over distinct
  for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(j!=i)for(int k=0;k<4;k++)if(k!=i&&k!=j)for(int l=0;l<4;l++)if(l!=i&&l!=j&&l!=k){
    perms[nperm][0]=a[i];perms[nperm][1]=a[j];perms[nperm][2]=a[k];perms[nperm][3]=a[l];nperm++;
  }
}
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage: exhaustive_m5 OWNERS5 K  e.g. exhaustive_m5 00112 0\n");return 2;}
  // owners as 5 digits, K
  for(int v=0;v<5;v++) owners_[v]=argv[1][v]-'0';
  Kglob=atoi(argv[2]);
  gen_perms();
  nopt=0;
  for(int s0=0;s0<5;s0++) for(int s1=s0;s1<5;s1++){opt_s0[nopt]=s0;opt_s1[nopt]=s1;nopt++;}
  for(int s0=0;s0<5;s0++) for(int t=0;t<4;t++){opt_s0[nopt]=s0;opt_s1[nopt]=5+t;nopt++;}
  printf("options per position=%d perms=%d owners=%s K=%d\n",nopt,nperm,argv[1],Kglob); fflush(stdout);
  util_[0][0]=4;util_[0][1]=3;util_[0][2]=2;util_[0][3]=1;
  int idx[5];
  for(idx[0]=0;idx[0]<nopt;idx[0]++)for(idx[1]=0;idx[1]<nopt;idx[1]++)for(idx[2]=0;idx[2]<nopt;idx[2]++)for(idx[3]=0;idx[3]<nopt;idx[3]++)for(idx[4]=0;idx[4]<nopt;idx[4]++){
    succ_checked++;
    int mask=0; int badA=0;
    for(int v=0;v<5;v++){
      succ_[v][0]=opt_s0[idx[v]]; succ_[v][1]=opt_s1[idx[v]];
      if(succ_[v][1]>=5){
        int t=succ_[v][1]-5; mask|=(1<<t);
        if(owners_[v]==0 && !(t==1||t==2)) badA=1; // A util 4,3,2,1: middle terminals 1,2
      }
    }
    if(mask!=15||badA) continue; // realized => terminal moves cover all terminals
    if(!reachable_ok()) continue;
    int omask=0;
    for(int sigma=0;sigma<32;sigma++){outcomes_[sigma]=outcome_of(sigma); if(outcomes_[sigma]<4) omask|=(1<<outcomes_[sigma]);}
    if(omask!=15) continue;
    succ_valid++;
    // utility profiles for players 1,2 filtered by terminal-move middle rule
    for(int p1=0;p1<24;p1++)for(int p2=0;p2<24;p2++){
      for(int a=0;a<4;a++){util_[1][a]=perms[p1][a];util_[2][a]=perms[p2][a];}
      int ok=1;
      for(int v=0;v<5&&ok;v++) if(succ_[v][1]>=5){
        int t=succ_[v][1]-5; int u=util_[owners_[v]][t];
        if(u<2||u>3) ok=0;
      }
      if(!ok) continue;
      games_checked++;
      int lab,quo;
      if(check_game(&lab,&quo)){
        printf("COUNTEREXAMPLE labelled=%d quotient=%d succ=",lab,quo);
        for(int v=0;v<5;v++) printf("[%d,%d]",succ_[v][0],succ_[v][1]);
        printf(" util=");
        for(int i=0;i<3;i++){printf("[");for(int a=0;a<4;a++)printf("%d%s",util_[i][a],a<3?",":"");printf("]");}
        printf("\n"); return 2;
      }
    }
  }
  printf("NO counterexample NE<=%d : succ_checked=%lld succ_valid(realized+reach+Arule)=%lld games_checked(util-filtered)=%lld\n",
         Kglob,succ_checked,succ_valid,games_checked);
  return 0;
}
