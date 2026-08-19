const express = require('express');
const path = require('path');
const fs = require('fs');
const app = express();
const port = 3000;

// Servir el catálogo
app.get('/catalogo', (req, res) => {
    const catalogPath = path.join(__dirname, 'catalog.json');
    fs.readFile(catalogPath, 'utf8', (err, data) => {
        if (err) {
            res.status(500).send('Error leyendo el catálogo');
            return;
        }
        res.header("Content-Type", "application/json");
        res.send(data);
    });
});

// Servir los videos estáticos
app.use('/videos', express.static(path.join(__dirname, 'Videos')));

app.listen(port, '0.0.0.0', () => {
    console.log(`Servidor PalkiaFlix corriendo en http://localhost:${port}`);
    console.log(`Para el emulador Android, usa: http://10.0.2.2:${port}/catalogo`);
});
