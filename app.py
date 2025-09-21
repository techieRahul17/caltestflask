import os
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()  # loads .env during local dev

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///dev.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)

@app.route('/')
def hello():
    return "Hello from Flask on Render!"

@app.route('/items', methods=['GET'])
def list_items():
    items = Item.query.all()
    return jsonify([{'id': i.id, 'name': i.name} for i in items])

@app.route('/items', methods=['POST'])
def create_item():
    data = request.get_json() or {}
    name = data.get('name')
    if not name:
        return {'error': 'name required'}, 400
    it = Item(name=name)
    db.session.add(it)
    db.session.commit()
    return {'id': it.id, 'name': it.name}, 201

if __name__ == '__main__':
    # For local dev only; Render will use gunicorn
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)
