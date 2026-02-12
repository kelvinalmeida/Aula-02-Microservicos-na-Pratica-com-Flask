from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/processar', methods=['POST'])
def pagar():
    dados = request.json
    # Simula a aprovação financeira
    return jsonify({"transacao_id": "999", "status": "aprovado", "valor": dados['total']})

if __name__ == "__main__":
    app.run(port=5003)