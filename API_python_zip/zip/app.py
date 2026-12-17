"""ERP da Faísca: o backend do módulo Pedidos.

Rode com:   python app.py
Depois abra http://127.0.0.1:5000 no navegador. A página mostra o que ainda falta fazer.
Os dados ficam em pedidos.xlsx, nesta pasta. Só o backend mexe na planilha.
Para medir o progresso:   python -m pytest -v
"""
from datetime import date, datetime
from pathlib import Path

from flask import Flask, request
from openpyxl import Workbook, load_workbook

PASTA = Path(__file__).resolve().parent
PLANILHA = PASTA / "pedidos.xlsx"
COLUNAS = ["numero", "cliente", "peca", "quantidade", "prazo", "situacao", "criado_em"]
OBRIGATORIOS = ["numero", "cliente", "peca", "quantidade", "prazo"]
SITUACOES = ["aberto", "em produção", "entregue"]

# A pasta "pagina" guarda o HTML; o Flask entrega a página e a API no mesmo endereço
app = Flask(__name__, static_folder="pagina", static_url_path="")
app.json.ensure_ascii = False          # acentos aparecem normais no JSON: "produção", e não códigos ç


# ---------------------------------------------------------------- planilha
def garantir_planilha():
    """Cria a planilha só com o cabeçalho, se ela ainda não existir. (Pronta.)"""
    if not PLANILHA.exists():
        livro = Workbook()
        aba = livro.active
        aba.title = "Pedidos"
        aba.append(COLUNAS)
        livro.save(PLANILHA)


def como_texto(valor):
    """Datas digitadas no Excel voltam como datetime; a API devolve sempre AAAA-MM-DD. (Pronta.)"""
    if isinstance(valor, datetime):
        return valor.date().isoformat()
    return valor

# 01. ler os pedidos com um get
def ler_pedidos():
    """Devolve a lista de pedidos da planilha; cada pedido é um dicionário."""
    garantir_planilha()
    # TODO (terça) 1. Abra a planilha com load_workbook(PLANILHA) e pegue a aba ativa (.active)
    aba_pedidos = load_workbook(PLANILHA).active

    # TODO (terça) 2. Percorra as linhas a partir da 2ª: aba.iter_rows(min_row=2, values_only=True)

    pedidos = []

    for linha in aba_pedidos.iter_rows(min_row=2, values_only=True):

        if linha [0] is None:
            continue

        # [pedido, cliente...]
        pedido = dict(zip(COLUNAS, linha))

        # converte para "AAAA-MM-DD"
        pedido["prazo"] = como_texto(pedido["prazo"])

        pedidos.append(pedido)

    return pedidos

    # TODO (terça) 3. Pule linhas vazias (primeira célula None)
    # TODO (terça) 4. Monte um dicionário por linha juntando COLUNAS e valores (dica: zip), usando como_texto()
    return []


def gravar_pedido(pedido):
    """Acrescenta um pedido no fim da planilha."""
    # TODO (terça) Abra a planilha, acrescente uma linha com os valores na ordem de COLUNAS (aba.append) e salve
    garantir_planilha()

    # 01. abre a planilha
    planilha = load_workbook(PLANILHA)

    # 02. adicionar os valores na mesma ordem das colunas do cabeçalho
    valores = [pedido[coluna] for coluna in COLUNAS]

    # 03. acrescentar no fim da linha
    planilha.active.append(valores)

    # 04. salvar arquivo
    planilha.save(PLANILHA) 

def atualizar_situacao(numero, situacao):   
    """Muda a situação do pedido e devolve o pedido atualizado, ou None se não existir."""
    # TODO (quarta) Percorra aba.iter_rows(min_row=2) SEM values_only, ache a linha cujo número bate,
    #               troque a célula da coluna "situacao" (COLUNAS.index), salve e devolva o pedido como dicionário

    garantir_planilha()

    planilha = load_workbook(PLANILHA)

    for linha in planilha.active.iter_rows(min_row=2):

        if linha[0].value == numero:
            
            linha[COLUNAS.index("situacao")].value = situacao
            planilha.save(PLANILHA)

            pedido = dict(zip(COLUNAS, [celula.value for celula in linha]))

            pedido["prazo"] = como_texto(pedido["prazo"])

            return pedido

    return None
# ---------------------------------------------------------------- regras
def validar(dados, pedidos):
    """Devolve a mensagem de erro, ou None quando o pedido está certo."""
    # 1. Nenhum campo obrigatório pode faltar nem vir só com espaços
    for campo in OBRIGATORIOS:
        valor = dados.get(campo)
        if valor is None or str(valor).strip() == "":
            return f"Preencha o campo {campo}."

    # 2. Quantidade: int() dá ValueError se não for número inteiro (ex.: "doze")
    try:
        quantidade = int(dados["quantidade"])
    except (ValueError, TypeError):
        return "A quantidade precisa ser um número inteiro."

    # 3. Quantidade precisa ser pelo menos 1
    if quantidade < 1:
        return "A quantidade precisa ser maior que zero."

    # 4. Prazo: date.fromisoformat() só aceita AAAA-MM-DD; "18/12/2026" dá ValueError
    try:
        date.fromisoformat(str(dados["prazo"]))
    except ValueError:
        return "O prazo precisa estar no formato AAAA-MM-DD."

    # 5. O número do pedido não pode repetir um que já está na planilha
    numero = str(dados["numero"]).strip()
    for pedido in pedidos:
        if pedido["numero"] == numero:
            return f"Já existe o pedido {numero}."

    # 6. Passou por tudo: o pedido está certo
    return None
# ---------------------------------------------------------------- rotas
@app.get("/")
def pagina():
    return app.send_static_file("index.html")             # (Pronta.)


@app.get("/api/pedidos")
def listar():
    # TODO (terça) Devolva a lista de ler_pedidos(): o Flask transforma a lista em JSON sozinho
    return ler_pedidos()


@app.post("/api/pedidos")
def cadastrar():
    dados = request.get_json(silent=True) or {}            # o que a página mandou, como dicionário
    # TODO (terça) 1. erro = validar(dados, ler_pedidos()); se houver erro, devolva {"erro": erro}, 400

    erro = validar(dados, ler_pedidos())

    if erro:
        return {"erro": erro}, 400

    # TODO (terça) 2. Monte o pedido: os campos de OBRIGATORIOS (quantidade como int), situacao "aberto"
    #                 e criado_em com datetime.now().strftime("%Y-%m-%d %H:%M")

    pedido = {

        "numero": str(dados["numero"]).strip(),
        "cliente": str(dados["cliente"]).strip(),
        "peca": str(dados["peca"]).strip(),
        "quantidade": int(dados["quantidade"]),
        "prazo": str(dados["prazo"]),
        "situacao": "aberto",
        "criado_em": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    gravar_pedido(pedido=pedido)

    # TODO (terça) 3. gravar_pedido(pedido) e devolva pedido, 201   (201 = criado)
    return pedido, 201


@app.patch("/api/pedidos/<numero>")
def mudar_situacao(numero):
    dados = request.get_json(silent=True) or {} # puxa do html
    situacao = dados.get("situacao")

    # TODO (quarta) Situação fora de SITUACOES: 400 com mensagem
    if situacao not in SITUACOES:
        return {
            "erro": f"situação inválida. use: {', '.join(SITUACOES)}."
        }, 400

    # TODO (quarta) pedido = atualizar_situacao(numero, ...); se for None: 404; se não, devolva o pedido

    pedido = atualizar_situacao(numero, situacao)

    if pedido is None:
        return {
            "erro" f"o pedido {numero} não foi encontrado."
        }, 404

    return pedido

@app.delete("/api/pedidos/<numero>")
def excluir_pedido(numero):

    dados = request.get_json(silent=True) or {}
    


# TODO (quarta) Planilha aberta no Excel: tire o # das 3 linhas abaixo e escreva a mensagem para o usuário
@app.errorhandler(PermissionError)
def planilha_aberta(erro):
    return {"erro": "a planilha já está aberta no excel. feche e tente novamente."}, 503

##############################################################################################################3333#

# @app.delete("/api/pedidos")
# def delete():
#     return "ok"


if __name__ == "__main__":
    garantir_planilha()
    # threaded=False: um pedido por vez, então dois robôs nunca gravam na planilha ao mesmo tempo
    app.run(debug=True, threaded=False)
