# Sistema-Bancario_05

## Desafio: API Bancária Assíncrona com FastAPI
Neste desafio foi implementado um sistema bancário com autenticação assíncrona com o FastAPI e JWT. Os dados são armazenados em um banco de dados SQLite usando SQLAlchemy.

## Objetivos e Funcionalidades
O objetivo deste desafio é desenvolver uma API com as seguintes funcionalidades:

- Cadastro de Transações: Permita o cadastro de transações bancárias, como depósitos e saques.
- Exibição de Extrato: Implemente um endpoint para exibir o extrato de uma conta, mostrando todas as transações realizadas.
- Autenticação com JWT: Utilize JWT (JSON Web Tokens) para garantir que apenas usuários autenticados possam acessar os endpoints que exigem autenticação.

## Requisitos Técnicos
Para a realização deste desafio, você deve atender aos seguintes requisitos técnicos:

- FastAPI: Utilize FastAPI como framework para criar sua API. Aproveite os recursos assíncronos do framework para lidar com operações de I/O de forma eficiente.
- Modelagem de Dados: Crie modelos de dados adequados para representar contas correntes e transações. Garanta que as transações estão relacionadas a uma conta corrente, e que contas possam ter múltiplas transações.
- Validação das operações: Não permita depósitos e saques com valores negativos, valide se o usuário possui saldo para realizar o saque.
- Segurança: Implemente autenticação usando JWT para proteger os endpoints que necessitam de acesso autenticado.
- Documentação com OpenAPI: Certifique-se de que sua API esteja bem documentada, incluindo descrições adequadas para cada endpoint e parâmetros. Utilize a especificação OpenAPI para fornecer informações detalhadas para cada endpoint, parâmetros e modelos de dados.

## Endpoints
A API oferece os seguintes endpoints:

- POST /clientes: Cria um novo cliente.
- GET /clientes: Lista todos os clientes.
- POST /contas: Cria uma nova conta corrente.
- POST /contas/login: Autenticação de cliente e conta corrente.
- POST /contas/depositar: Realiza um depósito em uma conta corrente autenticada.
- POST /contas/sacar: Realiza um saque em uma conta corrente autenticada.
- GET /transacoes/extrato: Exibe o extrato de uma conta corrente autenticada.

    - OBS: um cliente pode ter varias contas correntes, e uma conta corrente pode ter varias transações.

![Endpoints](<IMAGEM/Sistema Bancário API-1.jpg>)

## Execução do Projeto


- POST /clientes

![POST /clientes](IMAGEM/01.png)
![POST /clientes](IMAGEM/02.png)

- GET /clientes

![GET /clientes](IMAGEM/03.png)
![GET /clientes](IMAGEM/04.png)

- POST /contas

![POST /contas](IMAGEM/05.png)
![POST /contas](IMAGEM/06.png)

- POST /contas/login

![POST /contas/login](IMAGEM/07.png)
![POST /contas/login](IMAGEM/08.png)

- POST /contas/depositar

![POST /contas/depositar](IMAGEM/09.png)

- POST /contas/sacar

![POST /contas/sacar](IMAGEM/10.png)

- GET /transacoes/extrato

![GET /transacoes/extrato](IMAGEM/11.png)

- Terminal

![Terminal](IMAGEM/12.png)

## Tratamento de Erros

- Terminal

![Terminal](IMAGEM/16.png)

## Banco de Dados

- Tabela clientes

![Tabela clientes](IMAGEM/13.png)

- Tabela contas

![Tabela contas](IMAGEM/14.png)

- Tabela transacoes

![Tabela transacoes](IMAGEM/15.png)