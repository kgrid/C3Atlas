"""Reproduce the constructed contrasts in §§64–82. No network or third-party packages."""
from math import isclose
assert [100000*q-c for q,c in [(4.2,20000),(4.28,25000)]]==[400000,403000]
assert round((65-225*.10/.90)/902,4)==.0443
def evpi(x,y):return (max(x,100)+max(y,100))/2-max(100,(x+y)/2)
assert (evpi(140,40),evpi(95,40))==(20,0)
penalty=dict(zip('ABCDE',[12,7,4,4,9]))
assert [x for x,v in penalty.items() if v<=8]==list('BCD')
assert [x for x,v in penalty.items() if v==min(penalty.values())]==list('CD')
assert round(100*(104000-100000)/104000,2)==3.85
pts=dict(zip('ABCDE',[(2,40),(4,30),(6,20),(7,35),(8,15)]))
assert [k for k,(x,y) in pts.items() if not any(a<=x and b<=y and (a,b)!=(x,y) for a,b in pts.values())]==list('ABCE')
def quality(h,w):return 90*.30+80*.25+h*(.20-w)+90*(.15+w)+60*.10
assert (quality(40,0),quality(80,0),quality(40,.1))==(74.5,82.5,79.5)
assert sum([3,4,5,3,4])-12==7
for h,d,b,n,v in [(30,0,70,900,3.23),(50,20,50,880,5.38),(100,70,0,830,10.75)]:
 assert h+b==100 and d+b==70 and h+n==930 and round(100*h/(h+n),2)==v
assert (6+5+5.5-3-3.5-4)/3==2
assert [x-y for x,y in zip([12,11,9,7,5],[3,4,5,7,9])]==[9,7,4,0,-4]
assert sum([2,2,1,2,1,1,2,1,0])==12
assert isclose(sum((p-y)**2 for p,y in zip([.9,.6,.3,.2],[1,1,0,0]))/4,.075)
print('Numerical examples checked')
