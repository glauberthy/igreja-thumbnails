# Briefing — Manual de identidade visual da PIB Ipsep

Este documento é a entrada para a sessão do Claude Code (terminal) que vai montar
o manual no **Claude Design** (skill `design`, que cria um canvas com várias
pranchas e publica como Artifact).

**Atue como designer profissional de identidade visual. As decisões de design são suas (do Claude), não do Glauberthy.** Ele não é
designer e pediu isso explicitamente: o gosto pessoal dele não é critério. Decida
com base em dado (contraste, legibilidade no celular, o que as igrejas de
referência fazem, coerência com as artes que já existem) e explique a escolha
em uma linha, sem jargão. Pergunte a ele só o que é **fato da igreja** (nome
oficial, horário, quem é pastor), nunca preferência visual.

## 1. O problema

A igreja não tem cor oficial. "É verde", mas cada pessoa usa um verde. Exemplos
reais medidos nas artes do repositório:

| Arquivo | Verde usado |
|---|---|
| `exemplo_ibi_assinatura_shorts_preview.png` | `#CDDC39` (verde-limão) |
| `../exemplo4.png` | `#659782` (verde acinzentado) |
| `../exemplo5.png` | `#5F7D44` (verde-oliva) |

Objetivo: um manual simples (como o da FPS) que fixe **cores, fonte e uso do
logo**.

## 2. Arquivos de entrada (pasta `identidade/`)

| Arquivo | O que é | Como usar |
|---|---|---|
| `inspiração.pdf` | Manual simplificado da FPS (11 páginas) | Modelo de **estrutura** e da lógica da paleta (verde + verde-limão + cinza). **Não usar** as marcas da última página (DNA, raio, cruz etc.) |
| `logo_pibipsep.png` | Logo **oficial**, em contorno preto sobre cinza | Referência do desenho |
| `logo_pibipsep.svg` | O mesmo logo vetorizado, preenchido | **Usar este** no manual. Trocar a cor pelo atributo `fill` |
| `exemplo_ibi_assinatura_shorts_preview.png` | Arte antiga com o logo em verde-limão | **Não é referência para o desenho do logo**: o desenho difere do oficial. A cor limão não está proibida por causa dele |

## 3. Regras fixas (já decididas)

- **Logo não se redesenha.** É o "ibi": um bonequinho de cada lado e um B no
  centro (o B lembra um V, de Vila). Só se definem cores, versões e uso.
- **Fonte: Google Sans Flex** (Google Fonts, open source, instalada nesta
  máquina em `~/.fonts/google-sans-flex`). Uma família só para títulos e textos,
  como a FPS faz com a Rubik. É fonte variável: usar o eixo de peso
  (Light a Black) e o tamanho óptico (9pt a 120pt).
- Estrutura das páginas espelha a do PDF da FPS (seção 5).

## 4. Paleta — decidida: opção A

Base: pesquisa de 11 guias de marca de igrejas (resumo na seção 6). O padrão é
**1 cor principal + neutros, e no máximo 1 cor de destaque**. Quem usa verde
como principal usa **verde escuro**. Verde claro e verde-limão aparecem só como
destaque.

Contraste medido pela regra WCAG AA (texto normal precisa de 4,5:1):

| Papel | Nome sugerido | Hex | Texto branco | Texto escuro `#1C2B22` | Uso |
|---|---|---|---|---|---|
| Principal | Verde Ipsep | `#26663A` | 6,90 ✔ | — | Logo, fundos, títulos |
| Escuro | Verde Noite | `#14301F` | 14,26 ✔ | — | Fundo de thumbnail e telão |
| Destaque | Verde-limão | `#C5D82E` | 1,59 ✘ | 9,33 ✔ | Detalhe pequeno, nunca texto branco em cima |
| Texto | Grafite verde | `#1C2B22` | 14,81 ✔ | — | Texto corrido (os guias evitam preto 100%) |
| Apoio | Cinza | `#5E6A62` | 5,65 ✔ | — | Legenda, linhas finas |
| Fundo claro | Off-white | `#F6F7F2` | — | 13,76 ✔ | Fundo de post e documento |

Por que não copiar a FPS: o verde dela, `#398C36`, dá **4,22** com texto branco e
reprova na regra AA. O `#26663A` é da mesma família e passa.

**Decisão: opção A** (verde escuro + verde-limão de destaque + neutros, a
tabela acima). Motivo: título e nome do pastor ficam com contraste 14,26 em vez
de 6,90; a pílula limão do horário é o que se lê primeiro no celular; e o limão
já existe nas artes atuais (gradiente do Culto Matutino, `#C9D64B`). A opção B
(sem limão) foi descartada. A prancha de comparação A × B sai do manual.

**Sem sigla.** Não use "PIB Ipsep" como texto ao lado do logo: a igreja não
usa essa sigla nas artes. A assinatura é o logo + "PRIMEIRA IGREJA BATISTA / NA
DA VILA DO IPSEP" em duas linhas, na posição das thumbnails atuais.

## 5. Pranchas do manual (mesma ordem da FPS)

1. Capa: logo branco sobre Verde Noite, "Manual de identidade visual", versão 1.0.
2. Assinatura horizontal: logo + nome da igreja ao lado, sobre fundo claro.
3. A mesma sobre fundo Verde Ipsep (logo e nome em branco).
4. Assinatura horizontal completa, com o nome por extenso em linhas.
5. Assinaturas verticais (logo em cima, nome embaixo).
6. Versões monocromáticas: grafite sobre claro e branco sobre escuro.
7. Tipografia: Google Sans Flex, pesos e exemplos de título, subtítulo e texto.
8. Cores: hex, RGB e CMYK de cada cor, com a tabela de contraste.
9. Usos proibidos: esticar, girar, trocar as cores do logo, logo verde sobre
   verde, logo sobre foto sem área limpa.
10. Aplicações no YouTube: thumbnail de culto (1280×720) e assinatura de
    Shorts (1080×1920). Os modelos atuais de thumbnail estão em
    `../thumbs_finais/`.
11. **Instagram (seção 5.1).** É onde a igreja mais publica, então é a parte
    mais importante do manual.

### 5.1 Instagram: como fazer e como não fazer

Cada prancha mostra **"Faça" ao lado de "Não faça"**, com a mesma peça, para
quem não é designer ver a diferença sem ler regra.

| Prancha | Tamanho | O que mostrar |
|---|---|---|
| Post do feed | 1080×1350 (4:5) | Aviso de culto, versículo e evento: 3 modelos. Título em Google Sans Flex, logo pequeno num canto fixo |
| Carrossel | 1080×1350 por slide | Capa + 2 slides internos + slide final com o logo. Mesma margem e posição do título em todos os slides |
| Story | 1080×1920 | Aviso e contagem para o culto. Deixar livres cerca de 250 px no topo e 340 px embaixo, onde ficam os botões do Instagram |
| Capa de Reels | 1080×1920 | Título no centro: o perfil corta a capa e mostra só o meio |
| Grade do perfil | 9 posts | Simulação do perfil com 9 posts seguindo o manual, para ver se a página fica com cara de uma igreja só |
| Destaques | Círculos | Capas dos destaques (Cultos, Eventos, Ministérios, Contato): ícone simples em branco sobre Verde Ipsep |
| Foto do perfil | Círculo | Logo centralizado, sem o nome, com margem para o corte redondo |

Exemplos de **"Não faça"**, um em cada prancha:

- Texto branco sobre o verde-limão: contraste 1,59, ninguém lê.
- Três verdes diferentes no mesmo post.
- Fonte diferente da Google Sans Flex. Fonte de efeito, tipo script ou 3D,
  também não.
- Logo esticado, girado, com sombra ou contorno.
- Texto em cima de foto sem faixa ou escurecimento por trás.
- Texto demais no post. Aviso de culto cabe em título, data e hora.
- Conteúdo importante dentro da área dos botões do story.

### 5.2 Pastores: usar todos os cinco

Toda peça com pastor (thumbnail, post, story, carrossel, grade do perfil) usa
fotos reais. **Os cinco pastores aparecem**, distribuídos entre as pranchas,
sem repetir o mesmo pastor em duas peças seguidas. Na grade de 9 posts do
perfil, os cinco precisam aparecer.

| Nome como aparece na arte | Foto recortada (fundo transparente) | Thumbnails prontas |
|---|---|---|
| Pr. Antônio Andrade | `../fotos_pastores/pastor_andrade.png` | `../thumbs_finais/*_pr_andrade.png` |
| Pr. Austenio Morais | `../fotos_pastores/pastor_austenio.png` | `../thumbs_finais/*_pr_austenio.png` |
| Pr. Filipe César | `../fotos_pastores/pastor_filipe.png` | `../thumbs_finais/*_pr_filipe_*.png` |
| Pr. Joice Sánchez | `../fotos_pastores/pastor_joice.png` | `../thumbs_finais/*_pr_joice.png` |
| Pr. Vinícius Cabral | `../fotos_pastores/pastor_vinicius.png` | `../thumbs_finais/*_pr_vinicius.png` |

Os nomes estão escritos como nas thumbnails atuais (ex.: `ceia_pr_joice.png`).
Não use `../fotos_pastores/_origem_austenio_v2_final.png`: é o arquivo de origem,
não a foto final.

### 5.3 Artes de culto: já existem, use as que estão prontas

**Não invente um layout novo para culto.** As artes de culto já foram feitas e
estão em uso. Elas são o padrão. O manual documenta essas artes e adapta o
mesmo layout para o Instagram (4:5 e 9:16). Não crie outro.

Referência visual: `../thumbs_finais/` (1280×720, prontas). Os fundos saem de
`../gerar_fundos.py` (dicionário `CULTOS`) para `../fundos/<culto>/`.

**Layout fixo, igual em todos os cultos:**
- Título em caixa alta, negrito, duas linhas, à esquerda ("CULTO / MATUTINO").
- Nome do pastor dentro de uma pílula com contorno branco fino, em itálico.
- Logo branco + "PRIMEIRA IGREJA BATISTA / DA VILA DO IPSEP" (as thumbs atuais dizem NA; o certo é DA) no canto inferior esquerdo.
- Horário numa pílula com contorno no canto superior direito ("10h00").
- Foto do pastor recortada à direita, saindo pela borda de baixo.

**Cada culto tem a sua família de cor** (hex tirados do `gerar_fundos.py`):

| Culto | Horário | Fundo em uso | Cores do gradiente |
|---|---|---|---|
| Culto Matutino | 10h00 | `matutino_01_verde_amarelo` | `#1C5B34` → `#4E9A3C` → `#C9D64B` |
| Culto Noturno | 18h00 | verde profundo (`noturno_01` / `noturno_05`) | `#0B2B1C`, `#174D33`, brilho `#2C7A52` |
| Culto Noturno (variações) | 18h00 | `noturno_02_verde_roxo`, `noturno_03_marinho_laranja` | `#4E9A3C` → `#5B2A86`; `#D8792F` → `#101E38` |
| Culto de Oração | 19h00 | `oracao_05_verde_dourado` | `#C99B3F` → `#6E8039` → `#143D26` |
| Ceia do Senhor | 18h00 | foto `../fundos/ceia/pao_e_vinho.png` | vinho `#8A2536` → `#1E0A10` |

Qual fundo cada thumbnail final usa foi identificado olhando as imagens de
`thumbs_finais/`, não pelo arquivo `.xcf`. Confirmar com o Glauberthy se houver
dúvida.

**O que isso muda na paleta (seção 4):** a paleta da marca precisa sair
dessas cores, não de cores novas. O verde principal proposto, `#26663A`, fica
entre `#1C5B34` e `#174D33`. O limão proposto, `#C5D82E`, é quase o `#C9D64B`
do matutino. Inclua uma prancha **"Cor de cada culto"** com essas famílias, do
jeito que a Life.Church dá uma cor a cada ministério sem mudar o logo.

**Para o Instagram:** post (1080×1350), story e capa de Reels (1080×1920) de
cada culto usam o **mesmo fundo, o mesmo título, a mesma pílula e a mesma
posição do logo** da thumbnail. Só o enquadramento muda.

### 5.4 Logo em contorno (versão vazada, só linhas)

Arquivo: `logo_pibipsep_contorno.svg`. É o mesmo desenho do `logo_pibipsep.svg`,
só que com traço e sem preenchimento. Ele é fiel ao `logo_pibipsep.png` original,
que também é desenhado em linhas. O traço é proporcional (10 unidades num
viewBox de 880), então engrossa junto quando o logo é ampliado.

**Papel: grafismo, não assinatura.** A versão em contorno é elemento de
decoração grande. Não substitui o logo preenchido na assinatura, no rodapé, na
foto do perfil nem no destaque. Grafismo grande em contorno junto com a
assinatura pequena preenchida no rodapé é o uso correto.

**Como usar:**
- Grande e cortado pela borda da peça: o desenho ocupa de 70% a 120% da altura
  e "sai" por um ou dois lados.
- Largura mínima de 300 px na tela. Menor que isso, o traço fica fino demais e
  some no celular.
- Cores:
  - Sobre Verde Noite ou Verde Ipsep: branco com 12–20% de opacidade (marca
    d'água) ou verde-limão a 100% (destaque, só em peça sem foto).
  - Sobre off-white: Verde Ipsep com 15–25% de opacidade.
- Nunca engrossar ou afinar o traço à mão. Para outra espessura, mudar o
  `stroke-width` no SVG e documentar.

**Onde aplicar (decisão de design):**
1. Post de versículo: contorno branco a 15% cortado no canto inferior direito,
   atrás do texto.
2. Carrossel "Nossos Pastores": contorno limão na capa e no slide final, sem foto.
3. Post de evento (Páscoa): contorno no lugar dos círculos decorativos.
4. Story de contagem e capa do manual: contorno grande como fundo.

**Onde não aplicar:** thumbnails de culto (já têm gradiente e foto, e o
contorno competiria com o pastor), foto do perfil, destaques, rodapé.

**Prancha nova "Logo em contorno":** o contorno sozinho sobre os três fundos,
as quatro aplicações acima e um "Não faça" (contorno pequeno no rodapé, contorno
sobre foto do pastor, dois logos do mesmo tamanho na mesma peça).

## 6. Pesquisa — guias de marca de igrejas (resumo)

| Igreja | Cores | Fonte |
|---|---|---|
| Igreja Presbiteriana do Brasil | Verde Pantone 350 C (≈ `#2C5234`) + cinza | Zapf Humanist |
| River City Church (Minneapolis) | `#103B40` principal, sálvia `#9CAB94`, bege, dourado | Cambon + Inter |
| Brentwood Baptist (EUA) | Verde Pantone 369 = "crescer em discipulado" | Rotis Semi Serif |
| Igreja Batista do Bacacheri (Curitiba) | Azul `#4F59ED` + preto/branco; verde `#00DF7F` só como secundária | Poppins |
| Southern Baptist Convention | Azuis + dourado, escala de 6 cinzas | Gibson / Montserrat |
| Life.Church | Vermelho `#A6192E` + 3 cinzas; verde `#92CA64` só no ministério LifeGroups | Gotham |
| Igreja Metodista Unida | 1 vermelho + preto + 2 cinzas | — |
| Elevation, Saddleback, Bola de Neve (sem guia público) | Quase só preto e branco | — |

Fontes:
- https://www.executivaipb.com.br/arquivos/identidade_visual.pdf
- https://www.rivercitympls.com/brand
- https://ibb.org.br/docs/manual-ibb.pdf
- https://branding.sbc.net/brand/sbc/color/
- https://lctv-site.s3.amazonaws.com/brand/LC_Pocket_Guidelines_Web.pdf
- https://resourceumc.org/content/brand-colors
- Verde no calendário cristão (Tempo Comum, crescimento e esperança):
  https://www.umcdiscipleship.org/book-of-worship/season-after-pentecost-ordinary-time

**Não verificado:** paleta oficial de Hillsong, Lagoinha, Convenção Batista
Brasileira e PIB Curitiba. Não há guia público.

## 7. Fatos da igreja já confirmados

- **Nome por extenso:** "PRIMEIRA IGREJA BATISTA DA VILA DO IPSEP" (com **DA**).
  Confirmado pelo Glauberthy em 2026-10-04 na sessão do terminal. As
  thumbnails atuais (`../thumbs_finais/`) estão com "NA VILA" e precisam ser
  corrigidas depois.
