> **Documento antigo (antes do nome Pode Buscar).** O estado atual está em [handoff.md](handoff.md). As partes sobre `.gitignore` e GitHub já foram resolvidas. Os requisitos e a modelagem continuam valendo como referência para o MVP.

# Handoff — Sistema de Controle de Entregas da Portaria

Documento de contexto para continuar o desenvolvimento no Claude Code.

## Contexto

- **O que é:** sistema web para a portaria de um condomínio residencial registrar encomendas, avisar o morador e controlar a retirada.
- **Para quem:** feito sob medida para um condomínio específico (contato: Elen Lopes). Existem soluções prontas no mercado, mas a ideia é atender às regras desse condomínio.
- **Desenvolvedor:** Bruno (já programa em Python; primeiro projeto com Django).
- **Repositório:** `https://github.com/bvctdias/sistema-portaria`
- **Status dos requisitos:** proposta inicial. **Ainda falta a Elen confirmar** (ver "Pendências").

## Stack

- Python + Django 6.1 (projeto `portaria`, app `entregas`)
- SQLite no desenvolvimento (migrar para PostgreSQL depois)
- Interface web usada pelo navegador do computador ou do celular da portaria
- Ambiente: macOS, venv em `venv/` (ativar com `source venv/bin/activate`)

## Estado atual do código

- Projeto criado com `django-admin startproject portaria .` e `python manage.py startapp entregas`.
- O servidor de desenvolvimento roda (`python manage.py runserver`).
- Ainda não foram escritos models nem views. O app `entregas` ainda precisa ser adicionado em `INSTALLED_APPS`.
- Ainda não rodou `python manage.py migrate`.
- Git:
  - O primeiro commit foi feito com o `.gitignore` **vazio**, por isso subiram `db.sqlite3`, `.DS_Store` e `portaria/__pycache__/`. Corrigir: preencher o `.gitignore` (`venv/`, `__pycache__/`, `*.pyc`, `db.sqlite3`, `.env`, `.DS_Store`) e rodar `git rm -r --cached db.sqlite3 .DS_Store portaria/__pycache__`.
  - O `git push` falhou com "Repository not found": o repositório ainda precisa ser criado no GitHub (vazio, sem README). A autenticação pode ser feita com `gh auth login`.

## Requisitos da primeira versão

### 1. Cadastro de unidades e moradores (ideia do Bruno)
- Cadastrar bloco e apartamento, e os moradores de cada um, com nome e telefone.
- Permitir trocar os moradores em caso de mudança, venda ou aluguel.
- Diferenciar proprietário de inquilino, se o condomínio precisar.
- Facilitar o cadastro inicial: **importar uma planilha** (CSV/Excel) com unidades e moradores, que o síndico provavelmente já tem.

### 2. Entrada da encomenda (Elen)
- Ler o código da etiqueta pela câmera e tirar uma foto da etiqueta.
- Registrar o remetente/origem e o destinatário (unidade e morador).
- Observação técnica: o código de barras/QR das etiquetas (Correios, Mercado Livre, Shopee etc.) geralmente traz **só o código de rastreio**. Na primeira versão: ler o código, tirar a foto e o porteiro escolher a unidade numa busca rápida. Preencher remetente/destinatário automaticamente (OCR ou API da transportadora) fica para depois.

### 3. Aviso ao morador (Elen)
- Ao dar entrada, abrir uma tela para avisar o morador pelo telefone cadastrado.
- Primeira versão: botão com link do WhatsApp (`https://wa.me/55DDDNUMERO?text=...`) com a mensagem já escrita; o porteiro só envia. Automatizar com a API oficial do WhatsApp (que é paga) fica para depois.
- Registrar quando o aviso foi feito.

### 4. Retirada (Elen)
- Buscar a encomenda pendente, o morador assina na tela (com o dedo, num campo de assinatura em JavaScript/canvas) e o sistema salva a imagem.
- Registrar quem retirou e quando, e dar baixa na entrega.

### Telas e relatórios desejáveis
- Lista de encomendas pendentes por unidade.
- Histórico de entregas.
- Perfis de acesso (porteiro, síndico; morador talvez no futuro).

## Modelagem proposta

Decisão importante: **não apagar o morador antigo quando ele se muda.** O vínculo morador–unidade guarda data de início e de fim, para que o histórico de entregas antigas continue mostrando quem de fato recebeu cada encomenda.

| Model | Campos |
|---|---|
| `Unidade` | bloco, número |
| `Morador` | nome, telefone, documento |
| `Vinculo` | morador (FK), unidade (FK), tipo (proprietário/inquilino), início, fim (vazio = mora lá hoje) |
| `Entrega` | unidade (FK), morador destinatário (FK), código de rastreio, foto da etiqueta, remetente, chegada, notificado em, retirado por, assinatura (imagem), retirada em, status (pendente/retirada) |

## Próximos passos sugeridos

1. Corrigir o `.gitignore`, criar o repositório no GitHub e fazer o push.
2. Adicionar `entregas` em `INSTALLED_APPS` e rodar `migrate`.
3. Escrever os models acima, gerar as migrations e registrar tudo no Django Admin (o admin já serve como primeira versão de uso).
4. Criar as issues no GitHub (uma por requisito) e organizar num Project em quadro Kanban (*A fazer*, *Fazendo*, *Feito*).
5. Telas próprias para o porteiro: entrada (com câmera), aviso por WhatsApp, retirada com assinatura.
6. Importação de planilha de moradores.

## Pendências com a Elen

- Confirmar a lista de requisitos acima.
- Perguntar sobre casos especiais: encomendas que precisam de refrigeração, prazo máximo para retirada, retirada por terceiros (ex.: alguém autorizado pelo morador), encomendas grandes.
- Saber como o controle é feito hoje (caderno, planilha?) e o que mais incomoda.
- Confirmar se é preciso diferenciar proprietário de inquilino.
