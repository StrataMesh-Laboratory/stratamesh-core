#!/usr/bin/env python3
"""Original deterministic cinematic sound design for Spencer-Morais Node.
No samples, speech, pre-existing music or third-party assets. 10 seconds, stereo 48 kHz.
"""
import numpy as np
from scipy import signal
from scipy.io import wavfile
from pathlib import Path
SR=48000; D=10; N=SR*D;t=np.arange(N)/SR
rng=np.random.default_rng(26_12_29);mix=np.zeros((N,2),dtype=np.float64)
def smooth(a,b):
 x=np.clip((t-a)/(b-a),0,1);return x*x*(3-2*x)
def fade(a,b,c,d):return smooth(a,b)*(1-smooth(c,d))
def stereo(x,pan=0):
 g=np.array([np.sqrt((1-pan)/2),np.sqrt((1+pan)/2)]);return x[:,None]*g
def noise(lo,hi):
 sos=signal.butter(4,[lo,hi],fs=SR,btype='bandpass',output='sos')
 z=signal.sosfilt(sos,rng.normal(size=N));return z/(np.std(z)+1e-12)
def wave(start,dur,fun,pan=0):
 i=int(start*SR);n=min(int(dur*SR),N-i);u=np.arange(n)/SR;mix[i:i+n]+=stereo(fun(u,dur),pan)
def env(u,dur,atk=.035,dec=.25):return np.minimum(u/atk,1)*np.exp(-u/dec)*(1-np.clip((u-dur+.03)/.03,0,1))
# graphite chamber: low inertial vibration, air and subtle stereo field
bed=fade(0,.7,8.75,10)
for f,amp,phase in [(37.2,.055,.1),(53.1,.035,1.9),(79.8,.019,.7),(119.7,.012,2.1)]:
 mix+=stereo(np.sin(2*np.pi*f*t+.22*np.sin(2*np.pi*.17*t+phase))*amp*bed)
mix+=stereo(noise(95,420)*.011*bed,-.12)
mix+=stereo(noise(1100,4500)*.0042*fade(.15,1.0,8.9,10),.28)
# first appearance: non-tonal metal/air accent and a restrained transient
wave(.48,1.35,lambda u,d: .10*np.sin(2*np.pi*(79*u+30*(1-np.exp(-6*u))))*env(u,d,.07,.27),-.1)
# graph expansion: short inharmonic transients, intentionally not a melody
for i,(at,pan) in enumerate([(2.20,-.35),(2.48,.3),(3.18,-.2),(3.66,.35),(4.36,-.30),(4.86,.22),(5.48,-.18),(6.16,.19)]):
 f=480+(i*137)%330
 wave(at,.36,lambda u,d,f=f:.033*(np.sin(2*np.pi*f*u)+.37*np.sin(2*np.pi*(f*1.72)*u)+.17*np.sin(2*np.pi*(f*2.39)*u))*env(u,d,.008,.075),pan)
# two broad controlled sweeps to transition from the chamber to network and horizon
for a,b,c,d,lo,hi,pan in [(1.75,2.20,3.0,3.8,280,2800,-.18),(5.5,5.85,7.3,8.15,220,3500,.16)]:
 mix+=stereo(noise(lo,hi)*.019*fade(a,b,c,d),pan)
# final title resolves with a glassy, inharmonic shimmer, not a quoted tune
for f,a in [(177.3,.04),(283.7,.028),(419.6,.019),(738.1,.009),(1191.3,.007)]:
 wave(7.5,2.45,lambda u,d,f=f,a=a:a*np.sin(2*np.pi*f*u+.14*np.sin(2*np.pi*.8*u))*env(u,d,.21,.65),0)
wave(7.45,1.6,lambda u,d:.095*np.sin(2*np.pi*(52*u+13*(1-np.exp(-7*u))))*env(u,d,.05,.31),0)
# subtle room reflection, no sampled impulse
dry=mix.copy()
for delay,gain in [(0.037,.13),(.082,.08),(.153,.04)]:
 i=int(delay*SR);mix[i:]+=gain*dry[:-i,::-1]
mix*=fade(0,.06,9.2,10)[:,None]
# fixed peak headroom, avoiding loud autoplay or aggressive compression
peak=np.max(np.abs(mix));mix*=.50/max(peak,1e-12)
p=Path(__file__).with_name('node-intro-original-sound.wav');wavfile.write(p,SR,np.int16(np.clip(mix,-1,1)*32767))
print(p.name, 'frames',len(mix),'peak dBFS',round(20*np.log10(np.max(np.abs(mix))),2),'RMS dBFS',round(20*np.log10(np.sqrt(np.mean(mix**2))),2))
