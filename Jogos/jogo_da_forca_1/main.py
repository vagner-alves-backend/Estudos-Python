import os
import subprocess
import random 
import unicodedata
import shutil

def clear () -> None:
    comando = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run (comando, shell=True)

def sort_theme (max_theme: int, collection_of_words: dict[str, list[str]]) -> str:
    number = random.randint(0, max_theme-1)
    cont = 0
    for themes in collection_of_words :
        if  cont == number :
            return themes
        cont += 1

def remove_accentes (char: str) -> str:
    char = unicodedata.normalize('NFD', char)
    return ''.join(
        c for c in char
            if unicodedata.category(c) != 'Mn'
    )

def open_file (collection_of_words: dict[str, list[str]]) -> dict[str, list[str]]:
    contain_theme = ''
    with open ('palavras.txt', 'r', encoding='utf-8') as arquivo:
        file_content = arquivo.readlines()

    for words in file_content:
        words = words.strip()

        if not words : 
            continue

        if words.startswith('-'):
            contain_theme = words.lstrip('-').strip()
            collection_of_words[contain_theme] = []
        else :
            collection_of_words[contain_theme].append(words)

    return collection_of_words

def start_game (puppet: list, erro: int) -> None :
    print (f'{puppet[0]}\n{puppet[1]}')
        
    for i in range (2, 5) :
        for char in puppet[i]:
            if erro > 0 and char not in (' ', '|') :
                print (f'{char}' , end='')
                erro -= 1
            elif char == '|':
                print(f'{char}')
            else :
                print(' ', end='')
    
    print (f'{puppet[5]}\n{puppet[6]}')

def write_word (word: str, char: str, image: list[str]) -> tuple[bool, list[str], str] :
    if_found = False
    cont = 0
    for c in word :
        if remove_accentes(char).strip().lower() == remove_accentes(c).strip().lower() :
            image[cont] = c
            if_found = True
        cont += 1
    return if_found, image, char

def move (history: list) -> str:
    char = ''
    while True :
        valid = True
        char = input('\n\t\t\t\tDigite a letra que deseja testar: ')
        if char.isalpha() and len (char) == 1:
            for i in history:
                if char == i:
                    print('Essa letra já foi informada.')
                    valid = False
            if valid :
                return char
            
        print ('Favor informe uma letra.')

    return char

def check_win (lyrics: list[str], reference_words: str) -> tuple[str, bool] :
    words = ''.join(lyrics)
    if words.lower() == reference_words.lower() :
        return words, False
    return words, True


def main () -> None :
    terminal_size = shutil.get_terminal_size().columns

    collections_of_words: dict[str, list[str]] = {}
    collections_of_words = open_file(collections_of_words)

    puppet = [
        '     +------+',
        '     |      |',
        '     O      |',
        '    /!\\     |',
        '    / \\     |',
        '            |',
        '____________|'
    ]

    while True:
        theme = sort_theme(len(collections_of_words), collections_of_words) 
        word_count = len (collections_of_words[theme])
        words = collections_of_words[theme][random.randint(0, word_count-1)]

        image = []
        history = ['=']
        for char in words:
            image.append('-')

        erros = 0
        if_found = False
        victory = False
        reference_words = ''
        char_history = ''
        clear()
        while True :
            clear ()
            print (f'Tema: {theme}'.center(terminal_size))
            start_game(puppet, erros)

            if erros == 6:
                print (f'A palavra correta era: {words}. Você perdeu!!!')
                break

            print ('\tHistorico')
            print ('[', end='')
            for i in history :
                print (f' {i}', end='')
            print (']\n')

            print('\t\t', end='')

            '''
            victory = False
            for i in image :
                print (f' {i}', end='')
                if i == '-' :
                    victory = True
            '''

            reference_words, victory = check_win (image, words)
            reference_words = reference_words.replace('', ' ')
            print (f'\n\t\t{reference_words}')

            if not victory :
                print (f'{'\t'*6}Victory')
                break
            
            if_found, image, char_history = write_word (words, move(history), image)
            history.append(char_history)

            if not if_found :
                erros += 1

        restart = input ('Deseja iniciar um novo jogo? [S/N]: ')
        if restart.lower() != 's' :
            break

if __name__ == '__main__' :
    main()
