typedef unsigned char u8; typedef unsigned short u16; typedef unsigned int u32; typedef short s16; typedef int s32;
typedef struct{s16 x,y,w,h;}R;
typedef struct{u32 at;s16 x,y;u16 w,h,tp;u8 u,v;s16 cx,cy;u8 r,g,b,p;s16 mx,my,sx,sy;s32 rot;}SP;
extern int LoadImage(R*,void*),DrawSync(int),ClearImage(R*,int,int,int),VSync(int),ActBuf(void),KeyOn(int,int,int,int),UtKeyOn(int,int,int,int,int,int,int),CdMix(u8*),KeyStat(int),Present(int),FbStart(void),FbFind(char*);
extern s16 CLIP[],OFS[]; extern s32 PAD,NEWPAD,DBGON,DBGVIEW; extern void DbgFlip(void);
extern void SortSp(SP*,void*,int);
extern u8 OT[],MNAME[]; extern s32 FRAME,FBPLAY; extern u32 VABP[]; extern u16 SHADOW; extern u32 VIDTBL[];
extern u8 BLOB[],STRS[]; extern u16 STRI[]; extern u8 PAIR[]; extern u16 KEYS[]; extern s32 NKEYS;
extern u8 GW[]; extern u16 GB[];           /* glyph widths (idx c-32), 12 rows each, MSB = left */
#define GH 12
static u16 line[288*17] ; static u16 sub[152/4*26*2] __attribute__((aligned(4)));
static SP sp; static R rc;
void memset(void*d,int v,int n){ volatile u8*p=d; while(n-->0)*p++=v; }
void memcpy(void*d,const void*s,int n){ volatile u8*p=d; const u8*q=s; while(n-->0)*p++=*q++; }
/* ---------- menu text ---------- */
static int gl(int c){ if(c==160)c=32; return (c>=32&&c<160)?c-32:'?'-32; }
void draw(u8*s,u32 xy,u32 wh,int size,int dx,int dy,int col,int bg){
  int w=(s16)wh,h=(s16)(wh>>16),x=0,i,j,c; u16 sh=SHADOW;
  rc.x=xy;rc.y=xy>>16;rc.w=w;rc.h=h; ClearImage(&rc,0,0,0);
  if(w>288)w=288; if(h>17)h=17;
  for(i=0;i<w*h;i++)line[i]=bg;
  if(s[0]==1)s=STRS+STRI[(s[1]&0x7f)|(s[2]&0x7f)<<7];
  while((c=*s++)){
    u16*g; int gw;
    if(c==2){x=*s++-1;continue;}
    if(c==3)continue;
    if(c>=0x81&&c<0xa0){ int d=*s++; if(!d)break; c=c<<8|d;
      if(c==0x8140)c=32; else if(c==0x8146)c=':'; else if(c==0x816d)c='['; else if(c==0x816e)c=']'; else if(c==0x817c||c==0x815d||c==0x8160)c='-';
      else if(c==0x8144)c='.'; else if(c==0x8148)c='?'; else if(c==0x8149)c='!'; else if(c==0x815e)c='/';
      else if(c>=0x824f&&c<=0x8258)c=c-0x824f+'0'; else if(c>=0x8260&&c<=0x8279)c=c-0x8260+'A'; else if(c>=0x8281&&c<=0x829a)c=c-0x8281+'a';
      else if(c==0x81a3)c=128; else if(c==0x81a5)c=129; else if(c==0x819c)c=130; else c='?';
    }
    c=gl(c); g=GB+c*GH; gw=GW[c];
    for(j=0;j<GH;j++){ u32 b=g[j]; int yy=j+2; if(yy>=h)break;
      for(i=0;b&0xffff;i++,b<<=1)if(b&0x8000){ int X=x+i;
        if(X<w)line[yy*w+X]=col;
        if(sh&&X+1<w&&yy+1<h&&line[(yy+1)*w+X+1]!=(u16)col)line[(yy+1)*w+X+1]=sh; } }
    x+=gw; if(x>=w)break;
  }
  rc.w=w;rc.h=h; LoadImage(&rc,line); DrawSync(0);
}
/* ---------- subtitles ---------- */
static u32 vkey,vt,fkey,ft; static s32 lastf,lastt,lastk; static u8*shown;
static u8 txt[200]; static s32 right;
int mix(u8*p){ right=!p[0]; return CdMix(p); }   /* 1076/1078 carry a different voice track left and right */
static int put(u8*o,int n,int c){ if(c>=128){ c=(c-128)*2; n=put(o,n,PAIR[c]); return put(o,n,PAIR[c+1]); } if(n<198)o[n++]=c; return n; }
static u8*find(u32 k){ int a=0,b=NKEYS-1; while(a<=b){ int m=(a+b)>>1; u32 v=KEYS[m*2]; if(v==k)return BLOB+KEYS[m*2+1]*2; if(v<k)a=m+1; else b=m-1; } return 0; }
static u8*cue(u32 k,int t){ u8*p=find(k); if(!p)return 0;
  for(;;){ int s=p[0]|p[1]<<8; if(s==0xffff||t<s)return 0; if(t<s+p[2]*2)return p; p+=3; while(*p++); } }
static void px(int x,int y,int c){ int X; if((u32)x>=304||(u32)y>=26)return; X=x; if(x>=152){X-=152;y+=26;}
  { u16*q=sub+y*38+(X>>2); int s=(X&3)*4; if(c==1)*q=(*q&~(15<<s))|1<<s; else if(!(*q>>s&15))*q|=2<<s; } }
static void render(u8*p){ int i,n=0,y=0,a; static const u16 pal[16]={0,0x7fff,0x8000};
  { volatile u32*z=(u32*)sub; for(i=0;i<38*26;i++)z[i]=0; }
  while((i=*p++))n=put(txt,n,i); txt[n]=0;
  a=0; { int L=0; for(i=0;i<n;i++)if(txt[i]==10)L=1; if(!L)y=vkey?13:6; }   /* off-screen lines can play over a three-row menu: keep them below it */
  while(a<n){ int w=0,x,e,j,k; for(e=a;e<n&&txt[e]!=10;e++)w+=GW[gl(txt[e])];
    x=(304-w)>>1; if(x<1)x=1;
    for(i=a;i<e;i++){ int c=gl(txt[i]); u16*g=GB+c*GH;
      for(j=0;j<GH;j++){ u32 b=g[j]; for(k=0;b&0xffff;k++,b<<=1)if(b&0x8000){ int X=x+k,Y=y+j+1;
        px(X,Y,1); px(X-1,Y,2);px(X+1,Y,2);px(X,Y-1,2);px(X,Y+1,2);px(X-1,Y-1,2);px(X+1,Y-1,2);px(X-1,Y+1,2);px(X+1,Y+1,2); } }
      x+=GW[c]; }
    y+=13; a=e+1; }
  rc.x=976;rc.y=436;rc.w=38;rc.h=52; LoadImage(&rc,sub);
  rc.y=488;rc.w=16;rc.h=1; LoadImage(&rc,(void*)pal); DrawSync(0);
}
/* the item and notebook views clip drawing to the picture: open the whole buffer for the subtitle, then restore */
static u32 cp[2][2][3];
static void area(int k,int*ot,int x,int y,int w,int h){ u32*p=cp[ActBuf()&1][k]; u32*e=(u32*)ot[1]; x+=OFS[0]; y+=OFS[1];
  p[1]=0xE3000000|x|y<<10; p[2]=0xE4000000|(x+w-1)|(y+h-1)<<10; p[0]=(*e&0xffffff)|2<<24; *e=(u32)p&0xffffff; }
/* Select+L1+L2+R1+R2 flips the developers' own debug switch (nothing in the retail game reaches it) */
static void debug(void){ static s32 last; s32 p=PAD; if(p==0x10f&&last!=p){ DbgFlip(); DBGVIEW=DBGON?1:0; NEWPAD=0; }
  else if(DBGON&&p==0xf&&last!=p&&last!=0x10f)DBGVIEW=(DBGVIEW+1)%3;   /* all four shoulders: next view (the original check misses presses) */
  last=p; }
int frame(int z){ debug();{
  u8*c=0; int now=VSync(-1); int k=0; u8*n=MNAME;
  while(*n>='0'&&*n<='9')k=k*10+*n++-'0';
  if(right&&(k==1076||k==1078))k+=2000;
  if(FRAME!=lastf||k!=lastk){lastf=FRAME;lastk=k;lastt=now;}
  if(vkey){ int t=(now-vt)>>2; if(t<1200)c=cue(vkey,t); else vkey=0; }
  if(!c&&fkey){ if(FBPLAY)c=cue(fkey,(now-ft)>>2); else fkey=0; }
  if(!c&&now-lastt<12)c=cue(k,FRAME);
  if(c!=shown){ shown=c; if(c)render(c+3); }
  if(c){ void*ot=OT+ActBuf()*20; area(0,ot,CLIP[0],CLIP[1],CLIP[2],CLIP[3]);
    sp.at=0x08000000; sp.w=152; sp.h=26; sp.tp=31; sp.u=64; sp.cx=976; sp.cy=488; sp.r=sp.g=sp.b=128; sp.sx=sp.sy=4096;
    sp.x=8; sp.y=210; sp.v=180; SortSp(&sp,ot,0); sp.x=160; sp.v=206; SortSp(&sp,ot,0); area(1,ot,0,0,320,240); }
  return DrawSync(0);
}}
static void voice(int vab,int prog,int note){ u32 h=VABP[vab&31]; if(h){ h=*(u32*)(h+12); vkey=0x8000|((((h>>4)*VMUL)+(prog<<5)+note)&0x7fff); if(find(vkey))vt=VSync(-1); else vkey=0; } }
int keyon(int a,int note,int l,int r){ voice(a>>8,a&255,note>>8); return KeyOn(a,note,l,r); }
int utkeyon(int vab,int prog,int tone,int note,int fine,int l,int r){ voice(vab,prog,note); return UtKeyOn(vab,prog,tone,note,fine,l,r); }   /* off-screen lines */
int fbfind(char*s){ char*p=s; int k=0; while(*p>='0'&&*p<='9')k=k*10+*p++-'0'; fkey=0x4000+k; return FbFind(s); }
int fbstart(void){ int r=FbStart(); ft=VSync(-1); return r; }
void waitv(int v){ int s; do{ Present(1); s=KeyStat(1<<v); }while(s&&s!=3); }   /* keep redrawing while a blocking voice plays, so its subtitle shows */
