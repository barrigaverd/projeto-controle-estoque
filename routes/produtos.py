from lib2to3.pytree import convert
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
    json_data = request.get_json()
    convert_json = produto_shema.load(json_data)

    db.session.add(convert_json)
    db.session.commit()

    return jsonify(convert_json), 201