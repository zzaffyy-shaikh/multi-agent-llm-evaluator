from flask import Flask, render_template, request
from api.rag_blueprint import rag_api

app = Flask(__name__)
app.register_blueprint(rag_api, url_prefix="/api")

# A simple interactive UI for your RAG system
@app.route('/')
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)