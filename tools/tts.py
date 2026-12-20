import sys, os, subprocess, json, wave
S="/tmp/claude-0/s/052824217048/scratchpad"
sys.argv=['x',S+'/datadump']; os.makedirs(S+'/datadump',exist_ok=True)
exec(open(S+'/gen.py').read())
VO=S+'/voices/'
CFG={('DE','LUMI'):('de-eva_k-x-low',1.18,1.05),('DE','BOBO'):('de-thorsten-low',0.90,1.1),('DE','NARRATOR'):('de-thorsten-low',1.0,1.15),
     ('EN','LUMI'):('en-us-amy-low',1.15,1.05),('EN','BOBO'):('en-us-lessac-low',0.88,1.1),('EN','NARRATOR'):('en-us-lessac-low',1.0,1.15)}
meta={}
for v in V:
  for L,i in (("DE",3),("EN",4)):
    d=f"{S}/work/{v['id']}/{L}"; os.makedirs(d,exist_ok=True)
    for n,s in enumerate(v['seg'],1):
      model,pitch,ls=CFG[(L,s[2])]
      raw=f"{d}/{n:02d}_raw.wav"; out=f"{d}/{n:02d}.wav"
      txt=s[i].replace("–",",")
      subprocess.run([sys.executable,'-m','piper','-m',VO+model+'.onnx','--length_scale',str(ls),'-f',raw],input=txt.encode(),check=True,capture_output=True)
      sr=json.load(open(VO+model+'.onnx.json'))['audio']['sample_rate']
      af=f"asetrate={int(sr*pitch)},aresample=44100,atempo={1/pitch:.4f},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-1.5"
      subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af',af,'-ac','1','-ar','44100',out],check=True)
      with wave.open(out) as w: meta[f"{v['id']}/{L}/{n:02d}"]=w.getnframes()/w.getframerate()
  print(v['id'],flush=True)
json.dump(meta,open(S+'/work/durations.json','w'),indent=1)
