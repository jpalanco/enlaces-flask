from flask import Flask
import enlaces

app = Flask(__name__)
app.register_blueprint(enlaces.bp)

if __name__ == "__main__":
    app.run(port=5000)
