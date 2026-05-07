import pymysql
pymysql.install_as_MySQLdb()

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
mysql = MySQL(app)

# ── READ ──────────────────────────────────────────────────
@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM vinyls ORDER BY id DESC")
    vinyls = cur.fetchall()
    cur.close()
    return render_template('index.html', vinyls=vinyls)

# ── CREATE ────────────────────────────────────────────────
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        titulo       = request.form['titulo']
        artista      = request.form['artista']
        genero       = request.form['genero']
        precio       = request.form['precio']
        stock        = request.form['stock']
        release_date = request.form['release_date']
        imagen_url   = request.form['imagen_url']

        cur = mysql.connection.cursor()
        cur.execute("""
            INSERT INTO vinyls (titulo, artista, genero, precio, stock, release_date, imagen_url)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (titulo, artista, genero, precio, stock, release_date, imagen_url))
        mysql.connection.commit()
        cur.close()
        flash('¡Vinilo agregado exitosamente!', 'success')
        return redirect(url_for('index'))

    return render_template('add.html')

# ── UPDATE ────────────────────────────────────────────────
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    cur = mysql.connection.cursor()

    if request.method == 'POST':
        titulo       = request.form['titulo']
        artista      = request.form['artista']
        genero       = request.form['genero']
        precio       = request.form['precio']
        stock        = request.form['stock']
        release_date = request.form['release_date']
        imagen_url   = request.form['imagen_url']

        cur.execute("""
            UPDATE vinyls
            SET titulo=%s, artista=%s, genero=%s, precio=%s,
                stock=%s, release_date=%s, imagen_url=%s
            WHERE id=%s
        """, (titulo, artista, genero, precio, stock, release_date, imagen_url, id))
        mysql.connection.commit()
        cur.close()
        flash('¡Vinilo actualizado!', 'success')
        return redirect(url_for('index'))

    cur.execute("SELECT * FROM vinyls WHERE id = %s", (id,))
    vinyl = cur.fetchone()
    cur.close()
    return render_template('edit.html', vinyl=vinyl)

# ── DELETE ────────────────────────────────────────────────
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM vinyls WHERE id = %s", (id,))
    mysql.connection.commit()
    cur.close()
    flash('Vinilo eliminado.', 'danger')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)