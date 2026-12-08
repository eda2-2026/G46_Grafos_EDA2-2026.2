import streamlit as st

from tarefa import Tarefa
from grafos import Grafo, busca_profundidade


st.set_page_config(
    page_title="TaskGraph",
    page_icon="🕸️",
    layout="wide"
)

# Inicialização
if "grafo" not in st.session_state:
    st.session_state.grafo = Grafo()

if "proximo_id" not in st.session_state:
    st.session_state.proximo_id = 1

grafo = st.session_state.grafo

st.title("🕸️ TaskGraph")

st.caption(
    "Gerenciador de tarefas usando grafos não direcionados."
)

aba_tarefas, aba_relacoes, aba_dfs, aba_visualizacao = st.tabs(
    ["Tarefas", "Relações", "Busca DFS", "Visualização"]
)


# ABA 1 - TAREFAS
with aba_tarefas:

    st.subheader("Cadastrar tarefa")

    with st.form("form_tarefa"):

        nome = st.text_input("Nome")
        descricao = st.text_area("Descrição")
        prioridade = st.selectbox(
            "Prioridade",
            [1, 2, 3, 4, 5],
            index=2
        )

        enviar = st.form_submit_button("Cadastrar")

        if enviar:

            if nome.strip():

                tarefa = Tarefa(
                    st.session_state.proximo_id,
                    nome,
                    descricao,
                    prioridade
                )

                grafo.adicionar_vertice(tarefa)

                st.session_state.proximo_id += 1

                st.success("Tarefa cadastrada!")

            else:
                st.error("Informe o nome da tarefa.")

    st.divider()

    st.subheader("Tarefas cadastradas")

    for tarefa in grafo.listar_vertices():

        col1, col2, col3 = st.columns([5, 2, 1])

        with col1:
            st.write(
                f"**#{tarefa.identificador} - {tarefa.nome}**"
            )
            st.caption(tarefa.descricao)

        with col2:
            tarefa.concluida = st.checkbox(
                "Concluída",
                value=tarefa.concluida,
                key=f"status_{tarefa.identificador}"
            )

        with col3:
            if st.button(
                "🗑️",
                key=f"remover_{tarefa.identificador}"
            ):
                grafo.remover_vertice(tarefa.identificador)
                st.rerun()


# ABA 2 - RELAÇÕES
with aba_relacoes:

    st.subheader("Criar relação entre tarefas")

    ids = list(grafo.tarefas.keys())

    if len(ids) >= 2:

        nomes = {
            i: f"#{i} - {grafo.tarefas[i].nome}"
            for i in ids
        }

        id_a = st.selectbox(
            "Tarefa A",
            ids,
            format_func=lambda x: nomes[x]
        )

        opcoes = [i for i in ids if i != id_a]

        id_b = st.selectbox(
            "Tarefa B",
            opcoes,
            format_func=lambda x: nomes[x]
        )

        if st.button("Conectar"):

            if grafo.adicionar_aresta(id_a, id_b):
                st.success("Relação criada!")
            else:
                st.warning("Essa relação já existe.")

    else:
        st.info("Cadastre pelo menos duas tarefas.")

    st.divider()

    st.subheader("Relações existentes")

    for origem, vizinhos in grafo.adjacencias.items():

        for destino in vizinhos:

            if origem < destino:

                st.write(
                    f"#{origem} ↔ #{destino}"
                )

                if st.button(
                    "Remover relação",
                    key=f"aresta_{origem}_{destino}"
                ):
                    grafo.remover_aresta(origem, destino)
                    st.rerun()


# ABA 3 - DFS
with aba_dfs:

    st.subheader("Busca em profundidade")

    if grafo.tarefas:

        ids = list(grafo.tarefas.keys())

        inicio = st.selectbox(
            "Vértice inicial",
            ids,
            format_func=lambda x:
                f"#{x} - {grafo.tarefas[x].nome}"
        )

        if st.button("Executar DFS"):

            percurso = busca_profundidade(grafo, inicio)

            st.success("Busca concluída!")

            resultado = [
                f"#{i} ({grafo.tarefas[i].nome})"
                for i in percurso
            ]

            st.write(" → ".join(resultado))

            nao_visitados = [
                i for i in ids
                if i not in percurso
            ]

            if nao_visitados:
                st.warning(
                    "Existem vértices desconectados: "
                    + ", ".join(map(str, nao_visitados))
                )

    else:
        st.info("Cadastre tarefas primeiro.")


# ABA 4 - VISUALIZAÇÃO
with aba_visualizacao:

    st.subheader("Lista de adjacência")

    for identificador, vizinhos in grafo.adjacencias.items():

        nome = grafo.tarefas[identificador].nome

        lista = [
            f"#{v} ({grafo.tarefas[v].nome})"
            for v in sorted(vizinhos)
        ]

        st.code(
            f"#{identificador} ({nome}) → "
            f"{', '.join(lista) if lista else 'sem vizinhos'}"
        )

    st.divider()

    col1, col2 = st.columns(2)

    col1.metric(
        "Vértices",
        grafo.quantidade_vertices()
    )

    col2.metric(
        "Arestas",
        grafo.quantidade_arestas()
    )