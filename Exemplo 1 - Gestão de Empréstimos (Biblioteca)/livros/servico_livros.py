from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/livro/<id>')
def detalhes_livro(id):
    
    # Simula base de dados de livros
    catalogo = {"1": "Microservices 101", "2": "Flask for Beginners"}

    return jsonify({"id": id, "titulo": catalogo.get(id, "Desconhecido"), "disponivel": True})

if __name__ == "__main__":
    app.run(port=5001)