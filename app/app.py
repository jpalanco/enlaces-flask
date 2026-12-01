from flask import Flask
import enlaces
import cuentas
import facturas

app = Flask(__name__)
app.register_blueprint(enlaces.bp)
app.register_blueprint(cuentas.bp)
app.register_blueprint(facturas.bp)

if __name__ == "__main__":
    app.run(port=5000)
