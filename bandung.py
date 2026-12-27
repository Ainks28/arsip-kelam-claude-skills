import random
s={'t':270,'u':100000,'e':100,'h':0,'f':0,'o':0}
def jam(): return f"{s['t']//60:02d}.{s['t']%60:02d}"
def st(): print(f"\n🕐{jam()} 💰Rp{s['u']:,} ⚡{s['e']} 😄{s['h']} 📸{s['f']} 🎁{s['o']}")
def pilih(j,o):
 print('\n'+j)
 for i,x in enumerate(o,1): print(i,x[0])
 while True:
  a=input('Pilih: ')
  if a.isdigit() and 1<=int(a)<=len(o): return o[int(a)-1][1]
def bayar(n):
 if s['u']<n: print('💸 Uang kurang!'); return False
 s['u']-=n; return True
def acak():
 if random.random()<.35:
  p,d=random.choice([('🌧️ Hujan, telat 10 menit',('t',10)),('📸 Foto bagus!',('f',1)),('😴 Ngantuk',('e',-8)),('🧓 Dikasih permen',('h',6)),('🚦 Macet 8 menit',('t',8))])
  print(p); s[d[0]]=max(0,s[d[0]]+d[1])
def skor():
 n=s['h']+s['f']*10+s['o']*8+s['e']+s['u']//1000
 print(f"\nSKOR {n} —", '🏆 LEGENDA PULANG-PERGI' if n>=220 else '🥇 Penjelajah Bandung' if n>=170 else '🥈 Wisatawan Nekat' if n>=120 else '🥉 Yang Penting Berangkat')
def gagal(p): print('\n💀',p); skor(); raise SystemExit
print('🚂 BANDUNG PULANG-PERGI: Misi Kereta Terakhir')
print('Berangkat 04.30, uang Rp100.000, pulang hari ini juga!')
try:
 st(); c=pilih('Ke Stasiun Sukabumi naik apa? KA 05.15!',[
  ('Ojek Rp7.000, 20 menit',(7000,20,0)),('Angkot Rp5.000, 35 menit',(5000,35,-3)),('Jalan kaki gratis, 50 menit',(0,50,-15))])
 bayar(c[0]); s['t']+=c[1]; s['e']+=c[2]; acak()
 if s['t']>315: gagal('KA Siliwangi sudah berangkat!')
 bayar(5000); print('🚂💨 KA Siliwangi → Cipatat')
 c=pilih('Di kereta ngapain?',[('Tidur','t'),('Foto pagi','f'),('Ngobrol','n')])
 if c=='t': s['e']=min(100,s['e']+25)
 elif c=='f': s['f']+=2; s['h']+=8
 else: s['h']+=10
 s['t']=450; st(); print('Tiba Cipatat 07.30, Commuter Line 08.53')
 c=pilih('Ke Padalarang naik apa?',[('Angkot kuning Rp12.000, 60 menit',(12000,60)),('Ojek Rp35.000, 40 menit',(35000,40)),('Angkot murah Rp10.000, 80 menit',(10000,80))])
 if not bayar(c[0]): c=(10000,80); bayar(c[0])
 s['t']+=c[1]; acak(); bayar(5000)
 if s['t']<=533: s['t']=571; print('🎉 Tiba Bandung 09.31!')
 else: s['t']+=60; print('⏰ Ketinggalan kereta, tiba Bandung',jam())
 s['h']+=15
 acts=[('☕ Ngopi Rp15.000, 45m',15000,45,{'h':18,'e':5}),('🍜 Makan Rp25.000, 60m',25000,60,{'h':20,'e':20}),
 ('📸 Foto Braga gratis, 40m',0,40,{'h':15,'f':3}),('🏛️ Museum Rp10.000, 70m',10000,70,{'h':16,'f':1}),
 ('🌳 Taman gratis, 30m',0,30,{'h':8,'e':12}),('🎁 Oleh-oleh Rp20.000, 30m',20000,30,{'h':10,'o':1})]
 while True:
  st(); sisa=1037-s['t']
  if sisa<=0: gagal('Lewat 17.17, kereta pulang berangkat!')
  print(f'⏳ Sisa {sisa//60} jam {sisa%60} menit sebelum kereta pulang')
  a=pilih('Di Bandung ngapain?',[(x[0],x) for x in acts]+[('🚂 Pulang ke stasiun',None)])
  if a is None: s['t']+=20; break
  if not bayar(a[1]): continue
  s['t']+=a[2]
  for k,v in a[3].items(): s[k]=min(100,s[k]+v) if k=='e' else s[k]+v
  acak()
 if s['t']>1037: gagal('Sampai stasiun telat, kereta 17.17 jalan!')
 bayar(5000); s['t']=1075; print('🚂💨 Bandung → Padalarang, tiba 17.55')
 c=pilih('Ke Cipatat naik apa? Siliwangi terakhir 19.30!',[('Angkot Rp12.000, 50 menit',(12000,50)),('Ojek Rp35.000, 35 menit',(35000,35))])
 while not bayar(c[0]):
  c=pilih('Pilih yang lain',[('Angkot Rp12.000, 50 menit',(12000,50)),('Ojek Rp35.000, 35 menit',(35000,35))])
 s['t']+=c[1]; acak(); st()
 if s['t']>1170: gagal('Siliwangi terakhir berangkat! Nginep di Cipatat.')
 bayar(5000); print('🚂💨 Cipatat → Sukabumi, tiba 21.45')
 if bayar(7000): s['t']=1325; print('🏠 Sampai rumah 22.05. MISI BERHASIL!')
 else: s['t']=1355; print('🚶 Jalan kaki pulang 22.35. Tetap berhasil!')
 s['h']+=20; skor()
except KeyboardInterrupt:
 print('\nBerhenti. Jalankan lagi: python ~/bandung.py')
