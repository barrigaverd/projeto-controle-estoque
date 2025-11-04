from extensions import db, ma


class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    categoria = db.Column(db.String(100))
    quantidade = db.Column(db.Integer)
    preco_custo = db.Column(db.Numeric(10, 2))
    preco_venda = db.Column(db.Numeric(10, 2))

class ProdutoSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        fields = ("id", "nome", "categoria", "quantidade", "preco_custo", "preco_venda")
        model = Produto
