class Jogador():
  def __init__(self):
    self.nome_jogador = None
    self.pontuacao_jogador = 0

  def obter_nome(self):
    nome = input("Olá Jogador! Digite seu nome: ")
    self.nome_jogador = nome

  def adicionar_pontos(self, pontos_adicionar):
    self.pontuacao_jogador += pontos_adicionar
    return self.pontuacao_jogador