def busca_profundidade(grafo, inicio):
    visitados = set()
    ordem = []
    pilha = [inicio]

    while pilha:
        atual = pilha.pop()

        if atual in visitados:
            continue

        visitados.add(atual)
        ordem.append(atual)

        vizinhos = sorted(
            grafo.adjacencias[atual],
            reverse=True
        )

        for vizinho in vizinhos:
            if vizinho not in visitados:
                pilha.append(vizinho)

    return ordem