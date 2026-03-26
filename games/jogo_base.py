from abc import ABC, abstractmethod

class Jogo(ABC):
  @abstractmethod
  def iniciar(self):
    pass

  @abstractmethod
  def jogar(self):
    pass