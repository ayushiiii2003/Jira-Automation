from flask import Flask
from api.register import register_blueprint

app = Flask(__name__)

app.register_blueprint(register_blueprint)

@app.route("/api/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(debug=True)