from flask import Flask, render_template, request, redirect
import sqlite3
from database import create_database

app = Flask(__name__)

create_database()

def get_connection():
    return sqlite3.connect("scrapconnect.db")

@app.route("/")
def home():
    search = request.args.get("search", "")
    status = request.args.get("status", "")

    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM fabrics
        WHERE (name LIKE ? OR type LIKE ?)
        AND (? = '' OR status = ?)
    """, (
        f"%{search}%",
        f"%{search}%",
        status,
        status
    ))

    fabric_listings = cursor.fetchall()

    connection.close()

    return render_template(
        "index.html",
        fabrics=fabric_listings
    )
@app.route("/add-fabric", methods=["POST"])
def add_fabric():
    fabric = (
        request.form.get("name"),
        request.form.get("type"),
        request.form.get("colour"),
        request.form.get("quantity"),
        request.form.get("condition"),
        request.form.get("description"),
        request.form.get("user_category"),
        request.form.get("contact"),
        request.form.get("location"),
        "Available"
    )

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO fabrics
    (name, type, colour, quantity, condition, description,
    user_category, contact, location, status)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", fabric)

    connection.commit()
    connection.close()

    return redirect("/")
@app.route("/update-status/<int:fabric_id>", methods=["POST"])
def update_status(fabric_id):
    status = request.form.get("status")

    if status not in ["Available", "Reserved", "Collected"]:
        return redirect("/")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE fabrics SET status = ? WHERE id = ?",
        (status, fabric_id)
    )

    connection.commit()
    connection.close()

    return redirect("/")
@app.route("/request-fabric/<int:fabric_id>", methods=["POST"])
def request_fabric(fabric_id):
    requester_name = request.form.get("requester_name")
    requester_category = request.form.get("requester_category")
    contact = request.form.get("contact")
    message = request.form.get("message")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO fabric_requests
        (fabric_id, requester_name, requester_category, contact, message)
        VALUES (?, ?, ?, ?, ?)
    """, (
        fabric_id,
        requester_name,
        requester_category,
        contact,
        message
    ))

    connection.commit()
    connection.close()

    return redirect("/")
def delete_fabric(fabric_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM fabrics WHERE id = ?", (fabric_id,))

    connection.commit()
    connection.close()

    return redirect("/")

@app.route("/requests")
def view_requests():
    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT fabric_requests.*, fabrics.name AS fabric_name
        FROM fabric_requests
        JOIN fabrics ON fabric_requests.fabric_id = fabrics.id
    """)

    requests = cursor.fetchall()
    connection.close()

    return render_template("requests.html", requests=requests)

@app.route("/update-request/<int:request_id>", methods=["POST"])
def update_request(request_id):
    request_status = request.form.get("request_status")

    if request_status not in ["Accepted", "Rejected"]:
        return redirect("/requests")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT fabric_id FROM fabric_requests WHERE id = ?",
        (request_id,)
    )

    result = cursor.fetchone()

    if result is None:
        connection.close()
        return redirect("/requests")

    fabric_id = result[0]

    cursor.execute(
        "UPDATE fabric_requests SET request_status = ? WHERE id = ?",
        (request_status, request_id)
    )

    if request_status == "Accepted":
        cursor.execute(
            "UPDATE fabrics SET status = 'Reserved' WHERE id = ?",
            (fabric_id,)
        )

    connection.commit()
    connection.close()

    return redirect("/requests")


@app.route("/dashboard")
def dashboard():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM fabrics")
    total_fabrics = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM fabrics WHERE status = 'Available'"
    )
    available_fabrics = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM fabric_requests")
    total_requests = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM fabric_requests WHERE request_status = 'Pending'"
    )
    pending_requests = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM fabric_requests WHERE request_status = 'Accepted'"
    )
    accepted_requests = cursor.fetchone()[0]

    connection.close()

    return render_template(
        "dashboard.html",
        total_fabrics=total_fabrics,
        available_fabrics=available_fabrics,
        total_requests=total_requests,
        pending_requests=pending_requests,
        accepted_requests=accepted_requests
    )
if __name__ == "__main__":
    app.run(debug=True)