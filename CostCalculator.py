# request: {"costs": [12.50, 8.00, 15.00]}
# response: {"total_expenditure": 35.50}
# can total each movie cost in one day --> day total
# can total each day cost in on week --> week total

from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route('/calculate_cost', methods = ['POST'])
def calc_cost_total():
    data = request.get_json()

    if not data or 'costs' not in data:
        return jsonify({"error": "No data provided or invalid format"}, 400)
    
    costs = data.get('costs', [])

    try:
        total = sum(float(c) for c in costs if c is not None)
        return jsonify({"total_expenditure": round(total, 2)})
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid data type in costs list"})

if __name__ == '__main__':
    app.run(port=5007, debug=True)