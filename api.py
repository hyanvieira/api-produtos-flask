from flask import Flask, jsonify, request

app = Flask(__name__)

produtos = [
    {"id": 1, "nome": "Notebook", "preco": 3500 },
    {"id": 2, "nome": "Mouse", "preco": 80 },
    {"id": 3, "nome": "Teclado", "preco": 150 }
]


#Rota inicial
@app.route('/')
def home():
    return "API de Produtos funcionando"


#Ver todos os produtos
@app.route('/produtos', methods=['GET'])
def ver_produtos():
    return jsonify(produtos)

# Ver produto por ID
@app.route('/produtos/<int:id>', methods=['GET'])
def ver_produto_por_id(id):
    for produto in produtos:
        if produto['id'] == id:
            return jsonify(produto)

# Editar produto por ID
@app.route('/produtos/<int:id>', methods=['PUT'])
def editar_produto_por_id(id):
    produto_alterado = request.get_json()
    for indice, produto in enumerate(produtos):
        if produto.get('id') == id:
            produtos[indice].update(produto_alterado)
            return jsonify(produtos[indice])




# Criar produto
@app.route('/produtos', methods=['POST'])
def adicionar_produto():
    novo_produto = request.get_json()
    produtos.append(novo_produto)
    return jsonify(novo_produto)


# Excluir
@app.route('/produtos/<int:id>', methods=['DELETE'])
def excluir_produto(id):
    for indice, produto in enumerate(produtos):
        if produto.get('id') == id:
            del produtos[indice]
    return jsonify(produtos)        



if __name__ == '__main__':
    app.run(port=5000, host='localhost', debug=True)

