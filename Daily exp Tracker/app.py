from flask import Flask, render_template, request, redirect
import json, os

app = Flask(__name__)

DATA_FILE = "data.json"

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE,"w") as f:
        json.dump({"salary":0,"expenses":[],"borrowed":[]},f)


def load_data():
    with open(DATA_FILE) as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE,"w") as f:
        json.dump(data,f,indent=4)


@app.route("/")
def index():

    data = load_data()

    total_expense = sum(x["amount"] for x in data["expenses"])
    total_borrowed = sum(x["amount"] for x in data["borrowed"])
    remaining = data["salary"] - total_expense

    return render_template(
        "index.html",
        salary=data["salary"],
        expenses=data["expenses"],
        borrowed=data["borrowed"],
        total_expense=total_expense,
        total_borrowed=total_borrowed,
        remaining=remaining
    )


@app.route("/set_salary",methods=["POST"])
def set_salary():

    data = load_data()

    data["salary"] = float(request.form["salary"])

    save_data(data)

    return redirect("/")


@app.route("/add_expense",methods=["POST"])
def add_expense():

    data = load_data()

    data["expenses"].append({
        "item":request.form["item"],
        "amount":float(request.form["amount"]),
        "date":request.form["date"]
    })

    save_data(data)

    return redirect("/")


@app.route("/borrow",methods=["POST"])
def borrow():

    data = load_data()

    total_expense = sum(x["amount"] for x in data["expenses"])
    remaining = data["salary"] - total_expense

    if remaining > 0:
        return redirect("/")

    data["borrowed"].append({
        "reason":request.form["reason"],
        "amount":float(request.form["amount"]),
        "date":request.form["date"]
    })

    save_data(data)

    return redirect("/")


@app.route("/reset")
def reset():

    with open(DATA_FILE,"w") as f:
        json.dump({"salary":0,"expenses":[],"borrowed":[]},f)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)