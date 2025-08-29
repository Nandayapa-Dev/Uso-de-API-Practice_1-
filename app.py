from flask import Flask, render_template, request, jsonify
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/health')
def health():
    return jsonify({'status': 'ok', 'message': 'Flask app is running'})

@app.route('/api/hello')
def hello():
    day = request.args.get('day', '1')
    month = request.args.get('month', '5')
    year = request.args.get('year', '1991')

    day = int(day)
    month = int(month)
    year = int(year)

    ## Devolver el año del usuario del año actual
    current_year = datetime.datetime.now().year

    return jsonify({
        'message': f'Hello {day}/{month}/{year}!',
        'day': day,
        'month': month,
        'year': year,
        'age': current_year - year
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)