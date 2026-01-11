# 🖧 Simulador de Redes (Python + C)

## 📌 Visão geral
Este projeto é um **simulador de redes local** desenvolvido em **Python** e **C**, com foco em demonstrar a **integração entre linguagens** usando `ctypes`, organização de código e consciência de **segurança**.

A aplicação permite criar **hosts** e **servidores** por meio de uma interface gráfica (Tkinter), armazenar os dados localmente e listá-los posteriormente.

> Projeto educacional e de portfólio. **Não indicado para uso em produção.**

---

## 🎯 Objetivos
- Demonstrar integração **Python ↔ C** (`ctypes`)
- Trabalhar com **bibliotecas compartilhadas** compiladas localmente (`.so`)
- Exercitar **organização de projeto** e versionamento
- Identificar e **corrigir vulnerabilidades simples** (ex.: buffer overflow)

---

## 🛠️ Tecnologias
- **Python 3**
- **C**
- `ctypes`
- **Tkinter** (GUI)
- **Pillow** (imagens)

---

## 📁 Estrutura do projeto
```
simulador-de-rede/
├── app.py
├── requirements.txt
├── README.md
├── lib/
│   └── simulador.c
└── templates/
    ├── server.png
    └── host.png
```

> O arquivo `.so` **não é versionado** e deve ser compilado localmente.

---

## ⚙️ Instalação

### 1️⃣ Clonar o repositório
```bash
git clone https://github.com/Knyzz02/simulador-de-rede.git
cd simulador-de-rede
```

### 2️⃣ Criar e ativar ambiente virtual
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Instalar dependências
```bash
pip install -r requirements.txt
```

---

## 🔨 Compilando a biblioteca C
Dentro da pasta `lib/`:

```bash
gcc -shared -fPIC simulador.c -o simulador.so
```

Depois, ajuste no `app.py` o **nome ou caminho** da biblioteca caso necessário.

---

## ▶️ Execução
Na raiz do projeto:

```bash
python app.py
```

---

## 🔐 Segurança
Este projeto possui **escopo local**.

Versões iniciais continham vulnerabilidades simples (ex.: uso inseguro de `strcpy`), que foram **identificadas e corrigidas** nesta versão.

O impacto de falhas é limitado ao ambiente local, sem exposição direta à internet.

---

## 🚧 Status do projeto
- **v1.0(versão posterior)** – versão inicial funcional
- **v2.0(esta versão)** – foco em segurança, validação de entradas e organização interna

---

## 👤 Autor
**Knyzz02**  
Estudante e pesquisador de segurança da informação, C, Python e engenharia reversa.

---

## 📜 Licença
Uso educacional e de estudo.

