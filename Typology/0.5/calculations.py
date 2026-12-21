"""Reproduce the rounded examples with Python 3, no additional packages."""
from math import exp,sqrt
from itertools import product
def mul(a,b):
 return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def transition(first=False):
 p=[[0,.75054,0,.24946],[.37030,0,.56356,.06614],[0,.29884,0,.70116],[0,0,0,1]]
 # Approximate exp(10Q) by repeated squaring of I + (10 / 2**30) Q
 a=[[int(i==j)+10/2**30*(p[i][j]-int(i==j))/t for j in range(4)] for i,t in enumerate([5.869552,1.644897,2.287819,1])]
 if first:a[2]=[0,0,1,0]
 for _ in range(30):a=mul(a,a)
 return a[0]
v=transition()
print('endpoint',v,'ever severe',transition(True)[2],'continuous',exp(-10/5.869552),'return',v[0]-exp(-10/5.869552))
print('mean accumulated',5.869552/(1-.75054*.37030/(1-.56356*.29884)))
for n in (1000,100000):print('MCSE',n,sqrt(.8*.2/n))
for paths in [('AAA','ABB','BAB','BBA'),('AAB','ABA','BAA','BBB')]:
 for i in [0,1]:assert sorted(x[i:i+2] for x in paths)==['AA','AB','BA','BB']
runs=[[9,2,1],[1,9,2],[2,1,9]]
print('peaks',sum(map(max,runs))/3,max(sum(x)/3 for x in zip(*runs)),max(sorted(x)[1] for x in zip(*runs)))
