from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def index():
    """Página principal: muestra la bienvenida a 'Juegos de cartas'."""
    return render_template('index.html', title='Juegos de cartas')


if __name__ == '__main__':
    # Puerto 8000 por defecto; Azure App Service usará gunicorn en producción.
    app.run(host='0.0.0.0', port=8000, debug=True)
