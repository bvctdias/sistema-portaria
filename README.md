<p><img src="docs/marca/01-logo/horizontal/pode-buscar_horizontal_cor.svg" alt="Pode Buscar" width="280"></p>

# Pode Buscar

Controle de encomendas para a portaria de condomínio. O porteiro registra o pacote, o morador recebe o aviso e retira com um código, e fica registrado quem levou.

Projeto piloto em Python + Django, em um condomínio de teste.

## Situação

Identidade visual pronta. O sistema ainda está no começo: por enquanto só existe a estrutura do projeto Django.

- Decisões do projeto: [docs/decisoes.md](docs/decisoes.md)
- Onde estamos e próximos passos: [docs/HANDOFF.md](docs/HANDOFF.md)
- Marca (logos, manual, cores): [docs/marca/](docs/marca/LEIA-ME.md)

## Como rodar

O passo a passo completo vai entrar aqui quando o MVP existir. Por enquanto:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Depois abra http://127.0.0.1:8000/admin/.
