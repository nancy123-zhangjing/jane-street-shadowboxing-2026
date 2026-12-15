from phrase import *
if __name__=='__main__':
 build();a=tableau()
 res=[]
 for i,j in product(range(-12,13),repeat=2):
  b=a[22+i:33+i,22+j:33+j]
  for z in reduce(b,(i,j)):res.append(z)
  for f in [0,1]:
   for k in [0,1]:
    for y in [disp(T,b,0,k,False,f),disp(T.T,b.T,1,k,False,f)]:
     for txt in [y,y[::-1]]:
      if any(x in txt for x in ['THE','NEW','OLD','YEAR','GOOD','START','TWE','ENTY','SIX','LING','PRE','ELL','RING','OUT','HEL','WH','FOUR','CHE','FRI','JAN','EET','END','BOX','TIM','WOR','TWO']):
       print('hit',i,j,f,k,txt)
 print('best')
 for t in sorted(res,reverse=True)[:10]:print(t)
