from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)

lista_produtos = [
    {"id": 1, "nome": "Pão", "tipo": "Padaria", "preco": 13.99},
    {"id": 2, "nome": "Leite", "tipo": "Alimento", "preco": 6.00},
    {"id": 3, "nome": "Presunto", "tipo": "Frio", "preco": 60.00}
]

id_produto = 3

@app.route("/")
def home():
    return redirect(url_for("pagina"))

@app.route("/pagina")
def pagina():
    return render_template("index.html", produtos=lista_produtos)

@app.route("/editar/<int:id>")
def editar(id):
    prod = next((p for p in lista_produtos if p["id"] == id), None)
    if not prod:
        return "Produto não encontrado", 404
    return render_template("editar.html", produto=prod)

@app.post("/atualizar/<int:id>")
def atualizar(id):
    nome = request.form["nome"]
    tipo = request.form["tipo"]
    preco = float(request.form["preco"])
    for prod in lista_produtos:
        if prod["id"] == id:
            prod["nome"] = nome
            prod["tipo"] = tipo
            prod["preco"] = preco
            break
    return redirect(url_for("pagina"))

    
@app.get("/apagar/<int:id>")
def apagar (id):

    global lista_produtos
    lista_produtos = [prod for prod in lista_produtos if['id'] !=id]
    return redirect(url_for("pagina"))


    
    
    
app.run(debug=True)
