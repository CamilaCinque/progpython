# 01. importar:

from flask import Flask
import socket
from datetime import datetime

# 02. criar o app web:
app = Flask(__name__)

# 03. definição de rotas (endpoints):
# criação de funções (funcionalidades)

# data annotation

# para todos que acessarem este endereço, o sistema retornará o que estiver na função ("/" sempre vai ser a raiz):
@app.get("/")   
def inicio():
    return "olá, o backend da faísca está no ar!"

@app.get("/api/hora")
def hora():
    return {    
            "nome": socket.gethostname(), 
            "hora atual": datetime.now().strftime("%H:%M:%S")
            }

@app.get("/api/numero/<int:numero_informado>")
def numero(numero_informado):
    dobro = numero_informado * 2
    return {
        "número informado": numero_informado,
        "dobro": dobro}

if __name__ == "__main__":
    app.run(debug=True, port=3500)