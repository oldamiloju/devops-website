from flask import Flask

app = Flask(__name__)


@app.route('/')
def index():
    return 'Docker practice'


if __name__ == '__main__':
    # Listen on all interfaces so the container can be reached from the host
    app.run(host='0.0.0.0', port=5000)
