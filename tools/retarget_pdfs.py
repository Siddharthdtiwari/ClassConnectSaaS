# -*- coding: utf-8 -*-
"""Points every published PDF at the current domain and phone number.
Run from the repo root AFTER build_12th.py / build_stream.py, because those copy PDFs from D:/Tuition (old text) into ebook/.
Safe to run repeatedly: it only edits text and QR codes that still show the old domain/number, and leaves Tuition Hub's own contact line and QR alone.
usage: py -I -X utf8 tools/retarget_pdfs.py   (add --dry to preview)"""
import pymupdf, glob, re, os, sys, shutil, io, cv2, numpy as np, segno
det=cv2.QRCodeDetector()
OLD_URL='https://classconnects.vercel.app'; NEW_URL='https://classconnect.madebygrads.me'
OLD_D='classconnects.vercel.app'; NEW_D='classconnect.madebygrads.me'; OLD_P='8451826909'; NEW_P='9324633166'
dry='--dry' in sys.argv
helv=pymupdf.Font('helv'); cour=pymupdf.Font('cour')
def newtext(t):
    if 'tuitionhub' in t.lower() and OLD_D not in t: return None
    r=t.replace(OLD_D,NEW_D)
    if '9967466955' not in t: r=r.replace(OLD_P,NEW_P)       # Tuition Hub's own contact line keeps its number
    return r if r!=t else None
def clean(t): return t.replace('\xa0',' ').replace('\u2219','\u00b7')
total=0; files=0
for f in sorted(glob.glob('ebook/**/*.pdf',recursive=True)):
    doc=pymupdf.open(f); edits=0
    n=len(doc); cand=set(list(range(min(4,n)))+list(range(max(0,n-4),n)))
    for pno,pg in enumerate(doc):
        W=pg.rect.width; jobs=[]; qrs=[]
        if pno in cand:
            px_=pg.get_pixmap(dpi=200); a=np.frombuffer(px_.samples,dtype=np.uint8).reshape(px_.height,px_.width,px_.n)[:,:,:3]
            ok,infos,pts,_=det.detectAndDecodeMulti(cv2.cvtColor(a,cv2.COLOR_RGB2BGR))
            if ok:
                for t,pt in zip(infos,pts):
                    if t==OLD_URL:
                        xs=[p[0]*72/200 for p in pt]; ys=[p[1]*72/200 for p in pt]
                        r=pymupdf.Rect(min(xs),min(ys),max(xs),max(ys))
                        crop=a[int(r.y0*200/72):int(r.y1*200/72),int(r.x0*200/72):int(r.x1*200/72)].reshape(-1,3)
                        dark=tuple(int(v) for v in crop[crop.sum(axis=1).argmin()])
                        qrs.append((r,dark))
        for b in pg.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    nt=newtext(s['text'])
                    if nt is not None: jobs.append((s,clean(nt)))
        if not jobs and not qrs: continue
        pix=pg.get_pixmap(dpi=72,alpha=False)
        for s,nt in jobs:
            x0,y0,x1,y1=s['bbox']; r=pymupdf.Rect(x0-.6,y0-.4,x1+.6,y1+.4)
            px=max(0,int(x0-2)); py_=min(pix.height-1,int((y0+y1)/2))
            fill=tuple(c/255 for c in pix.pixel(px,py_)[:3])
            pg.add_redact_annot(r,fill=fill)
        for r,dark in qrs:
            pg.add_redact_annot(r+(-0.8,-0.8,0.8,0.8),fill=(1,1,1))
        pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED if qrs else pymupdf.PDF_REDACT_LINE_ART_NONE)
        for r,dark in qrs:
            buf=io.BytesIO(); segno.make(NEW_URL,error='m',micro=False).save(buf,kind='png',scale=12,border=0,dark='#%02x%02x%02x'%dark,light='#ffffff'); 
            pg.insert_image(r,stream=buf.getvalue(),keep_proportion=False); edits+=1
        for s,nt in jobs:
            x0,y0,x1,y1=s['bbox']; size=s['size']; col=s['color']; rgb=((col>>16)&255,(col>>8)&255,col&255); rgb=tuple(c/255 for c in rgb)
            fn='cour' if 'mono' in s['font'].lower() else 'helv'; font=cour if fn=='cour' else helv
            w=font.text_length(nt,fontsize=size)
            ow=x1-x0
            if w>ow*1.02:   # new text is wider than the original font allowed: keep it inside the page margin
                room=(W-43-x0) if x1<=W*0.85 and abs((x0+x1)/2-W/2)>=8 else None
                if room is not None and w>room: size=size*room/w; w=font.text_length(nt,fontsize=size)
            if abs((x0+x1)/2-W/2)<8: x=W/2-w/2
            elif x1>W*0.85: x=x1-w
            else: x=x0
            base=y1-(y1-y0)*0.22
            pg.insert_text((x,base),nt,fontname=fn,fontsize=size,color=rgb)
            edits+=1
    if edits:
        files+=1; total+=edits
        if not dry:
            tmp=f+'.tmp'; doc.save(tmp,garbage=3,deflate=True); doc.close(); os.replace(tmp,f)
    print(f'{os.path.relpath(f,"ebook")}: {edits} edits')
print('files',files,'edits',total)
