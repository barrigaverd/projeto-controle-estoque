from flask import Blueprint, jsonify, request
from models import Produto, ProdutoSchema
from extensions import db

produto_bp = Blueprint('produto', __name__, url_prefix='/produtos')
produto_shema = ProdutoSchema()
produtos_shema = ProdutoSchema(many=True)


@produto_bp.routes("", methods = ["GET"])
def listar_produtos():
    produtos = Produto.query.all()
    
    lista_dic_produtos = produtos_shema.dump(produtos)

    return jsonify(lista_dic_produtos)

@produto_bp.routes("", methods = ["POST"])
def cadastrar_produto():
    convert_json = request.get_json()

    novo_produto = Produto(
        nome = convert_json["nome"],
        categoria = convert_json["categoria"],
        quantidade = convert_json["quantidade"],
        preco_custo = convert_json["preco_custo"],
        preco_venda = convert_json["preco_venda"]
    )

    db.session.add(novo_produto)
    db.session.commit()

    lista_dic_produtos = produto_shema.load(novo_produto)

    return jsonify(lista_dic_produtos), 201