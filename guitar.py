'''1. Instrumentos Musicais
Crie uma classe base Instrumento com um método tocar(), que exibe uma mensagem 
genérica como "Tocando um instrumento"

Implemente três classes filhas:
Violao: Sobrescreve tocar() para exibir "Tocando violão"'''

from instrument import Instrument

class Guitar(Instrument):
    def play(self):
        print('Playing the guitar.')

if __name__ == '__main__':
    guitar = Guitar()
    print(guitar.play())
