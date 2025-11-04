from flask import Blueprint, jsonify, request
from models import Produto, ProdutoSchema
from extensions import db

produto_bp = Blueprint('produto', __name__, url_prefix='/produtos')
produto_shema = ProdutoSchema()
produtos_shema = ProdutoSchema(many=True)


@produto_bp.routes("", methods = ["GET"])
def listar_produtos():
    produtos = Produto.query.all() #objeto
    
    lista_dic_produtos = produtos_shema.dump(produtos) #transforma em dicionario

    return jsonify(lista_dic_produtos) #converte dicionario para json e retonra o json

@produto_bp.routes("", methods = ["POST"])
def cadastrar_produto():
    json_data = request.get_json() #pega o json vindo do html e converte em dicionario
    novo_produto_objeto = produto_shema.load(json_data) #

    db.session.add(novo_produto_objeto)
    db.session.commit()

    novo_produto_dict = produto_shema.dump(novo_produto_objeto)

    return jsonify(novo_produto_dict), 201#converte dicionario para json e retonra o json mais o codiogo de sucesso create

@produto_bp.routes("<int:id>", methods=["GET"])
def buscar_produto_por_id(id):
    produto = Produto.query.get_or_404(id)#pego o objeto produto
    produto_dict = produto_shema.dump(produto)#transformo em dictionary python
    return jsonify(produto_dict)#converto em json e retorno

@produto_bp.routes("<int:id>", methods=["PUT"])
def atualizar_produto(id):
    produto_do_banco = Produto.query.get_or_404(id)#objeto vindo do db sem atualizar
    
    produto_novo_dict = request.get_json()#converte json para dict vindo do html
    novo_produto_objeto = produto_shema.load(produto_novo_dict, instance=produto_do_banco) 
    #pego os dados do DB e atualizo com os dados vindo do html
    
    db.session.commit()
    produto_dict = produto_shema.dump(novo_produto_objeto)

    return jsonify(produto_dict), 200

@produto_bp.routes("<int:id>", methods=["DELETE"])
def deletar_produto(id):
    produto_do_banco = Produto.query.get_or_404(id)
    db.session.delete(produto_do_banco)
    db.session.commit()

    return "", 204