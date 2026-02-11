from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/usuario/<id>')
def status_usuario(id):
    # Simula verificação de situação do aluno
    return jsonify({"id": id, "nome": "Aluno Exemplo", "status": "ativo"})

if __name__ == "__main__":
    app.run(port=5002)