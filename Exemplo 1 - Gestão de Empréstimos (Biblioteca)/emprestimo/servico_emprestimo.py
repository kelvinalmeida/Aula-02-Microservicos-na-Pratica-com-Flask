import requests
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/solicitar/<user_id>/<book_id>')
def realizar_emprestimo(user_id, book_id):
    # Requisita dados dos outros microserviços (usuario e livro)
    user_data = requests.get(f'http://localhost:5002/usuario/{user_id}').json()
    book_data = requests.get(f'http://localhost:5001/livro/{book_id}').json()
    
    if user_data['status'] == "ativo" and book_data['disponivel']:
        return jsonify({
            "mensagem": f"Empréstimo do livro '{book_data['titulo']}' autorizado para {user_data['nome']}!"
        })
    return jsonify({"erro": "Empréstimo negado."}), 400

if __name__ == "__main__":
    app.run(port=5003)