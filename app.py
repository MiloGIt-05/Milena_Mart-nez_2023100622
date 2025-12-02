from flask import Flask, render_template, request, redirect
from db_connection import get_connection

app = Flask(__name__)

@app.route("/")
def index():

    lotes = [
        {"tipo": "Ternero/a", "detalle": "Bovino joven", "cantidad": 20, "precio": 1500,
         "imagen": "https://www.lamañana.uy/wp-content/uploads/2020/07/ternero-al-pie-de-la-vaca-hereford.jpg"},
        {"tipo": "Novillito", "detalle": "Macho castrado hasta 2 años", "cantidad": 15, "precio": 2500,
         "imagen": "https://news.agrofystatic.com/novillito_fyo_precio_record_0.jpg?d=620x375"},
        {"tipo": "Novillo", "detalle": "Macho castrado +2 años", "cantidad": 10, "precio": 3500,
         "imagen": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/64/Cow_with_calf_dsc06514.jpg/250px-Cow_with_calf_dsc06514.jpg"},
        {"tipo": "Vaquillona", "detalle": "Hembra hasta primera parición", "cantidad": 12, "precio": 2800,
         "imagen": "https://www.nutriar.com/wp-content/uploads/2022/04/vaquillonas.jpg"},
        {"tipo": "Vaca", "detalle": "Hembra adulta", "cantidad": 8, "precio": 4000,
         "imagen": "https://taxonomiaanimal.wordpress.com/wp-content/uploads/2018/03/vaca.png"},
        {"tipo": "Toro", "detalle": "Macho entero", "cantidad": 5, "precio": 5000,
         "imagen": "https://lasventastour.com/wp-content/uploads/2023/12/Toro-Bravo-Las-Ventas-Tour-2.webp"},
    ]
    return render_template("index.html", lotes=lotes)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        nombre = request.form["nombre"]
        apellido = request.form["apellido"]
        correo = request.form["correo"]
        celular = request.form["cel"]
        horario = request.form["horario"]
        tipo = request.form["tipo"]

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO contactos (Nombre, Apellido, Correo, Celular, Horario, tipo_ganado) VALUES (%s, %s, %s, %s, %s, %s)",
            (nombre, apellido, correo, celular, horario, tipo)
        )
        conn.commit()
        cursor.close()
        conn.close()

        return redirect("/")
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)