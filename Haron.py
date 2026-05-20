import pandas as pd  
import matplotlib.pyplot as pl
a=pd.read_csv("data/2000-2001.csv")
b=pd.read_csv("data/2001-2002.csv")
c=pd.read_csv("data/2002-2003.csv")
d=pd.read_csv("data/2003-2004.csv")
e=pd.read_csv("data/2004-2005.csv")
f=pd.read_csv("data/2005-2006.csv")
g=pd.read_csv("data/2006-2007.csv")
h=pd.read_csv("data/2007-2008.csv")
i=pd.read_csv("data/2008-2009.csv")
j=pd.read_csv("data/2009-2010.csv")
k=pd.read_csv("data/2010-2011.csv")
l=pd.read_csv("data/2011-2012.csv")
m=pd.read_csv("data/2012-2013.csv")
n=pd.read_csv("data/2013-2014.csv")
o=pd.read_csv("data/2014-2015.csv")
p=pd.read_csv("data/2015-2016.csv")
q=pd.read_csv("data/2016-2017.csv")
r=pd.read_csv("data/2017-2018.csv")
s=pd.read_csv("data/2018-2019.csv")
t=pd.read_csv("data/2019-2020.csv")
u=pd.read_csv("data/2021-2022.csv")
v=pd.read_csv("data/2022-2023.csv")
w=pd.read_csv("data/2023-2024.csv")
print("")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  
print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
print() 
print("                         PREMIER LEAGUE ANALYSIS OF THE YEAR 2000-2024          ")
print("")
print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
print("")
print("")
name=input("                 To Proceed, Enter Your Name: ")
if len(name)==0 or name.isdigit()==True or name.isspace()==True:
     print('                          Invalid Name')
print("")
print('-_-_-_-_-_-_-_-_-_-_-_-_-_-Welcome',name,'To Premier League Analysis-_-_-_-_-_--_-_-_-_-_-_- ')
print('')
print('Premier League Analysis is a software where Season Review of Premier league is stored' ,
           'and',  'can be analysed by the users')
print('')
print('--------------------------------------------MAIN MENU---------------------------------------')
print('')
print('+++++++++++++++++++++++++++++++ Hope You Will Enjoy Your Time ++++++++++++++++++++++++++++++')
print("")
print('               ----------------- Select an Option------------------                         ')
print('')
print('1 -  To View Points Table of the year 2000-2001' )
print('2 -  To View Points Table of the year 2001-2002' )
print('3 -  To View Points Table of the year 2002-2003' )
print('4 -  To View Points Table of the year 2003-2004' )
print('5 -  To View Points Table of the year 2004-2005' )
print('6 -  To View Points Table of the year 2005-2006' )
print('7 -  To View Points Table of the year 2006-2007' )
print('8 -  To View Points Table of the year 2007-2008' )
print('9 -  To View Points Table of the year 2008-2009' )
print('10 - To View Points Table of the year 2009-2010')
print('11 - To View Points Table of the year 2010-2011' )
print('12 - To View Points Table of the year 2011-2012' )
print('13 - To View Points Table of the year 2012-2013' )
print('14 - To View Points Table of the year 2013-2014' )
print('15 - To View Points Table of the year 2014-2015' )
print('16 - To View Points Table of the year 2015-2016' )
print('17 - To View Points Table of the year 2016-2017' )
print('18 - To View Points Table of the year 2017-2018' )
print('19 - To View Points Table of the year 2018-2019' )
print('20 - To View Points Table of the year 2019-2020' )
print('21 - To View Points Table of the year 2020-2021' )
print('22 - To View Points Table of the year 2021-2022' )
print('23 - To View Points Table of the year 2022-2023' )
print('24 - To View Points Table of the year 2023-2034' )
print('25 -Exit Menue')
print("")

ch=int(input('\n\n Enter your Choice:'))

if ch==1:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    usa =int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if usa==1:
        print(a[['Pos','Club','Pl','GD','Pts']])
    elif usa==2:
        print(a[['Pos','Club']])
    elif usa==3:
        print(a[['Club','Pl',]])
    elif usa==4:
        print(a[['Club','GD']])
    elif usa==5:
        print(a[['Club','Pts']])
        pl.bar(a.Club,a.Pts,color='r'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
       
pl.show()
       
if ch==2:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    usaa =int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if usaa==1:
        print(b[['Pos','Club','Pl','GD','Pts']])
    elif usaa==2:
        print(b[['Pos','Club']])
    elif usaa==3:
        print(b[['Club','Pl',]])
    elif usaa==4:
        print(b[['Club','GD']])
    elif usaa==5:
        print(b[['Club','Pts']])
        pl.bar(b.Club,b.Pts,color='blue'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
pl.show()   
       
           
if ch==3:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    yas =int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if yas==1:
        print(c[['Pos','Club','Pl','GD','Pts']])
    elif yas==2:
        print(c[['Pos','Club']])
    elif yas==3:
        print(c[['Club','Pl',]])
    elif yas==4:
        print(c[['Club','GD']])
    elif yas==5:
        print(c[['Club','Pts']])
        pl.bar(c.Club,c.Pts,color='black'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
       
pl.show()   
    
if ch==4:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    yasa=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  yasa==1:
        print([d['Pos','Club','Pl','GD','Pts']])
    elif  yasa==2:
        print(d[['Pos','Club']])
    elif  yasa==3:
        print(d[['Club','Pl',]])
    elif  yasa==4:
        print(d[['Club','GD']])
    elif  yasa==5:
        print(d[['Club','Pts']])     
        pl.bar(d.Club,d.Pts,color='magenta'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
      
pl.show()   
 
if ch==5:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    qus=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  qus==1:
        print([e['Pos','Club','Pl','GD','Pts']])
    elif  qus==2:
        print(e[['Pos','Club']])
    elif  qus==3:
        print(e[['Club','Pl',]])
    elif  qus==4:
        print(e[['Club','GD']])
    elif  qus==5:
        print(e[['Club','Pts']])   
        pl.bar(e.Club,e.Pts,color='green'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
      
pl.show()   
        
        
if ch==6:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    qusa=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  qusa==1:
        print([f['Pos','Club','Pl','GD','Pts']])
    elif  qusa==2:
        print(f[['Pos','Club']])
    elif  qusa==3:
        print(f[['Club','Pl',]])
    elif  qusa==4:
        print(f[['Club','GD']])
    elif  qusa==5:
        print(f[['Club','Pts']]) 
        pl.bar(f.Club,f.Pts,color='cyan'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
      
pl.show()   
        
        
if ch==7:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    asa=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  asa==1:
        print([g['Pos','Club','Pl','GD','Pts']])
    elif  asa==2:
        print(g[['Pos','Club']])
    elif  asa==3:
        print(g[['Club','Pl',]])
    elif  asa==4:
        print(g[['Club','GD']])
    elif  asa==5:
        print(g[['Club','Pts']])   
        pl.bar(g.Club,g.Pts,color='yellow'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
       
pl.show()   
        
        
if ch==8:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    asaa=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  asaa==1:
        print([h['Pos','Club','Pl','GD','Pts']])
    elif  asaa==2:
        print(h[['Pos','Club']])
    elif  asaa==3:
        print(h[['Club','Pl',]])
    elif  asaa==4:
        print(h[['Club','GD']])
    elif  asaa==5:
        print(h[['Club','Pts']]) 
        pl.bar(h.Club,h.Pts,color='magenta'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
       
pl.show()   
        
        
if ch==9:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    vas=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  vas==1:
        print([i['Pos','Club','Pl','GD','Pts']])
    elif  vas==2:
        print(i[['Pos','Club']])
    elif  vas==3:
        print(i[['Club','Pl',]])
    elif  vas==4:
        print(i[['Club','GD']])
    elif  vas==5:
        print(i[['Club','Pts']]) 
        pl.bar(i.Club,i.Pts,color='red'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
      
pl.show()   
  
        
if ch==10:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    vasa=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  vasa==1:
        print([j['Pos','Club','Pl','GD','Pts']])
    elif  vasa==2:
        print(j[['Pos','Club']])
    elif  vasa==3:
        print(j[['Club','Pl',]])
    elif  vasa==4:
        print(j[['Club','GD']])
    elif  vasa==5:
        print(j[['Club','Pts']]) 
        pl.bar(j.Club,j.Pts,color='black'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
      
pl.show()   
        
        
if ch==11:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    kas=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  kas==1:
        print([k['Pos','Club','Pl','GD','Pts']])
    elif  kas==2:
        print(k[['Pos','Club']])
    elif  kas==3:
        print(k[['Club','Pl',]])
    elif  kas==4:
        print(k[['Club','GD']])
    elif  kas==5:
        print(k[['Club','Pts']]) 
        pl.bar(k.Club,k.Pts,color='cyan'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
     
pl.show()   
        
        
if ch==12:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    kasa=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  kasa==1:
        print([l['Pos','Club','Pl','GD','Pts']])
    elif  kasa==2:
        print(l[['Pos','Club']])
    elif  kasa==3:
        print(l[['Club','Pl',]])
    elif  kasa==4:
        print(l[['Club','GD']])
    elif  kasa==5:
        print(l[['Club','Pts']]) 
        pl.bar(l.Club,l.Pts,color='red'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
     pl.show()
        
if ch==13:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    pas=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  pas==1:
        print([m['Pos','Club','Pl','GD','Pts']])
    elif  pas==2:
        print(m[['Pos','Club']])
    elif  pas==3:
        print(m[['Club','Pl',]])
    elif  pas==4:
        print(m[['Club','GD']])
    elif  pas==5:
        print(m[['Club','Pts']]) 
        pl.bar(m.Club,m.Pts,color='black'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
     pl.show()
        
if ch==14:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    pasa=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  pasa==1:
        print([n['Pos','Club','Pl','GD','Pts']])
    elif  pasa==2:
        print(n[['Pos','Club']])
    elif  pasa==3:
        print(n[['Club','Pl',]])
    elif  pasa==4:
        print(n[['Club','GD']])
    elif  pasa==5:
        print(n[['Club','Pts']]) 
        pl.bar(n.Club,n.Pts,color='cyan'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
     pl.show()
        
if ch==15:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    pasaa=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  pasaa==1:
        print([o['Pos','Club','Pl','GD','Pts']])
    elif  pasaa==2:
        print(o[['Pos','Club']])
    elif  pasaa==3:
        print(o[['Club','Pl',]])
    elif  pasaa==4:
        print(o[['Club','GD']])
    elif  pasaa==5:
        print(o[['Club','Pts']]) 
        pl.bar(o.Club,o.Pts,color='red'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
     pl.show()
  
if ch==16:
    print()
    print()
    print('              ------------------ Select an Option ---------------                            ')
    print('1 - To View Points Table ')
    print('2 - To View Position of each Team')
    print('3 - To View Number of Matches played by each Team')
    print('4 - To View Goal Diffrence of each Team ')
    print('5 - To View Points of each Team')
    jas=int(input('n\n Enter Your Choice:'))
    print("")
    print("")
    if  jas==1:
        print([p['Pos','Club','Pl','GD','Pts']])
    elif  jas==2:
        print(p[['Pos','Club']])
    elif  jas==3:
        print(p[['Club','Pl',]])
    elif  jas==4:
        print(p[['Club','GD']])
    elif  jas==5:
        print(p[['Club','Pts']]) 
        pl.bar(p.Club,p.Pts,color='yellow'),
        pl.xlabel('CLUB_NAME'),\
       pl.ylabel('POINTS'),\
     pl.show()
        
     
if ch==17:
     print()
     print()
     print('              ------------------ Select an Option ---------------                            ')
     print('1 - To View Points Table ')
     print('2 - To View Position of each Team')
     print('3 - To View Number of Matches played by each Team')
     print('4 - To View Goal Diffrence of each Team ')
     print('5 - To View Points of each Team')
     jasa=int(input('n\n Enter Your Choice:'))
     print("")
     print("")
     if  jasa==1:
         print([q['Pos','Club','Pl','GD','Pts']])
     elif  jasa==2:
         print(q[['Pos','Club']])
     elif  jasa==3:
         print(q[['Club','Pl',]])
     elif  jasa==4:
         print(q[['Club','GD']])
     elif  jasa==5:
         print(q[['Club','Pts']]) 
         pl.bar(q.Club,q.Pts,color='black'),
         pl.xlabel('CLUB_NAME'),\
        pl.ylabel('POINTS'),\
      pl.show()       
         
if ch==18:
      print()
      print()
      print('              ------------------ Select an Option ---------------                            ')
      print('1 - To View Points Table ')
      print('2 - To View Position of each Team')
      print('3 - To View Number of Matches played by each Team')
      print('4 - To View Goal Diffrence of each Team ')
      print('5 - To View Points of each Team')
      las=int(input('n\n Enter Your Choice:'))
      print("")
      print("")
      if  las==1:
          print(r[['Pos','Club','Pl','GD','Pts']])
      elif  las==2:
          print(r[['Pos','Club']])
      elif  las==3:
          print(r[['Club','Pl',]])
      elif  las==4:
          print(r[['Club','GD']])
      elif  las==5:
          print(r[['Club','Pts']])      
          pl.bar(r.Club,r.Pts,color='cyan'),
          pl.xlabel('CLUB_NAME'),\
         pl.ylabel('POINTS'),\
       pl.show()
          
if ch==19:
      print()
      print()
      print('              ------------------ Select an Option ---------------                            ')
      print('1 - To View Points Table ')
      print('2 - To View Position of each Team')
      print('3 - To View Number of Matches played by each Team')
      print('4 - To View Goal Diffrence of each Team ')
      print('5 - To View Points of each Team')
      lasa=int(input('n\n Enter Your Choice:'))
      print("")
      print("")
      if  lasa==1:
          print(s[['Pos','Club','Pl','GD','Pts']])
      elif  lasa==2:
          print(s[['Pos','Club']])
      elif  lasa==3:
          print(s[['Club','Pl',]])
      elif  lasa==4:
          print(s[['Club','GD']])
      elif  lasa==5:
          print(s[['Club','Pts']]) 
          pl.bar(s.Club,s.Pts,color='red'),
          pl.xlabel('CLUB_NAME'),\
         pl.ylabel('POINTS'),\
       pl.show()
          
if ch==20:
      print()
      print()
      print('              ------------------ Select an Option ---------------                            ')
      print('1 - To View Points Table ')
      print('2 - To View Position of each Team')
      print('3 - To View Number of Matches played by each Team')
      print('4 - To View Goal Diffrence of each Team ')
      print('5 - To View Points of each Team')
      was=int(input('n\n Enter Your Choice:'))
      print("")
      print("")
      if  was==1:
          print(t[['Pos','Club','Pl','GD','Pts']])
      elif  was==2:
          print(t[['Pos','Club']])
      elif  was==3:
          print(t[['Club','Pl',]])
      elif  was==4:
          print(t[['Club','GD']])
      elif  was==5:
          print(t[['Club','Pts']]) 
          pl.bar(t.Club,t.Pts,color='yellow'),
          pl.xlabel('CLUB_NAME'),\
         pl.ylabel('POINTS'),\
       pl.show()
          
if ch==21:
      print()
      print()
      print('              ------------------ Select an Option ---------------                            ')
      print('1 - To View Points Table ')
      print('2 - To View Position of each Team')
      print('3 - To View Number of Matches played by each Team')
      print('4 - To View Goal Diffrence of each Team ')
      print('5 - To View Points of each Team')
      wasa=int(input('n\n Enter Your Choice:'))
      print("")
      print("")
      if  wasa==1:
          print(u[['Pos','Club','Pl','GD','Pts']])
      elif  wasa==2:
          print(u[['Pos','Club']])
      elif  wasa==3:
          print(u[['Club','Pl',]])
      elif  wasa==4:
          print(u[['Club','GD']])
      elif  wasa==5:
          print(u[['Club','Pts']]) 
          pl.bar(u.Club,u.Pts,color='magenta'),
          pl.xlabel('CLUB_NAME'),\
         pl.ylabel('POINTS'),\
       pl.show()
          
if ch==22:
         print()
         print()
         print('              ------------------ Select an Option ---------------                            ')
         print('1 - To View Points Table ')
         print('2 - To View Position of each Team')
         print('3 - To View Number of Matches played by each Team')
         print('4 - To View Goal Diffrence of each Team ')
         print('5 - To View Points of each Team')
         esa=int(input('n\n Enter Your Choice:'))
         print("")
         print("")
         if  esa==1:
             print(v[['Pos','Club','Pl','GD','Pts']])
         elif  esa==2:
             print(v[['Pos','Club']])
         elif  esa==3:
             print(v[['Club','Pl',]])
         elif  esa==4:
             print(v[['Club','GD']])
         elif  esa==5:
             print(v[['Club','Pts']])       
             pl.bar(v.Club,v.Pts,color='red'),
             pl.xlabel('CLUB_NAME'),\
            pl.ylabel('POINTS'),\
          pl.show()
             
if ch==23:
              print()
              print()
              print('              ------------------ Select an Option ---------------                            ')
              print('1 - To View Points Table ')
              print('2 - To View Position of each Team')
              print('3 - To View Number of Matches played by each Team')
              print('4 - To View Goal Diffrence of each Team ')
              print('5 - To View Points of each Team')
              esaa=int(input('n\n Enter Your Choice:'))
              print("")
              print("")
              if  esaa==1:
                  print(w[['Pos','Club','Pl','GD','Pts']])
              elif  esaa==2:
                  print(w[['Pos','Club']])
              elif  esaa==3:
                  print(w[['Club','Pl',]])
              elif  esaa==4:
                  print(w[['Club','GD']])
              elif  esaa==5:
                  print(w[['Club','Pts']])      
                  pl.bar(w.Club,w.Pts,color='black'),
                  pl.xlabel('CLUB_NAME'),\
                 pl.ylabel('POINTS'),\
               pl.show()
              elif ch==25:
               print("THANK YOU FOR YOUR TIME:)")
        
              else:
                 print("THANK YOU FOR YOUR TIME :)")
        

 
