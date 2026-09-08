class PessoaAdulta:
    def __init__(self,nome,idade):
        self.nome = nome
        self.idade = idade   

        pessoa = PessoaAdulta("Geraldo", "17")

        print(pessoa.nome)
        print(pessoa.idade)