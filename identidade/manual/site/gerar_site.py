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
painel = """<div id="teste-marca"><button id="tm-abre">⚙ Configurar marca</button><div id="tm-corpo"></div></div>
<script>
// Painel da página de teste. Cada grupo vira um atributo data-* no <body>; o teste.css reage a eles.
// O estado vai para a URL (?l=cor&c=verde...), então dá para mandar o link de uma combinação.
const GRUPOS = [
  ['l','Logo',[['cor','Duas cores'],['unica','Cor única'],['contorno','Contorno'],['cc','Contorno + cor']]],
  ['c','Cor do logo',[['verde','Verde'],['azul','Azul #334F9F'],['vinho','Vinho #8A2536'],['roxo','Roxo #5B2A86']]],
  ['f','Fundo claro',[['atual','#e3e9ee (atual)'],['neutro','#F0F2F2'],['branco','Branco']]],
  ['a',"Marca d'água",[['sim','Com'],['nao','Sem']]],
  ['arco','Arco nos títulos',[['sim','Com'],['nao','Sem']]],
  ['pontos','Textura de pontos',[['sim','Com'],['nao','Sem']]],
  ['comunhao','Dois círculos',[['sim','Com'],['nao','Sem']]],
  ['anel','Anel',[['sim','Com'],['nao','Sem']]],
  ['hachura','Hachura no rodapé',[['sim','Com'],['nao','Sem']]],
];
const COR = {verde:['simbolo-cor.svg','simbolo-fundo-verde.svg','#398C36'],
  azul:['outras-cores/simbolo-azul.svg','outras-cores/simbolo-azul-fundo.svg','#334F9F'],
  vinho:['outras-cores/simbolo-vinho.svg','outras-cores/simbolo-vinho-fundo.svg','#8A2536'],
  roxo:['outras-cores/simbolo-roxo.svg','outras-cores/simbolo-roxo-fundo.svg','#5B2A86']};
const q=new URLSearchParams(location.search), b=document.body, corpo=document.getElementById('tm-corpo');
for (const [k,rot,ops] of GRUPOS){
  b.dataset[k]=q.get(k)||ops[0][0];
  const g=document.createElement('div'); g.className='tm-g'; g.innerHTML='<b>'+rot+'</b>';
  for (const [v,txt] of ops){ const x=document.createElement('button'); x.textContent=txt; x.dataset.k=k; x.dataset.v=v;
    x.onclick=()=>{b.dataset[k]=v; atualiza();}; g.appendChild(x); }
  corpo.appendChild(g);
}
// tamanho do logo no cabeçalho: controle deslizante de 24 a 120 px de altura do símbolo
const gt=document.createElement('div'); gt.className='tm-g';
gt.innerHTML='<b>Tamanho do logo</b><input id="tm-tam" type="range" min="24" max="120" step="2"><span id="tm-tam-info"></span>';
corpo.appendChild(gt);
const tam=document.getElementById('tm-tam'); tam.value=q.get('tam')||42;
tam.oninput=()=>atualiza();
function atualiza(){
  const h=+tam.value; b.dataset.tam=h; b.style.setProperty('--logo-h',h+'px');
  // traço do contorno = 1,84% da altura do símbolo (medido no SVG: 2,49 de 135,6 unidades)
  const linha=(h*0.0184).toFixed(2);
  document.getElementById('tm-tam-info').innerHTML=h+' px · linha do contorno '+linha+' px'+(linha<1.5?' <span style="color:#C0392B">(fina demais)</span>':'');
  const c=COR[b.dataset.c]; // cor do logo: troca o arquivo da versão em duas cores e a cor do nome no cabeçalho
  document.querySelectorAll('#header .v-cor').forEach(i=>i.src='img/'+c[0]);
  document.querySelectorAll('#footer .v-cor').forEach(i=>i.src='img/'+c[1]);
  b.style.setProperty('--cor-logo',c[2]);
  document.querySelectorAll('#tm-corpo button').forEach(x=>x.classList.toggle('on',b.dataset[x.dataset.k]===x.dataset.v));
  history.replaceState(null,'','?'+GRUPOS.map(g=>g[0]+'='+b.dataset[g[0]]).join('&')+'&tam='+b.dataset.tam);
}
document.getElementById('tm-abre').onclick=()=>document.getElementById('teste-marca').classList.toggle('aberto');
if(q.get('painel')!=='fechado') document.getElementById('teste-marca').classList.add('aberto');
atualiza();
</script>"""
t = t.replace('</body>', painel + '</body>')
t = t.replace('<link rel="stylesheet" href="marca.css">','<link rel="stylesheet" href="marca.css"><link rel="stylesheet" href="teste.css">')
t = t.replace('<title>[Proposta de marca]','<title>[Teste de logo]')
(d/'pibipsep-marca-teste.html').write_text(t)
print('teste ok', t.count('v-contorno'), 'logos com 3 versões')
