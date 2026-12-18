from flask import Flask, render_template

apli = Flask(__name__)

@apli.route("/")
def inicio():
    return render_template('inicio.html')

@apli.route('/transacciones')
def trans():
    return render_template('transacciones.html')

@apli.route('/cuentas')
def cuentas():
    return render_template('cuentas.html')

@apli.route('/pendientes')
def pendientes():
    return render_template('pendientes.html')

@apli.route('/calendario')
def calendario():
    return render_template('calendario.html')

@apli.route('/reportes')
def reportes():
    return render_template('reportes.html')


if __name__ == '__main__':
    apli.run(debug=True)