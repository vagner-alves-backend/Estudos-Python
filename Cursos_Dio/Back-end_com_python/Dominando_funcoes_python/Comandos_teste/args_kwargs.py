# Testando o coando .join(args)
def exibir_poema (*args: str, **kwargs: str) -> None:
    text = "\n \n".join(args)

    metadados = "\n".join ([f'{chave.title()} : {valor}' for chave, valor in kwargs.items()])
    print (text)
    print ('-'*20)
    print (metadados)

def main () -> None:
    poema = [
        'O dia passa sem pedir licença,',
        'levando a pressa que a gente inventa.',
        'Mas basta um gole de café na janela,',
        'um vento leve que toca a pele,',
        'para lembrar que a vida inteira',
        'cabe no agora, simples e bela.'
    ]
    exibir_poema (*poema, autor="Autor desconhecido", ano="2026", tema="Vida Cotidiana")

if __name__ == "__main__" :
    main ()
