from flask import Flask
from extensions import db
from routes.produtos import produto_bp
from routes.home import home_bp

app = Flask(__name__)

app.register_blueprint(home_bp)
app.register_blueprint(produto_bp)

db.init_app(app)