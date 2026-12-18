from flask import Flask

apli = Flask(__name__)

@apli.route("/")
def inicio():
    return "Bienvenido al sistema financiero personalizado"

@apli.route('/transacciones')
def trans():
    return('eri gai?')

@apli.route('/cuentas')
def cuentas():
    return('cuentas')

@apli.route('/pendientes')
def pendientes():
    return('pendi')

@apli.route('/calendario')
def calendario():
    return('fechas')

@apli.route('/reportes')
def reportes():
    return('repor')


if __name__ == '__main__':
    apli.run(debug=True)