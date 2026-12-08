from tarefa import Tarefa
from grafos import Grafo, busca_profundidade


def executar_testes():

    grafo = Grafo()

    # Criando vértices
    tarefas = [
        Tarefa(1, "Pesquisar"),
        Tarefa(2, "Escrever"),
        Tarefa(3, "Revisar"),
        Tarefa(4, "Entregar"),
        Tarefa(5, "Estudar")
    ]

    for tarefa in tarefas:
        grafo.adicionar_vertice(tarefa)

    # Criando arestas
    grafo.adicionar_aresta(1, 2)
    grafo.adicionar_aresta(1, 3)
    grafo.adicionar_aresta(2, 4)
    grafo.adicionar_aresta(3, 4)

    assert grafo.quantidade_vertices() == 5
    assert grafo.quantidade_arestas() == 4

    # Verificando relação de mão dupla
    assert 1 in grafo.obter_vizinhos(2)

    # Executando DFS
    percurso = busca_profundidade(grafo, 1)

    assert set(percurso) == {1, 2, 3, 4}
    assert 5 not in percurso

    # Removendo aresta
    assert grafo.remover_aresta(1, 3)

    # Removendo vértice
    assert grafo.remover_vertice(4)

    assert 4 not in grafo.adjacencias

    print("Todos os testes passaram!")
    print("DFS:", percurso)


if __name__ == "__main__":
    executar_testes()