# Sistema de Gestão de Imóveis

Sistema web para gestão de imóveis desenvolvido com Flask e HTML/CSS/JavaScript.

## Funcionalidades

- ✅ Gestão de Clientes
  - Adicionar novos clientes
  - Listar clientes cadastrados
  - Buscar clientes

- ✅ Gestão de Propriedades
  - Adicionar novas propriedades
  - Listar propriedades cadastradas
  - Filtrar por status e tipo
  - Buscar propriedades

## Tecnologias Utilizadas

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Banco de Dados**: SQLite
- **ORM**: SQLAlchemy

## Como Executar

1. Clone o repositório:
```bash
git clone https://github.com/iagosilva960/casasrs.git
cd casasrs
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Execute a aplicação:
```bash
python src/main.py
```

5. Acesse no navegador: `http://localhost:5000`

## Estrutura do Projeto

```
casasrs/
├── src/
│   ├── main.py              # Arquivo principal da aplicação
│   ├── models/              # Modelos do banco de dados
│   │   ├── user.py
│   │   ├── client.py
│   │   └── property.py
│   ├── routes/              # Rotas da API
│   │   ├── user.py
│   │   ├── client.py
│   │   └── property.py
│   ├── static/              # Arquivos estáticos (HTML, CSS, JS)
│   │   └── index.html
│   └── database/            # Banco de dados SQLite
├── requirements.txt         # Dependências Python
└── README.md
```

## Deploy

Para fazer deploy no Fly.io:

1. Instale o Fly CLI
2. Execute `fly launch` na raiz do projeto
3. Configure as variáveis de ambiente necessárias
4. Execute `fly deploy`

## Autor

Desenvolvido por Iago Silva

