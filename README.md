## Aplicativo de Controle de Despesas Pessoais

Este projeto faz parte do **Curso de Letramento Digital em Python** e tem como objetivo registrar e analisar despesas pessoais de forma simples utilizando Python.

### 📌 Funcionalidades

O aplicativo permite:

* Adicionar despesa com **categoria, valor, data e descrição**
* Listar despesas dentro de um **intervalo de datas**
* Calcular **total gasto por categoria**
* Mostrar a **categoria com maior gasto**
* Gerar **relatório mensal**
* Exibir um **gráfico simples em texto**
* Exportar dados para **arquivo CSV**

### 🛠️ Tecnologias Utilizadas

* **Python**
* **Pandas** (para gerar o arquivo CSV)
* **Datetime** (manipulação de datas)

### ▶️ Como Executar

Certifique-se de ter o **Python 3** instalado.

Instale o **pandas**, caso não tenha:

```bash
pip install pandas
```

Depois, basta rodar:

```bash
python nome_do_arquivo.py
```

### 📄 Estrutura de Dados Utilizada

As despesas são armazenadas como uma lista de dicionários:

```python
[
    {"data": datetime(...), "categoria": "Alimentação", "valor": 50.00, "descricao": "Supermercado"},
    {"data": datetime(...), "categoria": "Transporte", "valor": 12.50, "descricao": "Ônibus"}
]
```

### 🎯 Objetivo do Projeto

Praticar:

* Estruturas de dados (listas e dicionários)
* Funções
* Manipulação de datas
* Exportação de dados
* Criação de relatórios simples