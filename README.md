# NLW Trip Planner

Este é um projeto de planejador de viagens desenvolvido durante o NLW (Next Level Week), utilizando Python e Flask para criar uma API RESTful para gerenciamento de viagens, participantes, atividades e links.

## Funcionalidades

- Criar e confirmar viagens
- Gerenciar participantes e convites por e-mail
- Adicionar atividades às viagens
- Compartilhar links relacionados às viagens

## Tecnologias Utilizadas

- **Python 3.x**
- **Flask** - Framework web para a API
- **SQLite** - Banco de dados
- **SQLAlchemy** ou similar para conexão (através de sqlite3)

## Instalação

1. Clone o repositório:
   ```bash
   git clone <url-do-repositorio>
   cd nlw
   ```

2. Crie um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # No Windows: venv\Scripts\activate
   ```

3. Instale as dependências:
   ```bash
   pip install flask
   ```

   Ou, se houver um requirements.txt (não incluído, mas pode ser criado):
   ```bash
   pip install -r requirements.txt
   ```

4. Execute o script de inicialização do banco de dados (se necessário):
   ```bash
   python init/schema.sql  # Ou execute o SQL manualmente no SQLite
   ```

## Como Executar

1. Ative o ambiente virtual (se não estiver ativo).

2. Execute o servidor:
   ```bash
   python run.py
   ```

   O servidor será iniciado em `http://localhost:3000`.

## Endpoints da API

### Viagens (Trips)

- **POST /trips**: Criar uma nova viagem
  - Body: `{ "destination": "...", "starts_at": "...", "ends_at": "...", "emails_to_invite": ["email1", "email2"] }`

- **GET /trips/<tripId>**: Obter detalhes da viagem

- **GET /trips/<tripId>/confirm**: Confirmar viagem

### Participantes (Participants)

- **POST /trips/<tripId>/invites**: Convidar participantes
  - Body: `{ "email": "..." }`

- **GET /trips/<tripId>/participants**: Listar participantes

- **PATCH /participants/<participantId>/confirm**: Confirmar participação

### Atividades (Activities)

- **POST /trips/<tripId>/activities**: Criar atividade
  - Body: `{ "title": "...", "occurs_at": "..." }`

- **GET /trips/<tripId>/activities**: Listar atividades

### Links

- **POST /trips/<tripId>/links**: Criar link
  - Body: `{ "title": "...", "url": "..." }`

- **GET /trips/<tripId>/links**: Listar links

## Estrutura do Projeto

```
nlw/
├── init/
│   └── schema.sql          # Schema do banco de dados
├── src/
│   ├── controllers/        # Lógica de controle
│   ├── main/
│   │   ├── routes/         # Definições das rotas
│   │   └── server/         # Configuração do servidor Flask
│   └── models/
│       ├── repositories/   # Repositórios para acesso ao banco
│       └── settings/       # Configurações de conexão
├── run.py                  # Ponto de entrada da aplicação
├── storage.db              # Banco de dados SQLite
└── README.md               # Este arquivo
```

## Testes

Para executar os testes (se houver):
```bash
python -m pytest
```

## Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## Licença

Este projeto é licenciado sob a MIT License.

## Autor

Desenvolvido durante o NLW.</content>
<parameter name="filePath">c:\Users\Cristian\Downloads\nlw\README.md