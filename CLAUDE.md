# Pode Buscar

Sistema de controle de encomendas da portaria de um condomínio residencial, em Python + Django. Piloto pro bono em um único condomínio de teste. Usuários: porteiro (registra e entrega), morador (recebe o aviso, principalmente no celular) e síndico (acompanha).

O dono do projeto está começando com Django: explique decisões técnicas de forma simples, responda em português do Brasil e pergunte antes de qualquer coisa difícil de desfazer (push, migrations destrutivas, apagar arquivos).

## Convenções

- Código (nomes de variáveis, classes, funções, models) em **inglês**.
- Textos da interface, mensagens e e-mails em **pt-BR**.
- Fuso horário **America/Sao_Paulo**.
- Cores e fontes: use **sempre** as variáveis de `pode-buscar.css` (`var(--pb-...)`), nunca cores soltas no código. Origem: `docs/marca/05-cores-para-sistema/pode-buscar.css`.
- Status de encomenda sempre com cor **e** texto.

## Leia antes de mudar algo grande

- [docs/decisoes.md](docs/decisoes.md): decisões D1–D11. Não reabra sem perguntar.
- [docs/HANDOFF.md](docs/HANDOFF.md): onde estamos, próximos passos e pendências.
- [docs/marca/LEIA-ME.md](docs/marca/LEIA-ME.md): uso dos logos.
