from flask import Flask, render_template, jsonify

# Se crea la aplicación web principal
app = Flask(__name__)


# Ruta principal del servicio
@app.route("/")
def home():
    return render_template("index.html")


# Ruta de verificación de estado del servicio
# Sirve para comprobar que la aplicación está funcionando
@app.route("/health")
def health():
    return jsonify(
        status="ok",
        service="telematica-cloud-service",
        message="Servicio funcionando correctamente"
    )


# Ejecución local de la aplicación
# En producción Docker usará Gunicorn, no este servidor de desarrollo
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
