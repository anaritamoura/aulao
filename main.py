'''Sobre os exercícios desta aula:

Crie os arquivos e organize as classes conforme boa prática;
Use if __name__ == '__main__' para testes.

No bloco principal, crie uma lista de objetos de cada tipo de instrumento e chame 
o método tocar() para cada um.'''

from piano import Piano
from drums import Drums
from guitar import Guitar

instruments = [Guitar(), Drums(), Piano()]

for instrument in instruments:
    print(instrument.play())
