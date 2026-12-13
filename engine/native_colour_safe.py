#!/usr/bin/env python3
"""Native 1080p/30fps renderer. Private local outputs; no audio or uploads.

Example:
 python3 native_colour_safe.py --stage /path/to/stage --scene Q1 --output /path/Q1.mp4
 python3 native_colour_safe.py --stage /path/to/stage --scene Q1 --frames 90 --output /path/proof.mp4

The stage and source assets are read-only. Converts the FINAL opaque screenshot
from full-range sRGB code values to limited-range BT.709 YCbCr. No hue adjustment,
no transfer/gamma conversion, and no colour tags on transparent component layers.
The output transfer tag is therefore IEC 61966-2-1 (sRGB), not a false BT.709
transfer claim. BT.709 matrix and primaries are still correct. A destination
requiring BT.709 transfer must perform a real transfer conversion separately.
"""
from pathlib import Path
import argparse, json, subprocess as sp, hashlib, io
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ENCODE_FILTER='scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,setsar=1,format=yuv420p'
DECODE_FILTER='scale=in_range=tv:out_range=full:in_color_matrix=bt709:flags=accurate_rnd+full_chroma_int'

def load(stage,p):return json.loads((stage/p).read_text())
def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--stage',type=Path,required=True);ap.add_argument('--scene',required=True)
 ap.add_argument('--output',type=Path,required=True);ap.add_argument('--frames',type=int)
 ap.add_argument('--start',type=float,default=0);ap.add_argument('--crf',type=int,default=16)
 args=ap.parse_args();S=args.stage.resolve();out=args.output.resolve()
 if S==out or S in out.parents:raise SystemExit('Output must not be inside read-only source stage')
 out.parent.mkdir(parents=True,exist_ok=True);qa=out.parent/(out.stem+'_qa');qa.mkdir(exist_ok=True)
 rows={r['id']:r for r in load(S,'short17/source/scenes.json')}
 times={r['id']:r for r in load(S,'lesson_audio/timeline_portable.json')}
 words=load(S,'short18/source/words_v18.json')
 n=args.frames or (times[args.scene]['frames']-round(args.start*30))
 if n<=0:raise SystemExit('No frames requested')
 inputs=list((S/'short17/web').glob('*'))+list((S/'short17/assets').glob('kayla22_*.png'))
 hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs if p.is_file()}
 cmd=['ffmpeg','-nostdin','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','png','-i','pipe:0','-an','-vf',ENCODE_FILTER,'-c:v','libx264','-threads','2','-preset','fast','-crf',str(args.crf),'-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-movflags','+faststart',str(out)]
 picks=sorted({0,min(n-1,17),min(n-1,60),n-1});errors=[];states=[]
 with sync_playwright() as pl:
  b=pl.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files','--force-color-profile=srgb','--hide-scrollbars'])
  pg=b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=1)
  pg.on('pageerror',lambda e:errors.append(str(e)))
  pg.goto((S/'short17/web/stage.html').as_uri())
  pg.evaluate('([r,t,w])=>{window.ROWS=r;window.TIMES=t;window.WORDS=w}',[rows,times,words])
  proc=sp.Popen(cmd,stdin=sp.PIPE)
  try:
   for fi in range(n):
    # draw() retains only current scene styles; wait for font/image completion.
    # Capture each rendered frame, not an innerHTML-keyed cache. CSS, images and
    # compositor state can change without changing that string.
    pg.evaluate('([sid,t])=>draw(sid,t)',[args.scene,args.start+fi/30])
    pg.evaluate('()=>Promise.all([...document.images].map(e=>e.decode()))')
    png=pg.screenshot(type='png')
    if fi in picks:
     (qa/f'{fi:04d}_native.png').write_bytes(png)
     states.append({'frame':fi,'native_seconds':args.start+fi/30,'avatar':pg.evaluate('''()=>{let e=document.querySelector('.qg-kayla,.intro13-kayla');return e?{src:e.getAttribute('src'),mouth:e.dataset.mouth,filter:getComputedStyle(e).filter,opacity:getComputedStyle(e).opacity}:null}''')})
    proc.stdin.write(png)
    if fi%30==0:print('render',fi,n,flush=True)
   proc.stdin.close()
   if proc.wait()!=0:raise RuntimeError('FFmpeg failed')
  except BaseException:
   if proc.poll() is None:proc.kill();proc.wait()
   raise
  finally:b.close()
 if errors:raise RuntimeError(errors)
 checks=[]
 for fi in picks:
  dest=qa/f'{fi:04d}_decoded.png'
  sp.run(['ffmpeg','-nostdin','-y','-v','error','-i',str(out),'-vf',f'select=eq(n\\,{fi}),'+DECODE_FILTER,'-frames:v','1',str(dest)],check=True)
  a=np.array(Image.open(qa/f'{fi:04d}_native.png').convert('RGB')).astype(float)
  c=np.array(Image.open(dest).convert('RGB')).astype(float);d=c-a
  # Lossy 4:2:0 causes expected errors at thin coloured edges. Global MAE,
  # opaque colour interiors and flat-paper swatches are useful; max pixel error
  # is not a valid colour-fidelity gate for subsampled edges.
  checks.append({'frame':fi,'full_mae':float(abs(d).mean()),'avatar_mae':float(abs(d[636:1080,1316:1868]).mean()),'mean_shift':d.mean((0,1)).tolist(),'paper_median_shift':np.median(d[110:160,100:200],axis=(0,1)).tolist(),'pass':bool(abs(d).mean()<2 and abs(d[636:1080,1316:1868]).mean()<4.5)})
 unchanged=hashes=={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in hashes}
 probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(out)]))
 report={'private':True,'published':False,'scene':args.scene,'frame_count':n,'start':args.start,'encode_filter':ENCODE_FILTER,'decode_filter':DECODE_FILTER,'source_unchanged':unchanged,'source_hashes':hashes,'sample_states':states,'colour_checks':checks,'probe':probe,'pass':unchanged and all(c['pass'] for c in checks)}
 (qa/'qa.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'output':str(out),'pass':report['pass'],'checks':checks},indent=2),flush=True)
 if not report['pass']:raise SystemExit(1)
if __name__=='__main__':main()
