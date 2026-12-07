from flask import Flask, render_template_string, request, redirect, url_for
from database import initialize_database, get_connection
from book_management import add_book
from member_management import add_member
from loan_due_date import issue_book, return_book

app = Flask(__name__)

# Ensure database tables exist when the app starts
initialize_database()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Library Management System</title>
    <link href="https://jsdelivr.net" rel="stylesheet">
</head>
<body class="container py-4">
    <h1 class="mb-4">📚 Library Management System</h1>

    <div class="row g-4">
        <!-- Add Book -->
        <div class="col-md-4">
            <div class="card p-3">
                <h5>Add Book</h5>
                <form method="POST" action="/add_book">
                    <input class="form-control mb-2" name="title" placeholder="Title" required>
                    <input class="form-control mb-2" name="author" placeholder="Author" required>
                    <input class="form-control mb-2" name="isbn" placeholder="ISBN" required>
                    <input class="form-control mb-2" type="number" name="copies" placeholder="Copies" min="1" required>
                    <button class="btn btn-primary w-100">Add Book</button>
                </form>
            </div>
        </div>

        <!-- Add Member -->
        <div class="col-md-4">
            <div class="card p-3">
                <h5>Register Member</h5>
                <form method="POST" action="/add_member">
                    <input class="form-control mb-2" name="name" placeholder="Full Name" required>
                    <input class="form-control mb-2" type="email" name="email" placeholder="Email" required>
                    <button class="btn btn-success w-100">Register Member</button>
                </form>
            </div>
        </div>

        <!-- Issue / Return Book -->
        <div class="col-md-4">
            <div class="card p-3 mb-3">
                <h5>Issue Book</h5>
                <form method="POST" action="/issue_book">
                    <input class="form-control mb-2" type="number" name="book_id" placeholder="Book ID" required>
                    <input class="form-control mb-2" type="number" name="member_id" placeholder="Member ID" required>
                    <button class="btn btn-warning w-100">Issue Loan</button>
                </form>
            </div>
            <div class="card p-3">
                <h5>Return Book</h5>
                <form method="POST" action="/return_book">
                    <input class="form-control mb-2" type="number" name="loan_id" placeholder="Loan ID" required>
                    <button class="btn btn-secondary w-100">Return Loan</button>
                </form>
            </div>
        </div>
    </div>

    <hr class="my-4">

    <!-- Data Tables -->
    <h4>Books Catalog</h4>
    <table class="table table-striped">
        <tr><th>ID</th><th>Title</th><th>Author</th><th>ISBN</th><th>Available</th></tr>
        {% for b in books %}
        <tr><td>{{ b[0] }}</td><td>{{ b[1] }}</td><td>{{ b[2] }}</td><td>{{ b[3] }}</td><td>{{ b[4] }}</td></tr>
        {% endfor %}
    </table>

    <h4>Members</h4>
    <table class="table table-striped">
        <tr><th>ID</th><th>Name</th><th>Email</th></tr>
        {% for m in members %}
        <tr><td>{{ m[0] }}</td><td>{{ m[1] }}</td><td>{{ m[2] }}</td></tr>
        {% endfor %}
    </table>

    <h4>Active & Past Loans</h4>
    <table class="table table-striped">
        <tr><th>Loan ID</th><th>Book ID</th><th>Member ID</th><th>Issue Date</th><th>Due Date</th><th>Return Date</th></tr>
        {% for l in loans %}
        <tr><td>{{ l[0] }}</td><td>{{ l[1] }}</td><td>{{ l[2] }}</td><td>{{ l[3] }}</td><td>{{ l[4] }}</td><td>{{ l[5] or 'Active' }}</td></tr>
        {% endfor %}
    </table>
</body>
</html>
"""

@app.route("/")
def index():
    with get_connection() as conn:
        cursor = conn.cursor()
        books = cursor.execute("SELECT * FROM books").fetchall()
        members = cursor.execute("SELECT * FROM members").fetchall()
        loans = cursor.execute("SELECT * FROM loans").fetchall()
    return render_template_string(HTML_TEMPLATE, books=books, members=members, loans=loans)

@app.route("/add_book", methods=["POST"])
def handle_add_book():
    add_book(
        request.form["title"],
        request.form["author"],
        request.form["isbn"],
        int(request.form["copies"])
    )
    return redirect(url_for("index"))

@app.route("/add_member", methods=["POST"])
def handle_add_member():
    add_member(request.form["name"], request.form["email"])
    return redirect(url_for("index"))

@app.route("/issue_book", methods=["POST"])
def handle_issue_book():
    issue_book(int(request.form["book_id"]), int(request.form["member_id"]))
    return redirect(url_for("index"))

@app.route("/return_book", methods=["POST"])
def handle_return_book():
    return_book(int(request.form["loan_id"]))
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
