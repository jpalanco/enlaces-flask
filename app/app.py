from flask import Flask
import enlaces
import miniaturas

app = Flask(__name__)
app.register_blueprint(enlaces.bp)
app.register_blueprint(miniaturas.bp)

if __name__ == "__main__":
    app.run(port=5000)
