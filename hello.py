# Create a minimal Flask app so the agent has context
mkdir -p api
touch api/__init__.py
cat > api/app.py << 'EOF'
from flask import Flask

app = Flask(__name__)

@app.route("/api/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(debug=True)
EOF

git add .
git commit -m "chore: initial project structure"
git push origin main