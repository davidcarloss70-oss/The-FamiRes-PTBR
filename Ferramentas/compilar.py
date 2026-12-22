from pathlib import Path
import sys,struct,re,hashlib,shutil,json
r=Path(__file__).resolve().parents[1]
if not __debug__:raise RuntimeError('Execute sem -O para preservar as verificações.')
for folder in ['Edicoes','Patches']:(r/folder).mkdir(exist_ok=True)
bins=list((r/'ROM').glob('*.bin'))
if len(bins)!=1 or not bins[0].with_suffix('.cue').exists():
 raise ValueError('Use apenas o BIN original e o CUE de mesmo nome na pasta ROM.')
src=bins[0]
f=src.open('rb')
def read(l,n):
 f.seek(l*2352)
 return b''.join(f.read(2352)[24:2072] for _ in range((n+2047)//2048))[:n]
files={}
def rec(b,path=''):
 l,n=struct.unpack_from('<I4xI',b,2)
 if not b[25]&2:files[path]=(l,n);return
 data=read(l,n);i=0
 while i<n:
  if not data[i]:i+=2048-i%2048;continue
  a=data[i:i+data[i]];i+=len(a)
  if a[33]>1:rec(a,path+'/'+a[33:33+a[32]].decode().split(';')[0])
rec(read(16,2048)[156:])
def get(k):return read(*files[k])
m,t,w=[get('/DATA/DATS/'+k) for k in ['STR_RES.DAT','FONT.TXT','WORDCODE.TBL']]
rows=list(struct.iter_unpack('<II',m[8:0x4100]))
def raw(i):return m[rows[i][1]:].split(b'\0')[0]


assert hashlib.sha256(src.read_bytes()).hexdigest()=='6b677b1950c9e4f3d4443ea0f6cd514ad3df031ccf96349dba54501fb7b6a39b'
import unicodedata
slots=dict(zip('áçúíéàêãôÓõóâÁ','#$&@^_`{|}~;<>'))
def encode(s):
 assert not set(slots.values()).intersection(s),s
 return ''.join(slots.get(c,c) for c in s).encode('ascii')
font=bytearray(get('/DATA/TIM/FONT6X12.TIM'))
def pos(c,y):
 i=ord(c)-32
 return 64+(12*(i//16)+y)*48+(i%16)*3
def tile(c):
 return [[font[pos(c,y)+x//2]>>(4*(x%2))&15 for x in range(6)] for y in range(12)]
for c,dst in slots.items():
 letter=unicodedata.normalize('NFD',c)[0]
 g=tile(letter)
 if letter.isupper():g=[[0]*6]+g[:-1]
 if letter=='i':g[1]=[0]*6;g[2]=[0]*6
 marks=[8,4] if c in 'áúíéóÓÁ' else [2,4] if c=='à' else [6,9] if c in 'ãõ' else [4,10] if c!='ç' else [4,2]
 for j,row in enumerate(marks):
  g[(10 if c=='ç' else 0 if letter.isupper() else 1)+j]=[(row>>i)&1 for i in range(6)]
 for y,line in enumerate(g):
  p=pos(dst,y)
  font[p:p+3]=bytes(line[x]+16*line[x+1] for x in (0,2,4))
def sign(name,label,w,h,bg):
 image=bytearray(get('/DATA/TIM/'+name+'.TIM'))
 assert len(image)==64+w*h//2
 pixels=[bg]*(w*h)
 for j,c in enumerate(label):
  for y,line in enumerate(tile(c)[1:10]):
   for x,on in enumerate(line):
    if not on:continue
    left=(w-len(label)*12)//2+j*12+2*x
    top=(h-9)//2+y
    for dy in (-1,0,1):
     for dx in (-1,0,1,2):
      i=(top+dy)*w+left+dx
      if pixels[i]==bg:pixels[i]=7 if bg else 2
    pixels[top*w+left:top*w+left+2]=[0 if bg else 15-y//2]*2
 image[64:]=bytes(a+16*b for a,b in zip(pixels[::2],pixels[1::2]))
 return image
push=sign('PUSH','APERTE START',176,20,15)
loading=sign('LOADING','CARREGANDO',128,16,0)
pt=json.loads((r/'Textos/ptbr.json').read_text('utf8'))
out=bytearray(m[:0x4100])
seen={}
for i,(key,p) in enumerate(rows):
 data=raw(i)
 assert m[p+len(data)]==0
 if str(i) in pt:
  value=encode(pt[str(i)])
  assert re.findall(rb'%[-0-9]*l?[ds]',value)==re.findall(rb'%[-0-9]*l?[ds]',data),i
  if 300<=i<=447 and (len(value)>12 or not re.fullmatch(rb'[A-Za-z ]+',value)):
   raise ValueError(f'Nome {i}: use até 12 letras latinas e espaços, contando o espaço final.')
  if i==1428:value+=b' = Apagar'
  elif b'\xff' in data and i not in (*range(141,265),*range(295,300),377,401,1461,1464,1468,1470,1471,1472,1473,1490,1492,1493,1494,1529):raise ValueError(i)
  data=b'\xf0'+value
 struct.pack_into('<I',out,12+i*8,seen.get(data,len(out)))
 if data in seen:continue
 seen[data]=len(out)
 out+=data+b'\0'
print(len(pt),len(out),len(m))
assert len(out)<=len(m), "Textos excedem o espaço disponível"
out.extend(bytes(len(m)-len(out)))
exe=bytearray(get('/SL_MAIN.EXE'))
for k,v in json.loads((r/'Textos/interface.json').read_text('utf8')).items():
 i=int(k);end=exe.index(0,i)
 b=encode(v)
 if 806840<=i<=807876:
  while end<i+7 and exe[end+1]==0:end+=1
 assert len(b)<=end-i,k
 exe[i:end]=b.ljust(end-i,b'\0')
# Fundo opaco na caixa de ajuda para ocultar o saldo sob o texto.
assert exe[447440:447444]==bytes.fromhex('03006334')
exe[447440]=1
# Dicas acima da barra financeira, em uma linha de 14 pixels.
assert exe[447392]==22 and exe[447768]==5
exe[447392]=14
exe[447768]=1
call=struct.pack('<II',0x0c000000+0xeb75c//4,0x240400ca)
for ref in re.finditer(re.escape(call),bytes(exe)):
 exe[ref.start()+4]=194
save=bytearray(get('/SAVELOAD.BIN'))
for offset,s in {40:'Partida %s',60:'Cenário',72:'%d/%d/%d %d:%02d',104:'%dpt',112:'Recorde -',128:'Vit. -',140:'Recorde %d',156:'Vit. %2d'}.items():
 end=save.index(0,offset)
 b=encode(s)
 assert len(b)<=end-offset
 save[offset:end]=b.ljust(end-offset,b'\0')

# Letreiro: mantém o prato, os talheres e o fundo do TIM original.
title=bytearray(get('/DATA/TIM/TITLE.TIM'))
def pixel(x,y,v):
 title[532+y*336+x]=v
palette=struct.unpack_from('<256H',title,20)
def red(level):
 return min(range(1,255),key=lambda n:((palette[n]&31)*8-level)**2+(((palette[n]>>5)&31)*8)**2+(((palette[n]>>10)*8&248)-28)**2)
reds=[red(n) for n in range(256)]
for y in range(58,151):
 for x in range(40,275):
  d=((x-157)/117)**2+((y-104)/46)**2
  if d<=1 and not (62<=y<85 and 139<x<186 and (palette[title[532+y*336+x]]&31)>25):
   pixel(x,y,reds[int(210-95*d**5-20*(y-104)/46)])
letters={'T':[31,4,4,4,4,4,4],'H':[17,17,17,31,17,17,17],
'E':[31,16,16,30,16,16,31],'F':[31,16,16,30,16,16,16],
'A':[14,17,17,31,17,17,17],'M':[17,27,21,21,17,17,17],
'I':[31,4,4,4,4,4,31],'R':[30,17,17,30,20,18,17],
'S':[15,16,16,14,1,1,30],' ':[0]*7}
dots=set()
for j,c in enumerate('THE FAMIRES'):
 for y,line in enumerate(letters[c]):
  for x in range(5):
   if line&(16>>x):
    for u in range(3):
     for v in range(4):dots.add((60+j*18+x*3+u,89+y*4+v))
for dx,dy,radius,color in [(2,3,2,10),(0,0,1,0),(0,0,0,224)]:
 for x,y in dots:
  for u in range(-radius,radius+1):
   for v in range(-radius,radius+1):
    pixel(x+dx+u,y+dy+v,203 if not radius and y>102 else color)
for j,c in enumerate('RESTAURANTE DA FAMILIA'):
 for y,row in enumerate(tile(c)):
  for x,on in enumerate(row):
   if on:pixel(92+j*6+x,124+y,255)
for x,y in [(202,123),(203,122)]:pixel(x,y,255)
# Teclado e painéis da versão SuperLite
keyboard=bytearray(w)
for j,line in enumerate(['ABCDEFGHIJKLM','NOPQRSTUVWXYZ','','0123456789','','-!?+()/']):
 for i in range(14):
  c=line[i:i+1]
  b=chr(ord(c)+0xfee0).encode('cp932') if c else b'\x81\x50'
  kpos=28*j+2*i
  keyboard[kpos:kpos+2]=b
for j in range(6,10):keyboard[28*j:28*j+28]=b'\x81\x50'*14
vram=bytearray(get('/DATA/TIM/VRAM_01.TIM'))
graficos=json.loads((r/'Textos/graficos.json').read_text('utf8'))
def panel(x,y,width,height,text,fg=15,bg=0,scale=1):
 text=graficos.get(text,text)
 text=encode(text).decode('ascii')
 assert len(text)*6*scale<=width+1,text
 for dy in range(height):
  for dx in range(width):
   col=dx-(width-len(text)*6*scale)//2
   row=dy-(height-12*scale)//2
   color=bg
   if 0<=col<6*scale*len(text) and 0<=row<12*scale:
    c=text[col//(6*scale)]
    if tile(c)[row//scale][col//scale%6]:color=fg
   p=20+(y+dy)*1408+(x+dx)//2
   shift=((x+dx)%2)*4
   vram[p]=(vram[p]&~(15<<shift))|(color<<shift)
for j,c in enumerate('AMD..Y'):
 panel(512+12*j,12,12,12,c)
panel(584,12,24,12,'CX')
panel(608,12,36,12,'AREA')
panel(259,25,44,10,'PONTOS',0,3)
panel(259,36,55,11,'PROGRESSO',0,3)
panel(369,25,8,8,'J',8)
panel(369,33,8,8,'O',8)
panel(369,41,8,8,'C',8)
panel(448,0,32,12,'GER.',1,2)
panel(448,12,32,12,'CHEF',1,2)
for j,label in enumerate(['RIVAL VENDEU','100 MIL','GUIOZAS']):
 panel(256,192+j*21,128,21,label,14,0,1)
panel(384,192,128,42,'FALENCIA',15,0,2)
panel(384,234,128,22,'CARREGANDO',15,0,2)

for key,v in json.loads((r/'Textos/cartao.json').read_text('utf8')).items():
 i=int(key)
 end=save.index(0,i)
 assert (i==10636 or save[i-1]==0) and len(encode(v))<=end-i,(i,v)
 save[i:end]=encode(v).ljust(end-i,b'\0')
# Título do cartão de memória: o BIOS só aceita Shift-JIS de largura inteira.
end=save.index(0,12660)
b='ＦａｍｉＲｅｓ「%s」%d／%d／%d－%d'
b=b.encode('cp932')
assert len(b)<=end-12660
save[12660:end]=b.ljust(end-12660,b'\0')
# Exibe o valor decimal inteiro no painel, sem dividir em grupos de quatro.
assert exe[438624:438628]==bytes.fromhex('0900222a')
struct.pack_into('<7I',exe,438624,0xa3a00040,0xa3a00050,0x27a40060,0x0c000000+0xf2b80//4,0x02002821,0x08000000+0xe9378//4,0)
# Símbolo do iene
panel(572,12,12,12,'Y')
for dy in (18,20):
 for dx in range(575,580):
  vram[20+dy*1408+dx//2]|=15<<(4*(dx%2))

# Terreno e cartão. Reserva só o sufixo " Y" e insere-o uma vez.
assert exe[0x9db84:0x9db86]=='円'.encode('cp932')
exe[0x9db84:0x9db86]=b' Y'
struct.pack_into('<I',exe,50436,0x24020002)
struct.pack_into('<I',exe,50524,0x01401021)

for j,label in enumerate(['RAPIDO','NORMAL','LENTO','PARAR']):
 panel(448,48+12*j,64,12,label)
panel(624,0,72,12,'VISAO')
panel(656,12,40,12,'PONTOS')
for y,words in [(114,['Edu','Saude','Foco','Fama','Carga','Limpa','Vigor','Mem.','Lava']),
                (154,['Edu','Forca','Limpa','Vigor','Mem.','Lava','Saude','Foco','Atend'])]:
 for j,label in enumerate(words):
  panel([260,310,360][j%3],y+12*(j//3),30,12,label,14)
for j,c in enumerate(['Sol','Bom','Nuv.','Chuv','Temp','Neve','Ne+','Tuf.']):
 panel(2792,116+j*12,24,12,c)
panel(108,218,124,24,'APURANDO',1,14,2)
F={};B={};T={}
for i in range(256):
 j=(i<<1)^(0x11d if i&128 else 0)
 F[i]=j;B[i^j]=i
 x=i
 for _ in range(8):x=(x>>1)^(0xd8018001 if x&1 else 0)
 T[i]=x
def ecc(data,m,n,mult,inc):
 out=bytearray(2*m)
 for k in range(m):
  i=(k>>1)*mult+(k&1)
  a=b=0
  for _ in range(n):
   x=data[i];i=(i+inc)%(m*n)
   a=F[a^x];b^=x
  a=B[F[a]^b]
  out[k]=a;out[k+m]=a^b
 return out
def fix(s):
 assert s[15]==2 and not s[18]&32 and s[16:20]==s[20:24]
 v=0
 for x in s[16:2072]:v=(v>>8)^T[(v^x)&255]
 struct.pack_into('<I',s,2072,v)
 head=s[12:16];s[12:16]=bytes(4)
 s[2076:2248]=ecc(s[12:],86,24,2,86)
 s[2248:]=ecc(s[12:],52,43,86,88)
 s[12:16]=head
 return s
dest=r/'Edicoes/The-FamiRes-PTBR.bin'
tmp=dest.with_suffix('.tmp')
shutil.copyfile(src,tmp)
changes=[]
with tmp.open('r+b') as f:
 for key,out in [('/DATA/DATS/STR_RES.DAT',out),('/SL_MAIN.EXE',exe),('/DATA/DATS/WORDCODE.TBL',keyboard),('/DATA/TIM/VRAM_01.TIM',vram),('/SAVELOAD.BIN',save),('/DATA/TIM/TITLE.TIM',title),('/DATA/TIM/FONT6X12.TIM',font),('/DATA/TIM/PUSH.TIM',push),('/DATA/TIM/LOADING.TIM',loading)]:
  l,n=files[key]
  for i in range(0,n,2048):
   pos=(l+i//2048)*2352
   f.seek(pos)
   sec=bytearray(f.read(2352))
   part=out[i:i+2048]
   sec[24:24+len(part)]=part
   f.seek(pos)
   if part!=read(l+i//2048,len(part)):
    f.seek(pos)
    f.write(fix(sec))
    changes.append(pos)
  assert get(key)==out
 from video import video
 for sector,data in video(f,r,files):
  pos=sector*2352
  f.seek(pos)
  f.write(fix(data))
  changes.append(pos)
tmp.replace(dest)
dest.with_suffix('.cue').write_text(src.with_suffix('.cue').read_text().replace(src.name,dest.name),'ascii')

ppf=bytearray(b'PPF30'+bytes([2])+b'The FamiRes PT-BR SLPM-87253'.ljust(50)+bytes(4))
with src.open('rb') as base,dest.open('rb') as edited:
 for pos in sorted(changes):
  base.seek(pos)
  edited.seek(pos)
  old=base.read(2352)
  new=edited.read(2352)
  assert fix(bytearray(new))==new
  i=0
  while i<2352:
   if old[i]==new[i]:
    i+=1
    continue
   j=i+1
   while j<min(i+255,2352) and old[j:j+12]!=new[j:j+12]:j+=1
   ppf.extend(struct.pack('<QB',pos+i,j-i)+new[i:j])
   i=j
patch=r/'Patches/The-FamiRes-PTBR.ppf'
patch.write_bytes(ppf)
test=bytearray(src.read_bytes())
i=60
while i<len(ppf):
 pos,n=struct.unpack_from('<QB',ppf,i)
 i+=9
 test[pos:pos+n]=ppf[i:i+n]
 i+=n
assert test==dest.read_bytes()
print(len(changes),'setores verificados',len(ppf),'bytes PPF')
