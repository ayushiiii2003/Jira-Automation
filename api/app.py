from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from api.register import register_blueprint

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

app.register_blueprint(register_blueprint)

if __name__ == '__main__':
    app.run(debug=True)