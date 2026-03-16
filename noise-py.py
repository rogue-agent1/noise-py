#!/usr/bin/env python3
"""Noise generators: Perlin, value noise, white noise."""
import sys,math,random

def _fade(t):return t*t*t*(t*(t*6-15)+10)
def _lerp(a,b,t):return a+t*(b-a)

class PerlinNoise:
    def __init__(self,seed=42):
        rng=random.Random(seed);self.p=list(range(256));rng.shuffle(self.p);self.p*=2
    def noise(self,x,y=0):
        X,Y=int(x)&255,int(y)&255;x-=int(x);y-=int(y)
        u,v=_fade(x),_fade(y)
        def grad(h,x,y):
            h&=3
            if h==0:return x+y
            if h==1:return-x+y
            if h==2:return x-y
            return-x-y
        A=self.p[X]+Y;B=self.p[X+1]+Y
        return _lerp(_lerp(grad(self.p[A],x,y),grad(self.p[B],x-1,y),u),
                     _lerp(grad(self.p[A+1],x,y-1),grad(self.p[B+1],x-1,y-1),u),v)

def octave_noise(noise_fn,x,y,octaves=4,persistence=0.5):
    total=0;amplitude=1;frequency=1;max_val=0
    for _ in range(octaves):
        total+=noise_fn(x*frequency,y*frequency)*amplitude
        max_val+=amplitude;amplitude*=persistence;frequency*=2
    return total/max_val

def main():
    if len(sys.argv)>1 and sys.argv[1]=="--test":
        pn=PerlinNoise(42)
        v=pn.noise(0.5,0.5)
        assert-1<=v<=1,f"Out of range: {v}"
        assert pn.noise(0.5,0.5)==v  # deterministic
        assert pn.noise(0.5,0.5)!=pn.noise(1.5,1.5)  # varies
        # Octave noise
        o=octave_noise(pn.noise,0.5,0.5,4)
        assert-1<=o<=1
        # Different seeds = different noise
        pn2=PerlinNoise(99)
        # different seeds produce different permutation tables
assert pn.p[:10]!=pn2.p[:10]
        print("All tests passed!")
    else:
        pn=PerlinNoise()
        for y in range(10):
            row=''.join('█' if pn.noise(x*0.1,y*0.1)>0 else ' ' for x in range(40))
            print(row)
if __name__=="__main__":main()
