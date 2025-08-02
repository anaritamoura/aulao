'''1. Instrumentos Musicais
Crie uma classe base Instrumento com um método tocar(), que exibe uma mensagem 
genérica como "Tocando um instrumento"

Implemente três classes filhas:
Bateria: Sobrescreve tocar() para exibir "Tocando bateria"'''

from instrument import Instrument

class Drums(Instrument):
    def play(self):
        print('Playing drums.')

if __name__ == '__main__':
    drums = Drums()
    print(drums.play())
