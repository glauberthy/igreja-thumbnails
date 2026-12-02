# Gera as versões coloridas do símbolo da PIB IPSEP a partir do SVG do site.
# Sólido: mantém só os contornos externos (classes st1/st2) e pinta.
# Outline: mantém o desenho original (externo na cor, interno na cor do fundo).
import re, sys, pathlib
d = pathlib.Path(sys.argv[1])
src = (d/'svg/logo-original-site.svg').read_text()
paths = re.findall(r'<(path|polygon) class="(st\d)" (d|points)="([^"]+)"', src)
VB = 'viewBox="149.5 122.8 210.8 139.6"'
TR = 'transform="translate(-177.4268646,77.1421281)"'
# grupos: figura esq (4 primeiros), figura dir (4 seguintes), b (2 últimos)
def svg(fig, b, inner=None, binner=None, vao=False):
    # vao=True: abre um vão transparente em volta do b, para separar o b do corpo das figuras quando
    # tudo é da mesma cor. É transparente de verdade (máscara), então funciona sobre qualquer fundo ou foto.
    figs, bs, bforma = [], [], []
    for i,(tag,cls,attr,val) in enumerate(paths):
        externo = cls in ('st1','st2')
        isb = i>=8
        if externo: cor = b if isb else fig
        else:
            if inner is None: continue
            cor = binner if isb else inner
        el = f'<{tag} {attr}="{val}" fill="{cor}"/>'
        (bs if isb else figs).append(el)
        if isb and externo: bforma.append(f'<{tag} {attr}="{val}" fill="#000" stroke="#000" stroke-width="5" stroke-linejoin="round"/>')
    if vao:
        mask = ('<defs><mask id="vao" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">'
                '<rect x="0" y="0" width="1000" height="1000" fill="#fff"/>' + ''.join(bforma) + '</mask></defs>')
        corpo = mask + '<g mask="url(#vao)">' + ''.join(figs) + '</g>' + ''.join(bs)
    else:
        corpo = ''.join(figs) + ''.join(bs)
    return f'<svg xmlns="http://www.w3.org/2000/svg" {VB}><g {TR}>' + corpo + '</g></svg>\n'

def vazado(cor):
    # Contorno com o miolo transparente (máscara): serve sobre qualquer fundo, inclusive foto.
    ext=[f'<{t} {a}="{v}" fill="#fff"/>' for (t,c,a,v) in paths if c in ('st1','st2')]
    inn=[f'<{t} {a}="{v}" fill="#000"/>' for (t,c,a,v) in paths if c not in ('st1','st2')]
    m=('<defs><mask id="miolo" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">'
       + ''.join(ext) + ''.join(inn) + '</mask></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" {VB}><g {TR}>' + m +
            f'<rect x="0" y="0" width="1000" height="1000" fill="{cor}" mask="url(#miolo)"/></g></svg>\n')

def contorno_cor(linha, miolo_fig=None, miolo_b=None):
    # Contorno de uma cor com o miolo pintado de outra (figuras e "b" podem ter cores diferentes).
    # Miolo None = transparente. A linha é o externo menos o interno (máscara), então não sobra borda.
    ext=[f'<{t} {a}="{v}" fill="#fff"/>' for (t,c,a,v) in paths if c in ('st1','st2')]
    inn=[f'<{t} {a}="{v}" fill="#000"/>' for (t,c,a,v) in paths if c not in ('st1','st2')]
    corpo=''
    for i,(t,c,a,v) in enumerate(paths):
        if c in ('st1','st2'): continue
        cor = miolo_b if i>=8 else miolo_fig
        if cor: corpo+=f'<{t} {a}="{v}" fill="{cor}"/>'
    m=('<defs><mask id="linha" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">'
       + ''.join(ext) + ''.join(inn) + '</mask></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" {VB}><g {TR}>' + m + corpo +
            f'<rect x="0" y="0" width="1000" height="1000" fill="{linha}" mask="url(#linha)"/></g></svg>\n')
V = {
 'simbolo-cor': svg('#398C36','#BCC900'),
 'simbolo-fundo-verde': svg('#FFFFFF','#BCC900'),
 'simbolo-verde-escuro': svg('#264940','#264940',vao=True),
 'simbolo-branco': svg('#FFFFFF','#FFFFFF',vao=True),
 # uma cor para impressão: preto 100% (xerox, carimbo, silk, jornal) e verde 100% (silk de uma cor)
 'simbolo-preto': svg('#000000','#000000',vao=True),
 'simbolo-verde': svg('#398C36','#398C36',vao=True),
 'simbolo-contorno-escuro': svg('#FFFFFF','#FFFFFF','#264940','#264940'),  # marca d'água sobre fundo verde-escuro
 'simbolo-contorno-branco': svg('#FFFFFF','#FFFFFF','#398C36','#398C36'),  # só sobre fundo verde
 # exemplos do manual (página 12): linha sobre o fundo do cartão
 'exemplo-neon': svg('#FFFFFF','#FFFFFF','#1d1f1c','#1d1f1c'),
 'exemplo-laser': svg('#3b2a17','#3b2a17','#c9a77c','#c9a77c'),
 'simbolo-contorno-verde': svg('#398C36','#398C36','#FFFFFF','#FFFFFF'),
}
V['simbolo-contorno-vazado-branco']=vazado('#FFFFFF')
V['simbolo-contorno-vazado-verde']=vazado('#398C36')
# contorno com miolo colorido (pedido em 02/12): linha de uma cor, miolo de outra
V['contorno-verde-miolo-lima']        = contorno_cor('#398C36', '#BCC900', '#BCC900')
V['contorno-escuro-miolo-verde-lima'] = contorno_cor('#264940', '#398C36', '#BCC900')
V['contorno-escuro-miolo-lima']       = contorno_cor('#264940', '#BCC900', '#BCC900')
V['contorno-branco-miolo-verde-lima'] = contorno_cor('#FFFFFF', '#398C36', '#BCC900')
V['contorno-lima-miolo-verde']        = contorno_cor('#BCC900', '#398C36', '#398C36')
V['contorno-lima-vazado']             = contorno_cor('#BCC900')
for k,v in V.items(): (d/f'svg/{k}.svg').write_text(v)
print(len(paths), 'formas;', list(V))
