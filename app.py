
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        action = request.form.get("action")

        if action == "add":

            title = request.form.get("title", "").strip()
            amount = request.form.get("amount", "")
            category = request.form.get("category", "").strip()

            try:
                amount = float(amount)

                if title and category and amount > 0:
                    expenses.append({
                        "title": title,
                        "amount": amount,
                        "category": category
                    })

            except ValueError:
                pass

        elif action == "delete":

            index = int(request.form.get("index"))

            if 0 <= index < len(expenses):
                expenses.pop(index)

        return redirect("/")

    total = sum(e["amount"] for e in expenses)

    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Expense Tracker</title>

        <style>
            body {
                font-family: Arial;
                background: #f2f2f2;
                margin: 40px;
            }

            .container {
                background: white;
                padding: 25px;
                max-width: 650px;
                margin: auto;
                border-radius: 10px;
            }

            input {
                padding: 10px;
                margin: 5px;
            }

            button {
                padding: 10px;
                background: blue;
                color: white;
                border: none;
                cursor: pointer;
            }

            .delete {
                background: red;
            }

            li {
                margin: 15px 0;
            }

            h1 {
                color: darkblue;
            }
        </style>
    </head>

    <body>
    <div class="container">

        <h1>My Expense Tracker</h1>

        <p>Welcome! Manage your daily expenses easily.</p>

        <h2>Add Expense</h2>

        <form method="POST">
            <input type="hidden" name="action" value="add">

            <input type="text"
                   name="title"
                   placeholder="Expense Name"
                   required>

            <input type="number"
                   name="amount"
                   placeholder="Amount"
                   min="0.01"
                   step="0.01"
                   required>

            <input type="text"
                   name="category"
                   placeholder="Category"
                   required>

            <button type="submit">Add Expense</button>
        </form>

        <h2>My Expenses</h2>

        <ul>
        {% for e in expenses %}

            <li>
                {{ e.title }} -
                Rs. {{ "%.2f"|format(e.amount) }} -
                {{ e.category }}

                <form method="POST" style="display:inline">
                    <input type="hidden"
                           name="action"
                           value="delete">

                    <input type="hidden"
                           name="index"
                           value="{{ loop.index0 }}">

                    <button type="submit" class="delete">
                        Delete
                    </button>
                </form>
            </li>

        {% else %}

            <li>No expenses added yet.</li>

        {% endfor %}
        </ul>

        <h2>Total Expense: Rs. {{ "%.2f"|format(total) }}</h2>

    </div>
    </body>
    </html>
    """, expenses=expenses, total=total)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
