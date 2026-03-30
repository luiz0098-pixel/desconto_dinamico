from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)
@app.route('/')
def principal():
    dados = {
        "msg":"API esta Online 🛜",
        "status":"sucess"
    }
    return jsonify(dados), 200

@app.route('/desconto_dinamico' , methods=['POST'])
def desconto_dinamico():
    try:
        dados_entrada = request.get_json()
        print(f"Entrada:{dados_entrada}")
        valor_original = float(dados_entrada["valor_original"])
        desconto = 0
        cupom_primeira = dados_entrada["cupom_primeira"].upper()

        if valor_original <= 100:
            desconto = 0
        elif valor_original > 500:
            desconto = valor_original * (10/100)
        else:
            desconto = valor_original * (5/100)

        if cupom_primeira == "TRUE" and (valor_original > 50):
            desconto = desconto + 25


        valor_final = valor_original - desconto
        data_verificacao = datetime.today().isoformat()

        dados= {
            "data_processamento":data_verificacao,
            "valor_original":valor_original,
            "valor_desconto":desconto,
            "valor_final":valor_final


        }
        return jsonify(dados), 200
    except Exception as e:
        return jsonify({"msg":str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5002, host='0.0.0.0')