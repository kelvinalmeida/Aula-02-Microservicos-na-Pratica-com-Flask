from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/sapatos')
def listar_sapatos():
    # Retorna o catálogo dos sapatos.
    return jsonify([
        {"id": "s1", "modelo": "Tênis Runner", "preco": 299.90},
        {"id": "s2", "modelo": "Bota Couro", "preco": 450.00}
    ])

if __name__ == "__main__":
    app.run(port=5001)