#!/usr/bin/env python3
"""Remove two static inner-track rectangular rails from the v0.3.20 S3O. No texture or gameplay changes."""
import argparse, collections, hashlib, io, json, struct, zipfile
from pathlib import Path
import numpy as np
from PIL import Image
MODEL='objects3d/fruit_redoubt.s3o'
def read(path):
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None
  return {n:z.read(n) for n in z.namelist()}
def get(b,o):return struct.unpack_from('<i',b,o)[0]
def name(b,o):return bytes(b[o:b.index(0,o)]).decode()
def pieces(b,o=None):
 if o is None:o=get(b,36)
 yield o
 for j in range(get(b,o+4)):yield from pieces(b,get(b,get(b,o+8)+4*j))
def verts(b,o):return np.frombuffer(b,dtype='<f4',count=get(b,o+12)*8,offset=get(b,o+16)).reshape(-1,8)
def components(v):
 t=v[:,:3].reshape(-1,3,3);p=list(range(len(t)));seen={}
 def root(i):
  while p[i]!=i:p[i]=p[p[i]];i=p[i]
  return i
 for i,tri in enumerate(t):
  for k in map(tuple,np.round(tri,4)):
   if k in seen:p[root(i)]=root(seen[k])
   else:seen[k]=i
 d=collections.defaultdict(list)
 for i in range(len(t)):d[root(i)].append(i)
 return list(d.values())
def patch(old):
 o=get(old,36);assert name(old,get(old,o))=='base'
 v=verts(old,o);n=len(v);assert n==11688 and get(old,o+24)==0 and get(old,o+28)==n
 assert np.array_equal(np.frombuffer(old,dtype='<i4',count=n,offset=get(old,o+32)),np.arange(n))
 tri=v.reshape(-1,3,8);keep=np.ones(len(tri),bool);removed=[]
 for group in components(v):
  pts=tri[group,:,:3].reshape(-1,3);lo=pts.min(0);hi=pts.max(0)
  if len(group)==12 and np.allclose([lo[1],hi[1],lo[2],hi[2]],[.6,23.64,-53.52,53.52],atol=.002) and (np.allclose([lo[0],hi[0]],[30.72,35.28],atol=.002) or np.allclose([lo[0],hi[0]],[-35.28,-30.72],atol=.002)):
   keep[group]=False;removed.append({'bounds_min':lo.tolist(),'bounds_max':hi.tolist(),'triangles':group})
 assert len(removed)==2 and (~keep).sum()==24
 vv=tri[keep].reshape(-1,8);nn=len(vv);b=bytearray(old)
 # Append new arrays (4-byte aligned); original offsets of every child and texture unchanged.
 b.extend(b'\0'*((-len(b))%4));vo=len(b);b.extend(vv.tobytes());ioff=len(b);b.extend(np.arange(nn,dtype='<i4').tobytes())
 for off,val in ((12,nn),(16,vo),(28,nn),(32,ioff)):struct.pack_into('<i',b,o+off,val)
 new=bytes(b);assert np.array_equal(verts(new,o),vv)
 assert np.array_equal(np.frombuffer(new,dtype='<i4',count=nn,offset=ioff),np.arange(nn))
 assert list(pieces(old))==list(pieces(new))
 for c in pieces(old):
  if c!=o:assert old[c:c+52]==new[c:c+52] and np.array_equal(verts(old,c),verts(new,c))
 check=bytearray(new[:len(old)])
 for off in (12,16,28,32):check[o+off:o+off+4]=old[o+off:o+off+4]
 assert check==old
 return new,removed

def main():
 p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('--out',type=Path,default=Path(__file__).parent);a=p.parse_args();out=a.out;out.mkdir(exist_ok=True,parents=True)
 f=read(a.base);assert b"version = '0.3.20'" in f['modinfo.lua'];old=f.copy();f[MODEL],removed=patch(f[MODEL]);f['modinfo.lua']=f['modinfo.lua'].replace(b"version = '0.3.20'",b"version = '0.3.21'")
 assert {k for k in f if f[k]!=old[k]}=={MODEL,'modinfo.lua'}
 runtime=out.parent/'Redoubt-v0.3.21.sdz';source=out.parent/'Redoubt-v0.3.21-Source.zip'
 with zipfile.ZipFile(runtime,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for k,v in sorted(f.items()):z.writestr(k,v)
 source.write_bytes(runtime.read_bytes());assert read(runtime)==read(source)==f
 (out/'REMOVED_GEOMETRY.json').write_text(json.dumps(removed,indent=2)+'\n')
 (out/'RELEASE_NOTES.md').write_text('''# Redoubt v0.3.21 — Inner Track Cleanup\n\nRemoved two mirrored static rectangular inner-track rails from the base mesh (12 triangles per rail). The rails spanned the entire track cavity and extended nearly to ground level. The surrounding hull, wheel hubs, animated track links, grounding legs, slides, feet and pads are unchanged. All remaining vertices, normals and UVs are unchanged. The v0.3.20 HD armor atlas, team-color mask and matte material map are byte-identical. All gameplay and collision settings remain unchanged.\n\nInstall the new SDZ in your normal Zero-K games folder. Move older Redoubt SDZs outside the active folder as backups. Select v0.3.21, spawn `/cheat` then `/give fruit_redoubt`. Check both track cavities in mobile mode and after grounding/retracting (Alt+G). Check movement and turning. Same SDZ for Windows and macOS; depends on Zero-K v1.14.10.3. Live Recoil testing pending.\n\nRebuild: `python build_v0321.py /path/to/Redoubt-v0.3.20.sdz` (numpy and Pillow). The source archive contains the complete editable runtime. Art provenance and redistribution caveats are unchanged from v0.3.20.\n''')
 (out/'VALIDATION.txt').write_text('''Static validation: PASS.\n24 triangles removed from the root/base draw arrays; all 17,702 remaining triangles preserved exactly. 176-piece mesh-bearing hierarchy and all child geometry, pivots, indices and names unchanged. No edits to animations, Lua gameplay, collision definitions, textures or portraits. Only model and version metadata changed. SDZ and source ZIP CRC checks and byte content equality passed. Live engine validation pending.\n''')
 (out/'SHA256SUMS.txt').write_text('\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name for p in (runtime,source))+'\n')
 print('removed',removed,'runtime bytes',runtime.stat().st_size)
if __name__=='__main__':main()
