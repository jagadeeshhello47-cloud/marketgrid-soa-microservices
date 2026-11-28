const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 3000;
const SERVICES = {
    '/api/auth': 'http://localhost:8081/api/auth',
    '/api/users': 'http://localhost:8081/api/users',
    '/api/vendors': 'http://localhost:8082/api/vendors',
    '/api/products': 'http://localhost:8083/api/products',
    '/api/orders': 'http://localhost:8084/api/orders'
};

const server = http.createServer((req, res) => {
    // Enable Full CORS for browser access
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', '*');

    if (req.method === 'OPTIONS') {
        res.writeHead(200);
        res.end();
        return;
    }

    // Serve Frontend index.html
    if (req.url === '/' || req.url === '/index.html') {
        const filePath = path.join(__dirname, 'index.html');
        fs.readFile(filePath, (err, data) => {
            if (err) {
                res.writeHead(500, { 'Content-Type': 'text/plain' });
                res.end('Error loading index.html: ' + err.message);
                return;
            }
            res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
            res.end(data);
        });
        return;
    }

    // Proxy API Requests directly to microservices
    let targetBase = null;
    let targetPath = req.url;

    for (const [prefix, serviceUrl] of Object.entries(SERVICES)) {
        if (req.url.startsWith(prefix)) {
            targetBase = serviceUrl;
            targetPath = req.url.substring(prefix.length);
            break;
        }
    }

    if (targetBase) {
        const destination = targetBase + targetPath;
        const parsed = new URL(destination);

        const options = {
            hostname: parsed.hostname,
            port: parsed.port,
            path: parsed.pathname + parsed.search,
            method: req.method,
            headers: {
                ...req.headers,
                host: `${parsed.hostname}:${parsed.port}`
            }
        };

        const proxyReq = http.request(options, (proxyRes) => {
            const outHeaders = { ...proxyRes.headers, 'Access-Control-Allow-Origin': '*' };
            res.writeHead(proxyRes.statusCode, outHeaders);
            proxyRes.pipe(res);
        });

        proxyReq.on('error', (err) => {
            res.writeHead(502, { 'Content-Type': 'application/json' });
            res.end(JSON.stringify({ error: 'Backend microservice unreachable: ' + err.message }));
        });

        req.pipe(proxyReq);
        return;
    }

    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('Not Found');
});

server.listen(PORT, '0.0.0.0', () => {
    console.log(`[MarketGrid] Web Portal Server running at http://localhost:${PORT}`);
});
