import requests
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/comprar/<id>', methods=['GET'])
def finalizar_pedido(id):
    # 1. Verifica disponibilidade no Estoque (Porta 5002)
    tem_no_estoque = requests.get(f'http://localhost:5002/estoque/{id}').json()
    
    if not tem_no_estoque['disponivel']:
        return jsonify({"erro": "Sapato fora de estoque"}), 400

    # 2. Processa o Pagamento (Porta 5003) enviando o valor fixo
    pagamento = requests.post('http://localhost:5003/processar', json={"total": 299.90}).json()
    
    return jsonify({
        "status": "Pedido Finalizado!",
        "detalhes": pagamento
    })

if __name__ == "__main__":
    app.run(port=5004)