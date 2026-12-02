# igreja-thumbnails

Thumbnails, fundos e identidade visual da Primeira Igreja Batista da Vila do Ipsep.

## 🚧 Em andamento: manual da marca (branch `manual-marca`)

O manual de identidade visual está sendo feito **neste branch, `manual-marca`**, na pasta
[`identidade/manual/`](identidade/manual/). Ainda não foi para o `main`.

| Arquivo | O que é |
|---|---|
| `identidade/manual/manual-marca-pib-ipsep.pdf` | O manual, 19 páginas (gerado do `.html` ao lado pelo Chrome headless) |
| `identidade/manual/svg/` | Versões do símbolo: cor, fundo verde, branco, preto, verde, verde-escuro e contorno. `svg/outras-cores/`: azul, vinho, roxo e dourado, em teste (dourado reprova: 2,55:1 com branco) |
| `identidade/manual/video/` | Vinheta de abertura de 5 s, em 16:9 e 9:16 (`renderizar.sh` gera de novo) |
| `identidade/manual/modelos/` | Modelo de arte de culto (`arte.html`) e 4 exemplos em PNG |
| `identidade/manual/fontes/` | Nunito e Lora, licença SIL Open Font License |
| `identidade/manual/site/` | CSS e script que aplicam a marca sobre a página inicial de pibipsep.com.br, com o símbolo em contorno vazado como marca d'água na seção Ao vivo e no rodapé (`teste.css` + página de teste gerada pelo `gerar_site.py`: painel “Configurar marca” com versão e cor do logo — verde, azul #334F9F, vinho #8A2536, roxo #5B2A86 —, fundo claro #e3e9ee / #F0F2F2 / branco, marca d'água, cada elemento gráfico e tamanho do logo de 24 a 120 px) |
| `identidade/manual/LEIA-ME.txt` | Qual arquivo usar em cada caso, para quem não é designer |

### Decisão pendente: manual de 02/12 × briefing de outubro

O manual deste branch (02/12/2026) **contradiz** o [`identidade/BRIEFING_CLAUDE_DESIGN.md`](identidade/BRIEFING_CLAUDE_DESIGN.md)
(outubro). Até alguém decidir, nenhum dos dois é oficial.

| Ponto | Briefing de outubro | Manual de 02/12 |
|---|---|---|
| Fonte | Google Sans Flex | Nunito + Lora itálico (versículos) |
| Verde principal | `#26663A` (6,90:1 com branco) | `#398C36` (4,22:1 com branco; `#378634` para texto pequeno) |
| Escuro | Verde Noite `#14301F` | Verde-escuro `#264940` (o do logo do site atual) |
| Destaque | Verde-limão `#C5D82E` | Verde-limão `#BCC900` |
| Assinatura | logo + nome por extenso, **sem sigla** | logo + “PIB IPSEP” |
| Nome por extenso | “da Vila do Ipsep” | “na Villa do IPSEP” (copiado do título do site) |
| Logo | `identidade/logo_pibipsep.svg` | vetor tirado de `pibipsep.com.br/assets/logo_ibvi_V3.svg` |
| Artes de culto | reaproveitar as de `thumbs_finais/` | modelo novo em `modelos/` |

O que o manual de 02/12 traz e o briefing não tem: versões de uma cor com vão transparente em volta do “b”,
regras do contorno (altura mínima de 8 cm), Instagram, vídeo e vinheta, estilo de foto, tom de voz e erros comuns.

### O que ficou de fora do repositório, e por quê

- **Cópia da página inicial do site com a marca aplicada** (`pibipsep-marca.html`, o comparativo antes/depois e a
  captura original): mostra nome e data de aniversário de membros da igreja, e este repositório é público. Fica só
  na máquina do Glauberthy, em `~/Documentos/marca-pib-ipsep/site/`. Por isso `site/gerar_site.py` não roda a partir
  daqui: ele precisa da pasta `site/original/`, que não foi versionada.
