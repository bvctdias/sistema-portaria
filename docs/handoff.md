# Handoff: Pode Buscar

Atualizado em 05/12/2026. Leia isto primeiro ao retomar o projeto. As decisões estão em [`decisoes.md`](decisoes.md).

## Onde estamos

- **Fase:** identidade visual concluída; o código do sistema não começou.
- **Projeto:** controle de encomendas da portaria de um condomínio residencial. Piloto pro bono em um condomínio de teste.

## O que já existe

| Item | Onde |
|---|---|
| Decisões D1–D11, concorrência e diferenciais | [`docs/decisoes.md`](decisoes.md) |
| Pasta da marca (logos, manual em PDF, fontes, CSS e tokens) | [`docs/marca/`](marca/LEIA-ME.md) |
| Manual da marca editável | Canvas: https://claude.ai/artifact/9yedRYN6rFUZy7DpLJm1sp |
| Primeira proposta de requisitos e modelagem (antes do nome Pode Buscar) | [`docs/requisitos-iniciais.md`](requisitos-iniciais.md) |
| Questionário de requisitos para a cliente | [`docs/levantamento-de-requisitos.docx`](levantamento-de-requisitos.docx) |
| Projeto Django vazio (projeto `portaria`, app `entregas`) | Raiz do repositório |

## Próximos passos

1. Mostrar o manual à cliente e colher ajustes.
2. MVP em Django (plano a aprovar).
3. Antes de divulgar: domínio, MEI e marca (D4).

## Pendências

- O `.ai` não existe; gerar pelo Illustrator a partir do PDF ou do EPS.
- O manual tem marcadores como `[000]` e `[00:00]` no lugar de dados reais.
- Mudou algo no canvas? Exportar o PDF de novo e substituir em `docs/marca/02-manual/`.
- Mudou o logo? Rodar `docs/marca/04-editaveis/gerador-dos-logos/gen_logos.py` (precisa de `uharfbuzz`, `fonttools` e `rsvg-convert`).
- O questionário de requisitos ainda não foi respondido pela cliente.
