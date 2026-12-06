from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime, timedelta

app = Flask(__name__)

def create_database():
    conn = sqlite3.connect("pesticides.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pesticides (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            active_ingredient TEXT,
            crop TEXT,
            purpose TEXT,
            phi_days INTEGER,
            approval_status TEXT
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM pesticides")

    if cursor.fetchone()[0] == 0:
        data = [
            ("Example Product A", "Example ingredient A",
             "Cotton", "Example purpose", 14, "VERIFY"),

            ("Example Product B", "Example ingredient B",
             "Rice", "Example purpose", 7, "VERIFY"),

            ("Example Product C", "Example ingredient C",
             "Tomato", "Example purpose", 5, "VERIFY")
        ]

        cursor.executemany("""
            INSERT INTO pesticides
            (name, active_ingredient, crop, purpose,
             phi_days, approval_status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, data)

    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    return render_template('index.html')

@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/otp', methods=['POST'])
def otp():
    name = request.form.get('name')
    phone = request.form.get('phone')
    language = request.form.get('language')

    return render_template(
        'otp.html',
        name=name,
        phone=phone,
        language=language
    )


@app.route('/search', methods=['GET', 'POST'])
def search_pesticide():

    if request.method == 'POST':

        pesticide_name = request.form.get(
            'pesticide_name', ''
        ).strip()

        crop = request.form.get(
            'crop', ''
        ).strip()

        if not pesticide_name and not crop:
            return render_template(
                'search_results.html',
                pesticide_name='',
                crop='',
                results=[],
                message='Please enter a pesticide name or select a crop.'
            )

        conn = sqlite3.connect('pesticides.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        conditions = []
        params = []

        if pesticide_name:
            conditions.append("name LIKE ?")
            params.append("%" + pesticide_name + "%")

        if crop:
            conditions.append("crop = ?")
            params.append(crop)

        query = (
            "SELECT * FROM pesticides WHERE "
            + " AND ".join(conditions)
            + " ORDER BY name, crop"
        )

        cursor.execute(query, params)
        results = cursor.fetchall()
        conn.close()

        return render_template(
            'search_results.html',
            pesticide_name=pesticide_name,
            crop=crop,
            results=results,
            message=f"{len(results)} matching records found."
        )
    return redirect(url_for('home'))


def interpret_status(status):
    if "REFERENCE_ONLY" in status:
        return "Reference Only - Approval Not Confirmed"
    elif "APPROVED" in status:
        return "Approved"
    elif "REJECTED" in status:
        return "Rejected"
    else:
        return "Status Requires Verification"



@app.route('/approval-checker', methods=['GET', 'POST'])
def approval_checker():

    results = []
    message = ''

    if request.method == 'POST':

        pesticide_name = request.form.get(
            'pesticide_name', ''
        ).strip()

        if not pesticide_name:
            message = 'Please enter a pesticide name.'

        else:
            conn = sqlite3.connect('pesticides.db')
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT * FROM pesticides
                WHERE name LIKE ?
                ORDER BY name, crop
                """,
                ('%' + pesticide_name + '%',)
            )

            results = [dict(row) for row in cursor.fetchall()]

            for pesticide in results:
                pesticide['interpreted_status'] = interpret_status(
                    pesticide['approval_status']
                )

            conn.close()

            message = (
                f'{len(results)} matching records found.'
            )

    return render_template(
        'approval_checker.html',
        results=results,
        message=message
    )
@app.route('/phi-calculator', methods=['GET', 'POST'])
def phi_calculator():
    conn = sqlite3.connect('pesticides.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, crop, phi_days, approval_status
        FROM pesticides
        ORDER BY name, crop
    """)
    products = cursor.fetchall()

    result = None
    message = None
    selected_id = ''
    last_application_date = ''

    if request.method == 'POST':
        selected_id = request.form.get('product_id', '').strip()
        last_application_date = request.form.get(
            'last_application_date', ''
        ).strip()

        try:
            product_id = int(selected_id)

            cursor.execute("""
                SELECT name, crop, phi_days, approval_status
                FROM pesticides
                WHERE id = ?
            """, (product_id,))

            product = cursor.fetchone()

            if product is None:
                message = "Please select a valid product."

            else:
                application_date = datetime.strptime(
                    last_application_date, '%Y-%m-%d'
                ).date()

                if application_date > datetime.today().date():
                    message = "The application date cannot be in the future."

                elif (
                    product['approval_status'] == 'PHI_VERIFIED'
                    and product['phi_days'] is not None
                ):
                    harvest_reference_date = (
                        application_date
                        + timedelta(days=int(product['phi_days']))
                    )

                    result = {
                        'name': product['name'],
                        'crop': product['crop'],
                        'phi_days': product['phi_days'],
                        'date': harvest_reference_date.strftime('%d-%m-%Y')
                    }

                else:
                    message = (
                        "PHI data for this product and crop has not been "
                        "verified. Please consult the current approved "
                        "product label or a qualified agricultural officer "
                        "before deciding when to harvest. KrishiSafe cannot "
                        "provide a confirmed harvest date for this record."
                    )

        except (ValueError, TypeError):
            message = "Please enter a valid product and application date."

    conn.close()

    return render_template(
        'phi_calculator.html',
        products=products,
        result=result,
        message=message,
        selected_id=selected_id,
        last_application_date=last_application_date
    )
if __name__ == '__main__':
    create_database()
    app.run(debug=True)
