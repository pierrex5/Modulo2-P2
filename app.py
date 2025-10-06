from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route(f"/soma/valor1=<int:n1>/valor2=<int:n2>")

def soma(n1,n2): 
    return f"O resultado da soma {n1} mais {n2} = {n1 + n2}"

@app.route(f"/subtrair/valor1=<int:n1>/valor2=<int:n2>")

def subtração(n1,n2):
   return f"O resultado da subtração do {n1} menos {n2} = {n1 - n2}:"

@app.route(f"/multiplicar/valor1=<int:n1>/valor2=<int:n2>")

def multiplicacao(n1,n2):
    return f"O resultado da multiplicação do {n1} e {n2} = {n1 * n2}:"

@app.route(f"/dividir/valor1=<int:n1>/valor2=<int:n2>")

def dividir( n1,n2):

    if n2 == 0:
        return f"ESTA INVALIDO"
    else:
        return f"DIVINDIDO OS VALORES = {n1 / n2}"       
    
if __name__ == "__main__":
    app.run(debug=True)

