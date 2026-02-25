
class User:
    """
    Criação de uma classe base para conectar com meu banco de dados
    """
    def __init__(self,name,email,id=None):
        self.id=id
        self.name=name
        self.email=email
    