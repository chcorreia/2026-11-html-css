
const express = require('express');

const app = express();
const PORT = 8000;

// Permite receber dados de formulários HTML
app.use(express.urlencoded({ extended: true }));

// Recebe GET e POST
app.all('/', (req, res) => {

    const uri = req.query;
    const post = req.body;

    res.send(`
        <!DOCTYPE html>
        <html lang="pt-BR">
        <head>
            <meta charset="UTF-8">
            <title>Dados recebidos</title>
        </head>
        <body>
            <h1>Dados recebidos pelo servidor</h1>

            <h2>Parâmetros da URI (GET)</h2>
            <pre>${JSON.stringify(uri, null, 4)}</pre>

            <h2>Dados do POST</h2>
            <pre>${JSON.stringify(post, null, 4)}</pre>
            <hr/>
            <p><a href="http://127.0.0.1:5500/aula05/cliente/cliente.html">Voltar ao formulário</a></p>
        </body>
        </html>
    `);
});

app.listen(PORT, () => {
    console.log(`Servidor rodando em http://localhost:${PORT}`);
});
