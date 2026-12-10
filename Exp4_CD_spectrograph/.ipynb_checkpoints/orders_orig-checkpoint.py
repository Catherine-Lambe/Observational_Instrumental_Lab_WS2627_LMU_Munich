#!/Users/arri/miniconda3/bin/python

import numpy             as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10,8),facecolor='w',dpi=100)
ax.axis('off')
ax.axis('equal')

# pro orders, lam1, lam2, ps=ps


# use lam1=3500 and lam2=8500
lam1 = 4000 # A
lam2 = 7000
lam3 = 5550

#lam1 = 4102 # Hgamma
#lam2 = 5563 # Halpha
#lam3 = 4340 # Hbeta

# order overlap with for a grating with 400 lines/mm
# g = 1e7/400. # A  400 lines/mm
g = 16000. # CD
g = 8000. # CD

#delta = 15./180.*np.pi
#delta = 68./180.*np.pi
delta = 19.18/180.*np.pi
#delta = 45./180.*np.pi

sind = np.sin(delta)


a1m = np.zeros(7) 
a2m = np.zeros(7) 
a3m = np.zeros(7) 


for m in range(-3,3+1) :

  arg = -m*lam1/g-sind
  if arg < -1 :
    a1 = -np.pi/2
  elif arg > 1 :
    a1 = np.pi/2
  else :
    a1 = np.arcsin(arg)
      
  arg = -m*lam2/g-sind
  if arg < -1 :
    a2 = -np.pi/2
  elif arg > 1 :
    a2 = np.pi/2
  else :
    a2 = np.arcsin(arg)

  arg = -m*lam3/g-sind
  if arg < -1 :
    a3 = -np.pi/2
  elif arg > 1 :
    a3 = np.pi/2
  else :
    a3 = np.arcsin(arg)

  if m<0  : mm = 7+m
  if m>0  : mm = 7-m
  if m==0 : mm = 0

  # print(m,a1,a2)

  a1m[m+3] = a1/np.pi*180.
  a2m[m+3] = a2/np.pi*180.
  a3m[m+3] = a3/np.pi*180.

  


for m in [-3,-2,-1,1,2,3] :

  if abs(m)==3 : r1 = 0.8
  if abs(m)==2 : r1 = 1.
  if abs(m)==1 : r1 = 1.2

  a1  = a1m[m+3]
  a2  = a2m[m+3]
  a3  = a3m[m+3]
  phi = np.linspace(a1,a2,101) 
  phi1 = np.linspace(a2,a1,101) 
  xx  = r1*np.sin(phi*np.pi/180.)
  yy  = r1*np.cos(phi*np.pi/180.)
  r1  = r1+0.05
  xx1 = r1*np.sin(phi1*np.pi/180.)
  yy1 = r1*np.cos(phi1*np.pi/180.)
  
  # print(m,xx[0],yy[0],xx[100],yy[100])
  
  ax.plot([r1*np.sin(a1*np.pi/180.),0],[r1*np.cos(a1*np.pi/180.),0],lw=1,zorder=1,ls='--',c='b')
  ax.plot([r1*np.sin(a2*np.pi/180.),0],[r1*np.cos(a2*np.pi/180.),0],lw=1,zorder=1,ls='--',c='r')
  ax.plot([r1*np.sin(a3*np.pi/180.),0],[r1*np.cos(a3*np.pi/180.),0],lw=1,zorder=1,ls='--',c='g')

  ax.plot(xx ,yy ,lw=1,c='green',zorder=1)
  ax.plot(xx1,yy1,lw=1,c='green',zorder=1)

  ax.fill(np.concatenate((xx,xx1)),np.concatenate((yy,yy1)),color='lightgreen',zorder=0)

  # overlap:
  # if m==-1 or m==1 :
  # 
  #    a1 = a1m[m+3]
  #    if m==-1 : a2 = a1m[m+2]
  #    if m== 1 : a2 = a1m[m+4]
  #    
  #    phi  = np.linspace(a1,a2,101) 
  #    phi1 = np.linspace(a2,a1,101) 
  #    r1 = 1.2
  #    x  = r1*np.sin(phi*np.pi/180.)
  #    y  = r1*np.cos(phi*np.pi/180.)
  #    r1 = r1+0.05
  #    x1 = r1*np.sin(phi1*np.pi/180.)
  #    y1 = r1*np.cos(phi1*np.pi/180.)
  #    
  #    ax.plot(x ,y ,lw=1,c='k')
  #    ax.plot(x1,y1,lw=1,c='k')
  #    ax.fill(np.concatenate((x,x1)),np.concatenate((y,y1)),color='grey',zorder=0)


rx_in  = 1.5*np.cos(-delta+np.pi/2.)
ry_in  = 1.5*np.sin(-delta+np.pi/2.)
rx_out = 1.5*np.cos(delta+np.pi/2.)
ry_out = 1.5*np.sin(delta+np.pi/2.)
     
ax.arrow(rx_in,ry_in,-rx_in,-ry_in,lw=1,color='c',zorder=2,width=0.001,head_width=0.05,length_includes_head=True) 
ax.arrow(0,0,rx_out,ry_out,        lw=1,color='c',zorder=2,width=0.001,head_width=0.05,length_includes_head=True) 
  
ax.plot([0,0],[0,1.5],   lw=1,c='k',zorder=0) 
ax.plot([1.2,-1.2],[0,0],lw=1,c='k',zorder=0)

plt.savefig("orders_python.pdf")
plt.show()
