from flask import Flask, jsonify
import math

app = Flask(__name__)


@app.route("/factorial/<int:n>", methods=["GET"])
def factorial(n):
    resultado = math.factorial(n)
    etiqueta = "par" if n % 2 == 0 else "impar"

    respuesta = {
        "numero": n,
        "factorial": resultado,
        "paridad_factorial": etiqueta
    }

    return jsonify(respuesta), 200


if __name__ == "__main__":
    app.run(debug=True)
