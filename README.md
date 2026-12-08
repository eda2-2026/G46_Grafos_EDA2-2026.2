# 🕸️Gerenciador de Tarefas com Grafos

O **Gráfico de Tarefas** é uma aplicação desenvolvida em Python e Streamlit para gerenciamento de tarefas utilizando a estrutura de dados **Grafo Não Direcionado**, representado por **Lista de Adjacência**.

O projeto foi desenvolvido com foco no estudo de Estruturas de Dados e Algoritmos (EDA2), aplicando conceitos de vértices, arestas, representação de grafos e Busca em Profundidade (DFS).

O link da apresentação está em [YouTube](https://youtu.be/NlTwP3UeSYg)
## 🎯 Objetivo

Desenvolver um sistema de gerenciamento de tarefas no qual cada tarefa é representada por um vértice e as relações entre elas são representadas por arestas.

A aplicação permite cadastrar tarefas, estabelecer conexões, remover elementos, visualizar a estrutura do grafo e executar o algoritmo DFS.

## ⚙️ Tecnologias utilizadas

- **Python 3** — implementação da estrutura de dados e dos algoritmos.
- **Streamlit** — desenvolvimento da interface web.
- **Graphviz** — representação visual dos grafos.
- **Git e GitHub** — versionamento e hospedagem do código.

## 🚀 Funcionalidades

### 1. Gerenciamento de tarefas
- Cadastro de tarefas.
- Identificação única para cada tarefa.
- Descrição e prioridade.
- Marcação de tarefas como concluídas.
- Remoção de tarefas.

### 2. Gerenciamento de relações
- Criação de conexões entre duas tarefas.
- Remoção de arestas.
- Verificação de relações existentes.
- Atualização automática da lista de adjacência.

### 3. Busca em Profundidade (DFS)
- Escolha do vértice inicial.
- Percurso do grafo em profundidade.
- Controle dos vértices visitados.
- Exibição da ordem de visita.
- Identificação de vértices não alcançados a partir do vértice inicial.

### 4. Visualização do grafo
- Representação gráfica dos vértices e arestas.
- Identificação das tarefas.
- Diferenciação visual entre tarefas concluídas e pendentes.
- Exibição da quantidade de vértices e arestas.

## 🧠 Estrutura de Dados

O projeto utiliza um **grafo não direcionado**, no qual as conexões entre os vértices não possuem orientação.

Isso significa que, se existe uma aresta entre A e B, também existe a conexão de B para A.

A representação escolhida foi a **Lista de Adjacência**, utilizando um dicionário Python para armazenar os vértices e seus respectivos vizinhos.

Exemplo:

```python
grafo = {
    1: [2, 3],
    2: [1, 4],
    3: [1, 4],
    4: [2, 3]
}
```

Representação:

```text
       1
      / \
     2   3
      \ /
       4
```

## 🔎 Algoritmo implementado

### Busca em Profundidade (DFS)

A DFS (*Depth-First Search*) é um algoritmo de busca que percorre um grafo explorando um caminho o máximo possível antes de retornar e explorar outros caminhos.

Neste projeto, a implementação utiliza uma **pilha (Stack)** para controlar a ordem de exploração dos vértices e um conjunto (`set`) para armazenar os vértices visitados.

**Complexidade:**

| Operação | Complexidade |
|---|---|
| Inserção de vértice | O(1) em média |
| Consulta de vizinhos | O(grau do vértice) |
| Inserção de aresta | O(grau do vértice) |
| Remoção de vértice | O(V + E) |
| Remoção de aresta | O(grau do vértice) |
| Busca DFS | O(V + E) |

Onde:
- **V:** quantidade de vértices.
- **E:** quantidade de arestas.

## 📁 Organização do projeto

```text
TaskGraph/
│
├── grafos/
│   ├── __init__.py
│   ├── grafo.py
│   └── algoritmos.py
│
├── tarefa.py
├── app.py
├── streamlit_app.py
├── testar_grafos.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Responsabilidade dos arquivos

| Arquivo | Descrição |
|---|---|
| `tarefa.py` | Define a classe Tarefa. |
| `grafos/grafo.py` | Implementa o grafo e suas operações. |
| `grafos/algoritmos.py` | Implementa a Busca em Profundidade (DFS). |
| `grafos/__init__.py` | Organiza as importações do pacote. |
| `streamlit_app.py` | Implementa a interface da aplicação. |
| `app.py` | Ponto de entrada alternativo. |
| `testar_grafos.py` | Executa os testes da estrutura e dos algoritmos. |
| `requirements.txt` | Lista as dependências do projeto. |

## 💻 Como executar o projeto

### Pré-requisitos

- Python 3 instalado.
- Git instalado.
- Graphviz instalado no sistema.

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Entrar na pasta

```bash
cd G46_Grafos_EDA2-2026.2
```

### 3. Criar o ambiente virtual

```bash
python3 -m venv .venv
```

### 4. Ativar o ambiente virtual

No macOS ou Linux:

```bash
source .venv/bin/activate
```

No Windows:

```bash
.venv\Scripts\activate
```

### 5. Instalar as dependências

```bash
pip install -r requirements.txt
```

No macOS, caso ainda não tenha o Graphviz instalado:

```bash
brew install graphviz
```

### 6. Executar os testes

```bash
python testar_grafos.py
```

### 7. Iniciar a aplicação

```bash
streamlit run streamlit_app.py
```

A aplicação será disponibilizada localmente pelo Streamlit, geralmente em:

```text
http://localhost:8501
```

## 🧪 Testes

O arquivo `testar_grafos.py` verifica:

- Inserção de vértices.
- Inserção de arestas.
- Relações bidirecionais.
- Quantidade de vértices e arestas.
- Execução da DFS.
- Remoção de arestas.
- Remoção de vértices.

## 📚 Conceitos de EDA2 aplicados

- Teoria dos Grafos.
- Grafos não direcionados.
- Vértices e arestas.
- Lista de adjacência.
- Estruturas de dados auxiliares: pilha e conjunto.
- Busca em Profundidade (DFS).
- Complexidade de algoritmos.

## 👩‍💻 Desenvolvimento

Projeto acadêmico desenvolvido para aplicação prática dos conceitos de Estruturas de Dados e Algoritmos II (EDA2), utilizando Python e Streamlit.

---

**Gráfico de Tarefas — Conectando tarefas por meio de grafos.**
