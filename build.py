"""Construiește index.html pentru GitHub Pages din aplicația Inspecție NDT (/home/claude/inspectie/index.html)."""
import sys
src=sys.argv[1] if len(sys.argv)>1 else '/home/claude/inspectie/index.html'
s=open(src).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
R('<title>KTZ WELD PROJECT – Inspecție NDT teren</title>','<title>KTZ WELD PROJECT – Inspecție NDT teren</title>\n<link rel="manifest" href="manifest.webmanifest">\n<meta name="theme-color" content="#17191c">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Inspecție NDT">')
i=s.index('<body'); j=s.index('>',i)+1
s=s[:j]+'\n'+open('shim.html').read()+'\n'+s[j:]
R("const url=ref.startsWith('a:')?'/_blob/'+ref.slice(2):photos[ref];window.__annotate(url,blob=>putPhoto(i,blob,j))","(async()=>{const url=ref.startsWith('a:')?await __bu(ref.slice(2)):photos[ref];window.__annotate(url,blob=>putPhoto(i,blob,j))})()")
R("async function imgBytes(ref){try{const url=ref.startsWith('a:')?'/_blob/'+ref.slice(2):photos[ref];","async function imgBytes(ref){try{const url=ref.startsWith('a:')?await __bu(ref.slice(2)):photos[ref];")
R("const url=p.startsWith('a:')?'/_blob/'+p.slice(2):photos[p];","const url=p.startsWith('a:')?await __bu(p.slice(2)):photos[p];")
R("im.src=p.startsWith('a:')?'/_blob/'+p.slice(2):(photos[p]||'')","if(p.startsWith('a:'))__bimg(im,p.slice(2));else im.src=photos[p]||''")
R("Analiza AI nu e disponibilă în această vizualizare. Deschide aplicația direct: claude.ai/artifact/FVjwNTmDY9RyQa8kZtDfPD","Analiza AI a pozelor nu este încă activată în această versiune a aplicației.")
assert '/_blob/' not in s
open('index.html','w').write(s)
print('ok',len(s))
