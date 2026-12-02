# Gera video/vinheta.html: a vinheta da PIB IPSEP quadro a quadro.
# A página não usa animação CSS: recebe ?t=<segundos>&f=<h|v> e desenha o estado daquele instante,
# para o Chrome headless tirar um print por quadro e o ffmpeg juntar em MP4.
import re, sys, pathlib
d = pathlib.Path(sys.argv[1])
src = (d/'svg/logo-original-site.svg').read_text()
paths = re.findall(r'<(path|polygon) class="(st\d)" (d|points)="([^"]+)"', src)
fig, b = [], []
for i,(tag,cls,attr,val) in enumerate(paths):
    if cls not in ('st1','st2'): continue
    (b if i>=8 else fig).append(f'<{tag} {attr}="{val}" pathLength="1"/>')
html = r'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Nunito;src:url(../fontes/Nunito-latin.woff2) format("woff2");font-weight:200 1000}
*{margin:0;padding:0}html,body{width:100%;height:100%;overflow:hidden;background:#264940;font-family:Nunito}
#palco{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:4.5vmin}
.v #palco{flex-direction:column;gap:5vmin}
svg{height:34vmin;overflow:visible}.v svg{height:auto;width:70vw}
.linha path,.linha polygon{fill:none;stroke:#fff;stroke-width:2.6;stroke-linejoin:round;stroke-linecap:round;stroke-dasharray:1 1}
#txt{color:#fff;text-align:left}.v #txt{text-align:center}
#marca{font-weight:900;font-size:13vmin;line-height:.9}
#ext{font-weight:700;font-size:2.7vmin;letter-spacing:.55vmin;text-transform:uppercase;margin-top:2.4vmin;line-height:1.5}
.v #marca{font-size:15vw}.v #ext{font-size:3.3vw;letter-spacing:.7vw}
</style></head><body><div id="palco">
<svg viewBox="149.5 122.8 210.8 139.6"><g transform="translate(-177.4268646,77.1421281)">
<g id="fFig" fill="#fff">FIG</g><g id="fB" fill="#BCC900">BB</g>
<g class="linha" id="lFig">FIG</g><g class="linha" id="lB">BB</g></g></svg>
<div id="txt"><div id="marca">PIB IPSEP</div><div id="ext">Primeira Igreja Batista<br>na Villa do IPSEP</div></div>
</div><script>
const q=new URLSearchParams(location.search), t=+(q.get('t')||0);
if(q.get('f')==='v') document.documentElement.className='v';
const cl=x=>Math.max(0,Math.min(1,x)), io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const fase=(a,b)=>io(cl((t-a)/(b-a)));
// 0,2-1,8 s: contorno se desenha | 1,6-2,3 s: preenche e o contorno some | 2,1-2,9 s: nome entra | até 5 s: parado
const des=fase(.2,1.8), enc=fase(1.6,2.3), pNome=fase(2.1,2.9), pExt=fase(2.4,3.1);
document.querySelectorAll('.linha path,.linha polygon').forEach(p=>p.style.strokeDashoffset=1-des);
document.getElementById('lB').querySelectorAll('*').forEach(p=>p.style.stroke='#BCC900');
document.getElementById('lFig').style.opacity=document.getElementById('lB').style.opacity=1-enc;
document.getElementById('fFig').style.opacity=document.getElementById('fB').style.opacity=enc;
const v=document.documentElement.className==='v';
const M=document.getElementById('marca'), E=document.getElementById('ext'), T=document.getElementById('txt'), P=document.getElementById('palco');
M.style.opacity=pNome; M.style.transform=v?`translateY(${(1-pNome)*4}vmin)`:`translateX(${(1-pNome)*-4}vmin)`;
E.style.opacity=pExt;
// sem o nome na tela, o símbolo fica centralizado; quando o nome entra, ele abre espaço
if(!v){T.style.width=(pNome*74)+'vmin';T.style.overflow='hidden';T.style.whiteSpace='nowrap';P.style.gap=(pNome*4.5)+'vmin'}
else{E.parentNode.style.opacity=1}
document.fonts.ready.then(()=>document.title='pronto');
</script></body></html>'''
html = html.replace('FIG',''.join(fig)).replace('BB',''.join(b))
(d/'video/vinheta.html').write_text(html)
print('ok', len(fig), len(b))
