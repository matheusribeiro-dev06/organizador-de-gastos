# 💰 Organizador de Gastos em Python

Um programa simples em Python que lê o seu arquivo `gastos.csv`, organiza os gastos por categoria e mostra o total de cada uma. Assim você descobre para onde seu dinheiro está indo. 📊

---

## 🧠 O que o projeto faz

- Lê os gastos que você anotou no arquivo `gastos.csv`
- Agrupa tudo por categoria
- Mostra no terminal o total gasto em cada categoria e o total geral

---

## 🗂️ Arquivos do projeto

| Arquivo | Para que serve |
|---|---|
| `organizador.py` | Código principal do programa |
| `gastos.csv` | Onde você coloca os seus gastos |
| `README.md` | Este guia |

---

## 🏷️ Categorias

| Categoria | Exemplos |
|---|---|
| 🍔 Alimentação | Restaurante, mercado, delivery |
| 🚗 Transporte | Uber, gasolina, ônibus |
| 🎬 Lazer | Cinema, streaming, passeios |
| 🛍️ Compras | Roupas, eletrônicos, presentes |
| 📦 Outros | Todo o resto |

---

## 🚀 Como usar (passo a passo para iniciantes)

### 1. Instale o Python

1. Acesse [python.org/downloads](https://www.python.org/downloads/) e baixe a versão mais recente.
2. Abra o instalador e **marque a opção "Add Python to PATH"** antes de clicar em *Install*.
3. Para conferir, abra o terminal (no Windows, procure por **Prompt de Comando**) e digite:

```bash
python --version
```

Se aparecer algo como `Python 3.x.x`, está tudo certo! ✅

### 2. Baixe o projeto

- Clique no botão verde **Code** aqui no GitHub e depois em **Download ZIP**.
- Extraia o ZIP em uma pasta do seu computador.

### 3. Abra o terminal dentro da pasta do projeto

No terminal, entre na pasta onde você extraiu os arquivos:

```bash
cd caminho/da/pasta/organizador-de-gastos
```

> 💡 **Dica:** no Windows, abra a pasta no Explorador de Arquivos, clique na barra de endereço, digite `cmd` e aperte Enter. O terminal já abre na pasta certa.

### 4. Instale a biblioteca necessária

```bash
pip install pandas
```

### 5. Preencha o seu `gastos.csv`

Abra o arquivo `gastos.csv` em um editor de texto (ou no Excel) e adicione os seus gastos, uma linha por gasto. Veja o exemplo na próxima seção.

### 6. Rode o programa

```bash
python organizador.py
```

Pronto! O resultado aparece no terminal. 

---

## 📄 Exemplo do `gastos.csv`

```csv
data,descricao,valor,categoria
2026-11-01,Almoço no restaurante,45.90,Alimentação
2026-11-03,Uber para o trabalho,23.50,Transporte
2026-11-05,Netflix,55.90,Lazer
2026-11-08,Tênis novo,199.90,Compras
2026-11-10,Supermercado,312.45,Alimentação
2026-11-12,Conta de luz,150.00,Outros
```

> ⚠️ Use **ponto** como separador decimal (`45.90`, e não `45,90`).

---

## 🖥️ Exemplo do resultado no terminal

```text
===== RESUMO DE GASTOS =====

Alimentação : R$ 358,35
Transporte  : R$ 23,50
Lazer       : R$ 55,90
Compras     : R$ 199,90
Outros      : R$ 150,00

----------------------------
TOTAL       : R$ 787,65
```

---

## 🛠️ Tecnologias usadas

- 🐍 **Python 3**
- 🐼 **pandas** para ler e organizar os dados
- 📑 **CSV** como formato do arquivo de gastos

---

## ❓ Problemas comuns

- **`python` não é reconhecido:** reinstale o Python marcando *Add Python to PATH*.
- **`FileNotFoundError`:** confira se o terminal está dentro da pasta do projeto e se o `gastos.csv` está nela.
- **Valores estranhos no resultado:** verifique se usou ponto (e não vírgula) nos valores.

---

## 📬 Contribuindo

Sugestões e melhorias são bem-vindas! Abra uma *issue* ou envie um *pull request*. 💙
