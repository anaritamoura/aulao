'''1. Instrumentos Musicais
Crie uma classe base Instrumento com um método tocar(), que exibe uma mensagem 
genérica como "Tocando um instrumento"

Implemente três classes filhas:
Piano: Sobrescreve tocar() para exibir "Tocando piano"'''

from instrument import Instrument

class Piano(Instrument):
    def play(self):
        print('Playing the piano.')

if __name__ == '__main__':
    piano = Piano()
    print(piano.play())

print('hello')
print('ana')