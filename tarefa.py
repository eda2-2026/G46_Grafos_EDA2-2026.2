class Tarefa:
    def __init__(self, identificador, nome, descricao="", prioridade=3):
        if not nome.strip():
            raise ValueError("O nome não pode ficar vazio.")

        if prioridade not in range(1, 6):
            raise ValueError("Prioridade deve ser de 1 a 5.")

        self.identificador = identificador
        self.nome = nome.strip()
        self.descricao = descricao.strip()
        self.prioridade = prioridade
        self.concluida = False

    def __str__(self):
        status = "Concluída" if self.concluida else "Pendente"
        return (
            f"{self.identificador} - {self.nome} "
            f"(Prioridade {self.prioridade}) [{status}]"
        )