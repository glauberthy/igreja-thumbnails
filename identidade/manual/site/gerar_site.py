# Gera site/pibipsep-marca.html: a página inicial de pibipsep.com.br (capturada já montada pelo Chrome,
# em original/renderizado.html) com a marca do manual aplicada.
# O que muda: fonte Nunito, cores do manual, logo novo no cabeçalho e no rodapé, contraste de texto.
# O que NÃO muda: conteúdo, estrutura e imagens (que continuam vindo do servidor do site).
# A cópia é estática: os scripts do site são removidos, então carrossel e menus não funcionam nela.
import re, pathlib
d = pathlib.Path(__file__).parent
html = (d/'original/renderizado.html').read_text()
css  = (d/'original/style-41485619.css').read_text()

# --- cores: do site atual para o manual ---
TROCA = {
  '#339744':'#378634',   # verde de texto/botão: #378634 dá 4,54:1 com branco (o #398C36 dá 4,22, abaixo de 4,5)
  '#609966':'#378634',
  '#cddc39':'#BCC900', '#ccdc39':'#BCC900',
  '#1e4c22':'#264940', '#264940':'#264940', '#284d44':'#264940', '#1b342e':'#264940',
  '#4e4039':'#264940',
  '#007f3f':'#FFFFFF',
  '#489a84':'#378634', '#0e6d41':'#2B6A29',  # botões "+ notícias": eram um terceiro verde (azulado)
}
for a,b in TROCA.items():
    css = re.sub(re.escape(a), b, css, flags=re.I)
    html = re.sub(re.escape(a), b, html, flags=re.I)
css = css.replace('rgba(30,76,34,','rgba(38,73,64,')
html = html.replace('rgba(51, 151, 68,','rgba(55, 134, 52,').replace('rgb(205, 220, 57)','rgb(188, 201, 0)').replace('rgb(40, 77, 68)','rgb(38, 73, 64)')
css = re.sub(r'Roboto', 'Nunito', css)
css = css.replace('url(bootstrap-icons', 'url(original/bootstrap-icons')  # fonte dos ícones fica em original/
(d/'estilo-site.css').write_text(css)

# --- HTML ---
html = re.sub(r'<script\b.*?</script>', '', html, flags=re.S)
html = re.sub(r'<link[^>]+(style-41485619\.css|fonts\.googleapis\.com/css\?family=Roboto)[^>]*>', '', html)
html = html.replace('url(&quot;/assets/','url(&quot;https://www.pibipsep.com.br/assets/')
html = html.replace('href="/','href="https://www.pibipsep.com.br/').replace('src="/','src="https://www.pibipsep.com.br/')
html = html.replace('</head>','<link rel="stylesheet" href="estilo-site.css"><link rel="stylesheet" href="marca.css"></head>')
# cabeçalho: logo colorido + "PIB IPSEP" em Nunito Black
html = re.sub(r'<img data-v-a523453b="" src="https://www.pibipsep.com.br/assets/logo_ibvi_V3.svg" alt="" class="img-fluid"><span[^>]*> PIB<span[^>]*>IPSEP</span></span>',
              '<img src="img/simbolo-cor.svg" alt="" class="marca-simbolo"><span class="marca-nome">PIB IPSEP</span>', html)
# rodapé: versão para fundo escuro
html = re.sub(r'<img data-v-dd36beda="" height="45" src="https://www.pibipsep.com.br/assets/logo_ibvi_V3.svg" alt=""><span[^>]*><span[^>]*>PIB</span>IPSEP </span>',
              '<img src="img/simbolo-fundo-verde.svg" alt="" class="marca-simbolo"><span class="marca-nome">PIB IPSEP</span>', html)
html = html.replace('href="mailto:contact@example.com"','href="mailto:pibipsep@gmail.com"')  # erro do site: o link ia para um e-mail de exemplo
html = html.replace('Copyright <strong data-v-dd36beda="">PIB</strong>IPSEP','Copyright PIB IPSEP')
html = html.replace('<title>PIB IPSEP','<title>[Proposta de marca] PIB IPSEP')
(d/'pibipsep-marca.html').write_text(html)
print('ok', html.count('marca-simbolo'), 'logos trocados')

# --- página de teste: alternar versões do logo e a marca d'água em contorno ---
# Gera pibipsep-marca-teste.html com botões no canto: logo em duas cores / cor única / contorno,
# e marca d'água grande em contorno nas faixas escuras (seção Ao vivo e rodapé).
t = html
t = t.replace('<img src="img/simbolo-cor.svg" alt="" class="marca-simbolo">',
  '<img src="img/simbolo-cor.svg" alt="" class="marca-simbolo v-cor">'
  '<img src="img/simbolo-verde.svg" alt="" class="marca-simbolo v-unica">'
  '<img src="img/simbolo-contorno-vazado-verde.svg" alt="" class="marca-simbolo v-contorno">'
  '<img src="img/contorno-escuro-miolo-verde-lima.svg" alt="" class="marca-simbolo v-cc">')
t = t.replace('<img src="img/simbolo-fundo-verde.svg" alt="" class="marca-simbolo">',
  '<img src="img/simbolo-fundo-verde.svg" alt="" class="marca-simbolo v-cor">'
  '<img src="img/simbolo-branco.svg" alt="" class="marca-simbolo v-unica">'
  '<img src="img/simbolo-contorno-vazado-branco.svg" alt="" class="marca-simbolo v-contorno">'
  '<img src="img/contorno-branco-miolo-verde-lima.svg" alt="" class="marca-simbolo v-cc">')
painel = '''<div id="teste-marca"><b>Logo</b>
<button data-l="cor">Duas cores</button><button data-l="unica">Cor única</button><button data-l="contorno">Contorno</button><button data-l="cc">Contorno + cor</button>
<b>Marca d'água</b><button data-a="sim">Com</button><button data-a="nao">Sem</button></div>
<script>
const q=new URLSearchParams(location.search), b=document.body;
function aplica(l,a){b.dataset.l=l;b.dataset.a=a;history.replaceState(null,'','?l='+l+'&a='+a);
 document.querySelectorAll('#teste-marca button').forEach(x=>x.classList.toggle('on',x.dataset.l===l||x.dataset.a===a));}
aplica(q.get('l')||'cor',q.get('a')||'sim');
document.querySelectorAll('#teste-marca button').forEach(x=>x.onclick=()=>aplica(x.dataset.l||b.dataset.l,x.dataset.a||b.dataset.a));
</script>'''
t = t.replace('</body>', painel + '</body>')
t = t.replace('<link rel="stylesheet" href="marca.css">','<link rel="stylesheet" href="marca.css"><link rel="stylesheet" href="teste.css">')
t = t.replace('<title>[Proposta de marca]','<title>[Teste de logo]')
(d/'pibipsep-marca-teste.html').write_text(t)
print('teste ok', t.count('v-contorno'), 'logos com 3 versões')
