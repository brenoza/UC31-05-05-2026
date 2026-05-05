from flask import Flask, render_template

app = Flask(__name__)

@app.route('/index')
@app.route('/')
def index():
    return render_template ('index.html')

@app.route('/Contato')
def contato():
    nome = "Breno"
    return 'pagina de Contato'

if __name__ == '__main__':
    app.run()