# Handoff: Pode Buscar

Atualizado em 05/12/2026. Leia isto primeiro ao retomar o projeto. As decisões D1–D11 estão em [`decisoes.md`](decisoes.md).

## Contexto

- **O que é:** sistema web para a portaria de um condomínio residencial registrar encomendas, avisar o morador e controlar a retirada.
- **Para quem:** piloto pro bono, feito sob medida para um condomínio de teste (contato: Elen Lopes). Talvez vire produto (SaaS) depois.
- **Usuários:** porteiro (registra e entrega), morador (recebe o aviso, principalmente no celular) e síndico (acompanha).
- **Desenvolvedor:** Bruno (já programa em Python; primeiro projeto com Django).
- **Repositório:** `https://github.com/bvctdias/sistema-portaria`

## Onde estamos

- **Fase:** identidade visual concluída; o código do sistema não começou.
- **Requisitos:** proposta inicial, abaixo. **Ainda falta a Elen confirmar** (ver "Pendências").
- **MVP:** em espera. Só começa depois que a Elen devolver o questionário preenchido (`docs/levantamento-de-requisitos.docx`). Um primeiro plano foi esboçado e será revisto com as respostas dela.

## O que já existe

| Item | Onde |
|---|---|
| Decisões D1–D11, concorrência e diferenciais | [`docs/decisoes.md`](decisoes.md) |
| Pasta da marca (logos, manual em PDF, fontes, CSS e tokens) | [`docs/marca/`](marca/LEIA-ME.md) |
| Manual da marca editável | Canvas: https://claude.ai/artifact/9yedRYN6rFUZy7DpLJm1sp |
| Questionário de requisitos para a Elen | [`docs/levantamento-de-requisitos.docx`](levantamento-de-requisitos.docx) |
| Projeto Django vazio (projeto `portaria`, app `entregas`) | Raiz do repositório |

## Stack e estado do código

- Python + Django (projeto `portaria`, app `entregas`). Instalado hoje: Django 6.1; o plano do MVP propõe 5.2 LTS.
- SQLite no piloto (PostgreSQL se virar produto).
- Interface web usada pelo navegador do computador ou do celular da portaria.
- Ambiente: macOS, venv em `venv/` (ativar com `source venv/bin/activate`).
- Ainda não há models nem views. O app `entregas` ainda não está em `INSTALLED_APPS` e o `migrate` ainda não rodou.

## Requisitos da primeira versão (proposta)

### 1. Cadastro de unidades e moradores (ideia do Bruno)
- Cadastrar bloco e apartamento, e os moradores de cada um, com nome e telefone.
- Permitir trocar os moradores em caso de mudança, venda ou aluguel, mantendo o histórico.
- Diferenciar proprietário de inquilino, se o condomínio precisar.
- Facilitar o cadastro inicial: **importar uma planilha** (CSV/Excel) com unidades e moradores, que o síndico provavelmente já tem.

### 2. Entrada da encomenda (Elen)
- Ler o código da etiqueta pela câmera e tirar uma foto da etiqueta.
- Registrar o remetente/origem e o destinatário (unidade e morador).
- Observação técnica: o código de barras/QR das etiquetas (Correios, Mercado Livre, Shopee etc.) geralmente traz **só o código de rastreio**. Na primeira versão: tirar a foto e o porteiro escolher a unidade numa busca rápida. Preencher remetente/destinatário automaticamente (OCR, IA ou API da transportadora) fica para depois.

### 3. Aviso ao morador (Elen)
- Ao dar entrada, avisar o morador.
- Opções: botão com link do WhatsApp (`https://wa.me/55DDDNUMERO?text=...`) com a mensagem já escrita, que o porteiro só envia; e/ou e-mail automático. A API oficial do WhatsApp (paga) fica para depois.
- Registrar quando o aviso foi feito.

### 4. Retirada (Elen)
- Buscar a encomenda pendente e conferir o código de retirada.
- A Elen pediu também que o morador assine na tela (com o dedo, num campo de assinatura em JavaScript/canvas), com o sistema salvando a imagem. A decidir se entra no MVP.
- Registrar quem retirou e quando, e dar baixa na entrega.

### Telas e relatórios desejáveis
- Lista de encomendas pendentes por unidade.
- Histórico de entregas.
- Perfis de acesso: porteiro, morador e síndico.

## Modelagem proposta

Decisão importante: **não apagar o morador antigo quando ele se muda.** O vínculo morador–unidade guarda data de início e de fim, para que o histórico de entregas antigas continue mostrando quem de fato recebeu cada encomenda.

Nomes em inglês no código (ver `CLAUDE.md`):

| Model | Campos |
|---|---|
| `Condominium`, `Block`, `Unit` | condomínio, bloco, número |
| `Resident` | nome, telefone, e-mail, documento, usuário (opcional) |
| `Residency` (vínculo) | morador, unidade, tipo (proprietário/inquilino), início, fim (vazio = mora lá hoje) |
| `Package` (encomenda) | unidade, morador destinatário, foto, transportadora/remetente, código de rastreio, observação, status, recebida em/por, avisado em, código de retirada, retirada em/por, nome de quem retirou, assinatura (se entrar) |
| `PickupAuthorization` | autorização de retirada por terceiro (se couber no MVP) |

## Próximos passos

1. Mostrar o manual da marca e o questionário à Elen e colher ajustes.
2. **Aguardar o questionário preenchido** e revisar requisitos e plano do MVP com base nas respostas.
3. MVP em Django, depois que o plano revisado for aprovado.
4. Telas próprias para o porteiro: entrada (com câmera), aviso, retirada.
5. Importação de planilha de moradores.
6. Antes de divulgar: domínio, MEI e marca (D4).

## Pendências

**Com a Elen**
- Confirmar a lista de requisitos acima (questionário em `docs/levantamento-de-requisitos.docx`).
- Casos especiais: refrigeração, prazo máximo para retirada, retirada por terceiros, encomendas grandes.
- Como o controle é feito hoje (caderno, planilha?) e o que mais incomoda.
- Se é preciso diferenciar proprietário de inquilino.

**Marca**
- O `.ai` não existe; gerar pelo Illustrator a partir do PDF ou do EPS.
- O manual tem marcadores como `[000]` e `[00:00]` no lugar de dados reais.
- Mudou algo no canvas? Exportar o PDF de novo e substituir em `docs/marca/02-manual/`.
- Mudou o logo? Rodar `docs/marca/04-editaveis/gerador-dos-logos/gen_logos.py` (precisa de `uharfbuzz`, `fonttools` e `rsvg-convert`).
