class Grafo:

    def __init__(self):
        self.adjacencias = {}
        self.tarefas = {}

    # Adicionar vértice
    def adicionar_vertice(self, tarefa):

        identificador = tarefa.identificador

        if identificador in self.adjacencias:
            raise ValueError("Tarefa já cadastrada.")

        self.adjacencias[identificador] = []
        self.tarefas[identificador] = tarefa

    # Remover vértice
    def remover_vertice(self, identificador):

        if identificador not in self.adjacencias:
            return False

        for vizinhos in self.adjacencias.values():

            if identificador in vizinhos:
                vizinhos.remove(identificador)

        del self.adjacencias[identificador]
        del self.tarefas[identificador]

        return True

    # Adicionar aresta
    def adicionar_aresta(self, id_a, id_b):

        if id_a not in self.adjacencias:
            raise ValueError("Primeira tarefa não existe.")

        if id_b not in self.adjacencias:
            raise ValueError("Segunda tarefa não existe.")

        if id_a == id_b:
            raise ValueError("Não pode conectar uma tarefa a ela mesma.")

        if id_b in self.adjacencias[id_a]:
            return False

        self.adjacencias[id_a].append(id_b)
        self.adjacencias[id_b].append(id_a)

        return True

    # Remover aresta
    def remover_aresta(self, id_a, id_b):

        if id_a not in self.adjacencias:
            return False

        if id_b not in self.adjacencias:
            return False

        if id_b not in self.adjacencias[id_a]:
            return False

        self.adjacencias[id_a].remove(id_b)
        self.adjacencias[id_b].remove(id_a)

        return True

    # Listar tarefas
    def listar_vertices(self):
        return list(self.tarefas.values())

    # Obter vizinhos
    def obter_vizinhos(self, identificador):

        if identificador not in self.adjacencias:
            raise ValueError("Vértice não encontrado.")

        return list(self.adjacencias[identificador])

    # Quantidade de vértices
    def quantidade_vertices(self):
        return len(self.adjacencias)

    # Quantidade de arestas
    def quantidade_arestas(self):

        total = sum(
            len(vizinhos)
            for vizinhos in self.adjacencias.values()
        )

        return total // 2

    # Limpar grafo
    def limpar(self):
        self.adjacencias.clear()
        self.tarefas.clear()