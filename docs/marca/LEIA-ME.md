# Pode Buscar — pasta da marca (v1.0, dezembro de 2026)

Tudo o que é preciso para aplicar a marca do Pode Buscar, o sistema de controle de encomendas da portaria.

## O que tem em cada pasta

| Pasta | Conteúdo | Para quem |
|---|---|---|
| `01-logo/` | Todas as versões do logo em **vetor** (SVG, PDF, EPS) e **PNG** com fundo transparente | Qualquer pessoa que vá aplicar a marca |
| `02-manual/` | Manual da marca em PDF (8 páginas) | Cliente, gráfica, designer |
| `03-fontes/` | Fonte Plus Jakarta Sans (gratuita, licença OFL) | Quem for editar peças ou o sistema |
| `04-editaveis/` | Manual em HTML editável e o script que gera os logos | Designer ou desenvolvedor |
| `05-cores-para-sistema/` | Cores e tipografia prontas para o código (CSS e JSON) | Desenvolvedor do sistema Django |

## Logos (`01-logo/`)

Subpastas por versão: `horizontal` (principal), `vertical`, `simbolo`, `icone-app`, `favicon` e `marca-dagua`.

Cada versão existe em cinco cores:
- `cor`: o padrão, para fundos claros
- `negativo`: para fundos escuros
- `preto`: uma cor só, impressão em preto e branco
- `branco`: uma cor só, sobre laranja, fotos ou cores médias
- `laranja`: uma cor só, brindes e peças de uma cor

**Qual formato usar**
- **SVG**: sites, sistema, apps. É o arquivo mestre.
- **PDF ou EPS**: gráfica e Adobe Illustrator. Abrem como vetor editável. Para ter um `.ai`, abra o PDF ou o EPS no Illustrator e use *Salvar como › Adobe Illustrator (.ai)*.
- **PNG**: Word, PowerPoint, WhatsApp, redes sociais. O número no nome é a largura em pixels.

O texto do logo já está convertido em curvas, então os vetores não dependem da fonte instalada.

## Regras rápidas
- Espaço livre em volta do logo: no mínimo a altura da tampa da caixa.
- Tamanho mínimo: logo completo com 120 px ou 30 mm de largura; só o símbolo com 24 px ou 8 mm.
- Não distorça, não gire, não troque cores ou fonte, não aplique efeitos. Veja a página 04 do manual.

## Cores principais
- Laranja Pode `#E8590C`
- Tinta `#18181B`
- Areia `#F4F2EE`
- Laranja escuro para textos e links: `#C2410C`

## Versão editável online
O manual também está no canvas de design do Claude, editável:
https://claude.ai/artifact/9yedRYN6rFUZy7DpLJm1sp

Para gerar os logos de novo depois de uma mudança, use o script `04-editaveis/gerador-dos-logos/gen_logos.py`. Ele precisa de Python, `uharfbuzz`, `fonttools` e `rsvg-convert`.
