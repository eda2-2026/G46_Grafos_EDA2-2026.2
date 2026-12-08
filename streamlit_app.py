import streamlit as st

from tarefa import Tarefa
from grafos import Grafo, busca_profundidade


st.set_page_config(
    page_title="Gráfico de Tarefas",
    page_icon="🕸️",
    layout="wide"
)

# Inicialização
if "grafo" not in st.session_state:
    st.session_state.grafo = Grafo()

if "proximo_id" not in st.session_state:
    st.session_state.proximo_id = 1

grafo = st.session_state.grafo

st.title("🕸️ Gráfico de Tarefas")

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

    import graphviz

    st.subheader("Visualização do grafo")

    if not grafo.tarefas:
        st.info("Cadastre tarefas para visualizar o grafo.")

    else:
        # Criando um grafo visual não direcionado
        desenho = graphviz.Graph(
            name="TaskGraph",
            engine="neato"
        )

        desenho.attr(
            overlap="false",
            splines="true",
            bgcolor="transparent"
        )

        desenho.attr(
            "node",
            shape="circle",
            style="filled",
            fontname="Arial",
            fontsize="10",
            width="1.5",
            height="1.5"
        )

        # Adicionando os vértices
        for identificador, tarefa in grafo.tarefas.items():

            cor = "#90EE90" if tarefa.concluida else "#87CEEB"

            desenho.node(
                str(identificador),
                label=(
                    f"#{identificador}\n"
                    f"{tarefa.nome}\n"
                    f"Prioridade: {tarefa.prioridade}"
                ),
                fillcolor=cor
            )

        # Adicionando as arestas
        for origem, vizinhos in grafo.adjacencias.items():

            for destino in vizinhos:

                # Evita desenhar a mesma aresta duas vezes
                if origem < destino:

                    desenho.edge(
                        str(origem),
                        str(destino)
                    )

        # Exibindo o grafo
        st.graphviz_chart(
            desenho.source,
            use_container_width=True
        )

        st.divider()

        # Indicadores
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Vértices",
            grafo.quantidade_vertices()
        )

        col2.metric(
            "Arestas",
            grafo.quantidade_arestas()
        )

        col3.metric(
            "Tarefas concluídas",
            sum(
                1 for tarefa in grafo.tarefas.values()
                if tarefa.concluida
            )
        )

        st.caption(
            "Verde: tarefa concluída | Azul: tarefa pendente"
        )
