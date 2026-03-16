# API de Produtos com Flask

Este projeto consiste em uma **API REST simples desenvolvida em Python utilizando Flask**, com o objetivo de praticar conceitos fundamentais de desenvolvimento backend e consumo de APIs utilizando o Postman.

A API permite realizar operações básicas de **CRUD (Create, Read, Update, Delete)** em uma lista de produtos.

---

## Funcionalidades

A API possui as seguintes operações:

* **Listar todos os produtos**
* **Buscar um produto por ID**
* **Criar um novo produto**
* **Atualizar um produto existente**
* **Excluir um produto**

Essas operações seguem o padrão de requisições HTTP utilizado em APIs REST.

---

## Tecnologias Utilizadas

* Python
* Flask
* JSON
* Postman
* Git e GitHub

---

## Estrutura do Projeto

```
api-produtos-flask
│
├── api.py
└── README.md
```

---

## Instalação

Clone o repositório:

```
git clone https://github.com/seuusuario/api-produtos-flask.git
```

Entre na pasta do projeto:

```
cd api-produtos-flask
```

Instale as dependências:

```
pip install -r requirements.txt
```

---

## Executando o Projeto

Para iniciar a API, execute:

```
python api.py
```

O servidor será iniciado em:

```
http://localhost:5000
```

---

## Endpoints da API

### Listar produtos

```
GET /produtos
```

Retorna todos os produtos cadastrados.

---

### Buscar produto por ID

```
GET /produtos/<id>
```

Retorna um produto específico.

---

### Criar produto

```
POST /produtos
```

Exemplo de JSON enviado no body:

```
{
 "id": 4,
 "nome": "Monitor",
 "preco": 900
}
```

---

### Atualizar produto

```
PUT /produtos/<id>
```

Exemplo de JSON:

```
{
 "nome": "Monitor Gamer",
 "preco": 1200
}
```

---

### Deletar produto

```
DELETE /produtos/<id>
```

Remove o produto da lista.

---

## Objetivo do Projeto

Este projeto foi desenvolvido com o objetivo de:

* Praticar conceitos de **API REST**
* Trabalhar com **requisições HTTP**
* Manipular **dados em JSON**
* Utilizar **Flask para desenvolvimento backend**
* Aprender a testar APIs com **Postman**
* Publicar projetos no **GitHub**

---

## Autor

Projeto desenvolvido para fins de estudo em **Python e desenvolvimento backend**.
