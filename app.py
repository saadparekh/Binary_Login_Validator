from flask import Flask, render_template, request, jsonify
from validator import MooreMachine, MealyMachine

app = Flask(__name__)

PASSWORD = "10101"
moore = MooreMachine(PASSWORD)
mealy = MealyMachine()

@app.route("/")
def index():
    return render_template("index.html", history=moore.history)
 
@app.route("/live", methods=["POST"])
def live():
    bit = request.json["bit"]
    msgs = mealy.process_bit(bit, moore.locked)
    return jsonify({"locked": moore.locked, "messages": msgs})

@app.route("/submit", methods=["POST"])
def submit():
    seq = request.json["password"]
    result = moore.check_password(seq)

    history_html = ""
    for h in reversed(moore.history):
        history_html += f"""
        <tr>
            <td>{h['no']}</td>
            <td>{h['input']}</td>
            <td>{h['output']}</td>
            <td>{h['time']}</td>
        </tr>
        """

    return jsonify({
        "result": result,
        "history": history_html
    })

@app.route("/clear", methods=["POST"])
def clear():
    mealy.reset()
    moore.clear_history()
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run()
