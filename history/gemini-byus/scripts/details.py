exec(open(__file__.replace('details.py','sample.py'),encoding='utf8').read().split('vf=')[0])
for t in [0,5,10,64,70,78,83,203,214,224,236,245,253,264,281,306,346,421,434,440,455,465,475,485,495,531,549,558,565,570,582,590]:
 subprocess.run([ff,'-v','error','-ss',str(t),'-i',src,'-frames:v','1','-vf','scale=1280:-1','-q:v','2',str(p/f'detail-{t:03}.jpg'),'-y'],check=True)
