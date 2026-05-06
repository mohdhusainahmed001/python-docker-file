from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Python Docker app running on port 2000!"

if __name__ == "__main__":
    # IMPORTANT: host must be 0.0.0.0 for Docker
    app.run(host="0.0.0.0", port=2000)
