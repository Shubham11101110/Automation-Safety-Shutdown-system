from flask import Flask, render_template
from sensors import read_sensors
app = Flask(__name__)

@app.route('/')
def index():
    data = read_sensors()
    return render_template('index.html', data=data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
