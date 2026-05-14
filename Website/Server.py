from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():

    return "REST Server Running"


@app.route('/add', methods=['GET', 'POST'])
def add():

    if request.method == 'GET':

        return "Use POST request with JSON data"


    data = request.get_json()

    a = data['a']
    b = data['b']

    result = a + b

    return jsonify({'result': result})


if __name__ == '__main__':

    app.run()