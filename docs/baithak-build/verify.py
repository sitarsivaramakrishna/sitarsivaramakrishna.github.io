import re, sys, pathlib
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parents[2]
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.t=[]; s.rows=[]; s.cur=None; s.style=[]
    def handle_data(s,d): s.t.append(d)
    def handle_starttag(s,tag,a):
        a=dict(a)
        if tag=='span' and a.get('class','')=='bt': return
        if 'style' in a and tag=='span': s.style.append(a['style'])
def text(frag):
    p=P(); p.feed(frag); return ''.join(p.t), p.style
def nt(s):
    i=s.split('<div class="nt">',1)[1]; return i
ok=True
page=(ROOT/'baithak.html').read_text(encoding='utf-8')
regions=re.findall(r'<div class="nt">\n(.*?)\n              </div>\n            </div>',page,re.S)
for f,frag in zip(['Durga-ektal-notation.html','Durga-teen-taal-notation.html'],regions):
    orig=(ROOT/'assets/baithak/notes'/f).read_text(encoding='utf-8')
    o=nt(orig); o=o.rstrip()[:-len('</div></body></html>')].strip('\n')
    t1,s1=text(o); t2,s2=text(frag); t1=t1.replace('\n',''); t2=t2.replace('\n','')
    same = t1==t2 and s1==s2
    # structure: tag counts after removing added class attrs / bt spans
    strip=lambda x: re.sub(r'<span class="bt">(.*?)</span>',r'\1',re.sub(r' class="(l sah|ck|hold)"',lambda m:' class="l"' if m.group(1)=='l sah' else '',x)).replace('<i class="ck">','<i>').replace('<i class="hold">','<i>')
    unwrapped='\n'.join(l for l in frag.split('\n') if l not in ('<div class="blk">',))
    # drop wrapper closers: a line that is exactly </div> and not part of a row
    unwrapped='\n'.join(l for l in unwrapped.split('\n') if l!='</div>')
    s_same = strip(unwrapped)==o
    print(f,'text identical:',t1==t2,'| inline widths identical:',s1==s2,'| markup identical after removing additions:',s_same,'| chars',len(t1))
    ok&=same and s_same
print('ALL OK' if ok else 'MISMATCH')
