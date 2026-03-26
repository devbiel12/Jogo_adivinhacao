# 🎯 Jogo de Adivinhação em Python

Um jogo interativo de adivinhação desenvolvido em Python, com suporte a
múltiplos jogadores, sistema de pontuação e ranking geral. O objetivo é
simples: adivinhar o número secreto com o menor número de tentativas
possível!

------------------------------------------------------------------------

## 📌 Sobre o Projeto

Este projeto consiste em um jogo de terminal onde os jogadores tentam
adivinhar um número aleatório entre **1 e 100**. O sistema conta com:

-   Cadastro de múltiplos jogadores
-   Sistema de rodadas
-   Níveis de dificuldade
-   Pontuação baseada em desempenho
-   Ranking geral atualizado em tempo real

------------------------------------------------------------------------

## 🧠 Como Funciona

1.  O usuário registra um ou mais jogadores
2.  Escolhe a dificuldade da rodada
3.  Cada jogador tenta adivinhar o número secreto
4.  A pontuação é calculada com base nas tentativas restantes
5.  Ao final de cada rodada, o ranking é exibido

------------------------------------------------------------------------

## 🎮 Regras do Jogo

-   O número secreto é gerado aleatoriamente entre **1 e 100**
-   O jogador recebe dicas:
    -   🔼 "MAIOR"
    -   🔽 "MENOR"

**Fórmula de pontuação:**
``` bash
(Tentativas Restantes + 1) \* 10
```
------------------------------------------------------------------------
## ⚙️ Níveis de Dificuldade 

```txt
Nível Tentativas
-------------------
Fácil         15 
Médio         10
Difícil       5
```
------------------------------------------------------------------------
## 🗂️ Estrutura do Projeto
``` txt
jogo_adivinhacao/
│
├── main.py
│
├── games/
│   ├── jogo_base.py
│   └── jogo_adivinhacao.py
│
├── models/
│   ├── jogador.py
│   └── ranking.py
│
└── utils/
    └── executor.py
```
------------------------------------------------------------------------

## 🧩 Descrição dos Módulos
### 🔹 main.py

Responsável pelo fluxo principal do jogo:

- Registro de jogadores
- Controle das rodadas
- Exibição do ranking

### 🎲 games/
#### 1. jogo_base.py

Classe abstrata que define o padrão para jogos:

- iniciar()
- jogar()

#### 2. jogo_adivinhacao.py

Implementa a lógica do jogo:

- Geração do número secreto
- Validação de tentativas
- Cálculo de pontuação

### 👤 models/ 
#### 1. jogador.py

Representa o jogador:

- Nome
- Pontuação acumulada

#### 2. ranking.py

Gerencia o ranking:

- Ordenação dos jogadores
- Exibição do ranking
- Escolha de dificuldade
  
### ⚙️ utils/
#### executor.py

Responsável por executar o jogo:

- Inicializa e roda cada partida

------------------------------------------------------------------------

## ▶️ Como Executar

### 📋 Pré-requisitos
- Python 3.x instalado
### 🚀 Passos
``` bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd jogo_adivinhacao
python main.py
```

------------------------------------------------------------------------

## 💡 Exemplo de Execução

``` txt
Deseja registrar um novo jogador? (s/n): s
Olá Jogador! Digite seu nome: Gabriel
Deseja registrar um novo jogador? (s/n): n

--- NOVA RODADA ---
Escolha a dificuldade: 
1 - Fácil (15 tentativas)
2 - Médio (10 tentativas)
3 - Dificil (5 tentativas)
Digite o numero da dificuldade: 2

--- Vez do jogador: Gabriel ---
JOGO DA ADIVINHAÇÃO
Tente advinhar o numero entre 1 e 100
Voce tem 10 tentativas
Olá Gabriel!
Digite seu palpite: 50
O numero secreto é MENOR
```

------------------------------------------------------------------------
## 🏆 Ranking

Exemplo:

1º Gabriel - 120 pontos\
2º João - 80 pontos

------------------------------------------------------------------------

## 📚 Conceitos Aplicados

-   Programação Orientada a Objetos (POO)
-   Classes Abstratas (ABC)
-   Encapsulamento
-   Modularização de código
-   Tratamento de exceções

------------------------------------------------------------------------

## 👨‍💻 Autor

Gabriel Farias

------------------------------------------------------------------------

## 📄 Licença

MIT
