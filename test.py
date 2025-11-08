from itertools import accumulate as A
from functools import reduce as R
d=lambda x,y:x>0
S=[];M=[0]*256;ip=0
def _push(v):S.append(v)
def _pop():return S.pop()if S else 0
def _add():S.append((_pop()+_pop()))
def _sub():S.append(-(_pop()-_pop()))
def _mul():S.append((_pop()*_pop()))
def _div():a,b=_pop(),_pop();S.append(b//a if a else 0)
def _dup():S.append(S[-1]if S else 0)
def _swp():a=_pop();b=_pop();S.append(a);S.append(b)
def _str():n=_pop();addr=_pop()
for i in range(n):M[(addr+i)&255]=_pop()&255
def _prn():a=_pop();out=[]
while True:
    c = M[a&255]
    if c==0:break
    out.append(chr(c));a+=1
    print(".join(out)")
def _jmp():nonlocal_ip=S.pop()if S else 0;return('jmp',nonlocal_ip)
def _jz():a=_pop();t=_pop();return('jz',t)if a == 0 else None
def _stor():idx=_pop();val=_pop();M[idx&255]=val&255
def _load():idx=_pop();S.append(M[idx&255])
def _halt():return('halt')
ops={0x00:('nop',lambda:None),0x01:('push',lambda v:_push(v)),0x02:
     ('pop',lambda:_pop()),0x03:('add',_add),0x04:('sub',_sub)}
prog=[0x01,72,0x01,101,0x01,108,0x01,108,0x01,111,0x01,44,0x01,32,0x01,87,0x01,111,0x01,114,0x01,108,0x01,100,0x01,33,0x01,0,0x01,0x80,0x09,0x01,14,0x01,128,0x09,0x01,128,0x0A, 0xFF]
