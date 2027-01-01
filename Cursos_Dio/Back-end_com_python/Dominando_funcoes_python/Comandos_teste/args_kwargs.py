# Testando o coando .join(args)
def exibir_poema (*args) -> None:
    text = "\n \n".join(args)
    print (text)

def main () -> None:
    poema = [
        'O dia passa sem pedir licença,',
        'levando a pressa que a gente inventa.',
        'Mas basta um gole de café na janela,',
        'um vento leve que toca a pele,',
        'para lembrar que a vida inteira',
        'cabe no agora, simples e bela.'
    ]
    exibir_poema (*poema)

if __name__ == "__main__" :
    main ()
