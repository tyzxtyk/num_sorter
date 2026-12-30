from flask import Flask, render_template, request, jsonify
from sorter import ALGORITHMS
from db import init_db, save_run, get_runs

app = Flask(__name__)
init_db()

@app.route("/api/sort", methods=["POST"])
def api_sort():
    data = request.get_json()
    try:
        numbers = [int(t) for t in data["numbers"].replace(",", " ").split()]
        algo = data["algo"]
        if algo not in ALGORITHMS:
            return jsonify({"error": f"Unknown algorithm: {algo}"}), 400
        result = ALGORITHMS[algo](numbers)
        save_run(algo, numbers, result)
        return jsonify({"result": result})
    except (ValueError, KeyError):
        return jsonify({"error": "Please enter numbers separated by spaces or commas"}), 400
    
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    numbers_text = ""
    algo = "builtin"

    if request.method == "POST":
        numbers_text = request.form.get("numbers", "")
        algo = request.form.get("algo", "builtin")
        try:
            numbers = [int(t) for t in numbers_text.replace(",", " ").split()]
            if algo not in ALGORITHMS:
                error = f"Unknown algorithm: {algo}"
            else:
                sorted_nums = ALGORITHMS[algo](numbers)      
                result = " ".join(str(n) for n in sorted_nums)
                save_run(algo, numbers, sorted_nums)
        except ValueError:
            error = "Please enter numbers separated by spaces or commas"

    return render_template(
        "index.html",
        algorithms=list(ALGORITHMS.keys()),
        selected_algo=algo,
        numbers_text=numbers_text,
        result=result,
        error=error,
        history=get_runs(limit=5),
    )

if __name__ == "__main__":
    app.run(debug=True)