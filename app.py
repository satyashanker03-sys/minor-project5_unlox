from flask import Flask, render_template, request   # pyright: ignore[reportMissingImports]

app = Flask(__name__)

# Allowed expense categories
CATEGORIES = ["Food", "Transport", "Study", "Other"]

# Simple in-memory list to store expenses (no database needed)
expenses = [
    {"title": "Canteen Lunch", "category": "Food", "amount": 120.0}
]


def get_total():
    """Return the total amount spent so far."""
    return round(sum(item["amount"] for item in expenses), 2)


# Route 1 (GET): Homepage with form and expense list
@app.route("/")
def index():
    return render_template(
        "index.html",
        expenses=expenses,
        total=get_total(),
        categories=CATEGORIES,
        error=None,
    )


# Route 2 (POST): Process the form, validate input, and show result
@app.route("/add", methods=["POST"])
def add_expense():
    title = request.form.get("title", "").strip()
    category = request.form.get("category", "").strip()
    amount_text = request.form.get("amount", "").strip()

    # Basic input validation
    if not title:
        error = "Please enter an expense title."
        return render_template(
            "index.html",
            expenses=expenses,
            total=get_total(),
            categories=CATEGORIES,
            error=error,
        ), 400

    if category not in CATEGORIES:
        error = "Please select a valid category."
        return render_template(
            "index.html",
            expenses=expenses,
            total=get_total(),
            categories=CATEGORIES,
            error=error,
        ), 400

    try:
        amount = round(float(amount_text), 2)
        if amount <= 0:
            raise ValueError
    except ValueError:
        error = "Please enter a valid positive number for the amount."
        return render_template(
            "index.html",
            expenses=expenses,
            total=get_total(),
            categories=CATEGORIES,
            error=error,
        ), 400

    # Save the new expense
    new_expense = {
        "title": title,
        "category": category,
        "amount": amount,
    }
    expenses.append(new_expense)

    # Show the result page
    return render_template(
        "result.html",
        expense=new_expense,
        total=get_total(),
        count=len(expenses),
    )


# Route 3 (GET): About page
@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
