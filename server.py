from flask import Flask, render_template, redirect, session, request

app = Flask(__name__)
app.secret_key = 'visitas'

total = 0

@app.route('/')
def contador_visitas():
    if 'visitas' in session:
        session['visitas'] = session['visitas'] + 1
    else:
        session['visitas'] = 1
    if 'reinicios' not in session:
        session['reinicios'] = 0
    return render_template('index.html', n=session['visitas'], reinicios=session['reinicios'])

@app.route('/destruir_sesion')
def destruir_Sesion():
    session.clear()
    return redirect('/')

@app.route('/sumar_dos')
def contador_mas2():
    if 'visitas' in session:
        session['visitas'] = session['visitas'] + 2
    else:
        session['visitas'] = 1
    return render_template('index.html', n=session['visitas'])

@app.route('/reiniciar')
def reiniciar():
    if 'visitas' in session:
        session['visitas'] = 0
    if 'reinicios' in session:
        session['reinicios'] = session['reinicios'] + 1
    else:
        session['reinicios'] = 1
    return render_template('index.html', n=session['visitas'], reinicios=session['reinicios'])

@app.route('/personalizada')
def sumar_personalizado():
    cantidad = int(request.args.get('cantidad'))
    if 'visitas' in session:
        session['visitas'] = session['visitas'] + cantidad
    else:
        session['visitas'] = cantidad
    return render_template('index.html', n=session['visitas'])

@app.route('/contar_reinicios')
def contador_reinicios():
    if 'reinicios' in session:
        session['visitas'] = 0
    return render_template('index.html', n=session['visitas'])

if __name__ == '__main__':
    app.run(debug=True)