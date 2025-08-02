'''1. Instrumentos Musicais
Crie uma classe base Instrumento com um método tocar(), que exibe uma mensagem 
genérica como "Tocando um instrumento"'''

class Instrument:
    def play(self):
        print('Playing an instrument.')
    
if __name__ == '__main__':
    instrument = Instrument()
    print(instrument.play())
