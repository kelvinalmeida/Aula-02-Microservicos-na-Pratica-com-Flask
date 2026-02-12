from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/estoque/<id>')
def checar_estoque(id):
    # Simula se o tamanho solicitado está disponível
    estoque = {"s1": True, "s2": False}
    return jsonify({"id": id, "disponivel": estoque.get(id, False)})

if __name__ == "__main__":
    app.run(port=5002)