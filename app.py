from flask import Flask, render_template_string, request, redirect, url_for
import mariadb
import sys

app = Flask(__name__)

# Konfigurasi koneksi ke MariaDB
config = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "369369",
    "database": "master_brand"
}

# Template HTML Gabungan (Form + Tabel)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Master Brand - Pak Nemit</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f4f4f4; }
        .container { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
        h2 { color: #333; }
        
        /* Style Form */
        .form-group { margin-bottom: 20px; border-bottom: 2px solid #eee; padding-bottom: 20px; }
        input[type="text"] { padding: 10px; width: 250px; border: 1px solid #ddd; border-radius: 4px; }
        button { padding: 10px 20px; background-color: #28a745; color: white; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background-color: #218838; }

        /* Style Tabel */
        table { border-collapse: collapse; width: 100%; margin-top: 20px; }
        th, td { border: 1px solid #ddd; text-align: left; padding: 12px; }
        th { background-color: #007bff; color: white; }
        tr:nth-child(even) { background-color: #f9f9f9; }
        .msg { color: green; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <h2>Manajemen Data Brand</h2>
        
        <div class="form-group">
            <form method="POST" action="/add">
                <input type="text" name="brand_name" placeholder="Masukkan nama brand baru..." required>
                <button type="submit">Tambah Brand</button>
            </form>
            {% if message %}
                <p class="msg">{{ message }}</p>
            {% endif %}
        </div>

        <h3>Daftar Brand Tersimpan</h3>
        <table>
            <tr>
                <th>ID</th>
                <th>Nama Brand</th>
                <th>Waktu Dibuat</th>
            </tr>
            {% for row in data %}
            <tr>
                <td>{{ row[0] }}</td>
                <td>{{ row[1] }}</td>
                <td>{{ row[2] }}</td>
            </tr>
            {% endfor %}
        </table>
    </div>
</body>
</html>
"""

def get_db_connection():
    return mariadb.connect(**config)

@app.route('/')
def index():
    # Mengambil data untuk ditampilkan di tabel
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, brand, create_at FROM data_brand ORDER BY id DESC")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return render_template_string(HTML_TEMPLATE, data=rows)
    except mariadb.Error as e:
        return f"Error Database: {e}"

@app.route('/add', methods=['POST'])
def add_brand():
    # Mengambil data dari form
    brand_baru = request.form.get('brand_name')
    
    if brand_baru:
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("INSERT INTO data_brand (brand, create_at) VALUES (?, NOW())", (brand_baru,))
            conn.commit()
            cur.close()
            conn.close()
        except mariadb.Error as e:
            print(f"Error: {e}")
            
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)