from games.jogo_base import Jogo
from models.jogador import Jogador

def executar_jogo(jogo: Jogo, jogador: Jogador):
  jogo.iniciar()
  jogo.jogar()