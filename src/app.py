from flask import Flask, request
app = Flask(__name__)


@app.route('/')
def halo():
    return 'HALO'

@app.route('/circle_area', methods=['GET'])
def area():
    try:
        r = float(request.args.get('r'))

    except (TypeError, ValueError):
        return 'r should be a number'
    return str(3.1415*r)

if __name__ == '__main__':
    app.run(debug=True, port=8080)







