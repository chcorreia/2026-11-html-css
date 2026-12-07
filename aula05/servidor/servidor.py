
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import uvicorn
import json

app = FastAPI()

@app.api_route("/", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def receber(request: Request):

    metodo = request.method

    # Parâmetros GET
    variaveis_get = dict(request.query_params)

    # Dados do formulário multipart/form-data
    try:
        form = await request.form()
        variaveis_form = {
            chave: str(valor)
            for chave, valor in form.multi_items()
        }
    except Exception as erro:
        variaveis_form = {"erro": str(erro)}

    html = f"""
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>Servidor HTTP</title>
    </head>
    <body>
        <h1>Servidor HTTP</h1>

        <h2>Método: {metodo}</h2>

        <h2>GET - Query Parameters</h2>
        <pre>{json.dumps(variaveis_get, indent=4, ensure_ascii=False)}</pre>

        <h2>POST / PUT - Form Data</h2>
        <pre>{json.dumps(variaveis_form, indent=4, ensure_ascii=False)}</pre>
    </body>
    </html>
    """

    return HTMLResponse(html)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
