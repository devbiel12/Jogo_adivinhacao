🎯 Jogo de Adivinhação em Python

Um jogo interativo de adivinhação desenvolvido em Python, com suporte a múltiplos jogadores, sistema de pontuação e ranking geral. O objetivo é simples: adivinhar o número secreto com o menor número de tentativas possível!

📌 Sobre o Projeto

Este projeto consiste em um jogo de terminal onde os jogadores tentam adivinhar um número aleatório entre 1 e 100. O sistema conta com:

Cadastro de múltiplos jogadores
Sistema de rodadas
Níveis de dificuldade
Pontuação baseada em desempenho
Ranking geral atualizado em tempo real

O projeto foi estruturado com base em boas práticas de programação, utilizando conceitos como:

Programação Orientada a Objetos (POO)
Abstração com classes base (ABC)
Organização modular por pacotes
🧠 Como Funciona
O usuário registra um ou mais jogadores
Escolhe a dificuldade da rodada
Cada jogador tenta adivinhar o número secreto
A pontuação é calculada com base nas tentativas restantes
Ao final de cada rodada, o ranking é exibido
🎮 Regras do Jogo
O número secreto é gerado aleatoriamente entre 1 e 100
O jogador recebe dicas:
🔼 "MAIOR" → número secreto é maior que o palpite
🔽 "MENOR" → número secreto é menor que o palpite
A pontuação é calculada assim:
Pontos = (Tentativas Restantes + 1) * 10
⚙️ Níveis de Dificuldade
Nível	Tentativas
Fácil	15
Médio	10
Difícil	5
🗂️ Estrutura do Projeto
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
🧩 Descrição dos Módulos
🔹 main.py

Responsável pelo fluxo principal do jogo:

Registro de jogadores
Controle das rodadas
Exibição do ranking
🎲 games/
jogo_base.py

Classe abstrata que define o padrão para jogos:

iniciar()
jogar()
jogo_adivinhacao.py

Implementa a lógica do jogo:

Geração do número secreto
Validação de tentativas
Cálculo de pontuação
👤 models/
jogador.py

Representa o jogador:

Nome
Pontuação acumulada
ranking.py

Gerencia o ranking:

Ordenação dos jogadores
Exibição do ranking
Escolha de dificuldade
⚙️ utils/
executor.py

Responsável por executar o jogo:

Inicializa e roda cada partida
▶️ Como Executar o Projeto
📋 Pré-requisitos
Python 3.x instalado
🚀 Passos
Clone o repositório:
git clone https://github.com/seu-usuario/seu-repositorio.git
Acesse a pasta:
cd jogo_adivinhacao
Execute o jogo:
python main.py
💡 Exemplo de Execução
Deseja registrar um novo jogador? (s/n): s
Olá Jogador! Digite seu nome: Gabriel

--- NOVA RODADA ---
Escolha a dificuldade:
1 - Fácil
2 - Médio
3 - Difícil

--- Vez do jogador: Gabriel ---
Digite seu palpite: 50
O numero secreto é MAIOR
...
🏆 Ranking

Ao final de cada rodada e ao término do jogo, o ranking é exibido:

--- RANKING GERAL ---
1o Gabriel - Pontuação: 120
2o João - Pontuação: 80
---------------------
📚 Conceitos Aplicados
Programação Orientada a Objetos (POO)
Classes Abstratas (ABC)
Encapsulamento
Modularização de código
Tratamento de exceções
🔮 Possíveis Melhorias
Interface gráfica (GUI)
Persistência de ranking (arquivo ou banco de dados)
Multiplayer online
Histórico de partidas
Sistema de níveis ou conquistas
👨‍💻 Autor

Desenvolvido por Gabriel Farias

📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar e modificar.
