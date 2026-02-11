const net = require('net');
const http = require('http');
const https = require('https');
const { URL } = require('url');

// --- Configuration ---

const SOCKS_HOST = '92.113.219.120';
const SOCKS_PORT = 56149;
const SOCKS_USER = 'Dh3lUxDFdK4T4Xo';
const SOCKS_PASS = 'ST80I3aHBQQQM6i';

const HTTP_PROXY_HOST = '74.114.54.91';
const HTTP_PROXY_PORT = 46106;
const HTTP_PROXY_USER = 'ruzJufRXc19VBgo';
const HTTP_PROXY_PASS = 'kdSY7MmFtlK1Yta';
const HTTP_AUTH_HEADER = 'Basic ' + Buffer.from(`${HTTP_PROXY_USER}:${HTTP_PROXY_PASS}`).toString('base64');

const STABLE_DOMAINS = [
    'api.kilo.ai', 'kilo.ai',
    'api.openai.com', 'openai.com',
    'openrouter.ai',
    'api.moonshot.cn', 'moonshot.cn',
    'api.moonshot.ai', 'moonshot.ai',
    'api.anthropic.com', 'anthropic.com',
    'api.groq.com', 'groq.com'
];

const PROXY_PORT = 8002;
const HTTP_ONLY_PORT = 8003;

function isStable(host) {
    if (!host) return false;
    return STABLE_DOMAINS.some(d => host === d || host.endsWith('.' + d));
}

// --- Proxy Server ---

function createProxy(port, forceHttp) {
    return net.createServer((clientSocket) => {
        let buffer = Buffer.alloc(0);
        let solved = false;

        const onData = (data) => {
            if (solved) return;
            buffer = Buffer.concat([buffer, data]);
            const str = buffer.toString('binary');
            const end = str.indexOf('\r\n\r\n');

            if (end !== -1) {
                clientSocket.pause();
                clientSocket.removeListener('data', onData);
                solved = true;

                const header = buffer.slice(0, end + 4);
                const extra = buffer.slice(end + 4);
                const lines = header.toString().split('\r\n');
                const req = lines[0].split(' ');
                const method = req[0];

                let host, port_num;
                if (method === 'CONNECT') {
                    const parts = req[1].split(':');
                    host = parts[0];
                    port_num = parseInt(parts[1] || 443);
                } else {
                    try {
                        const u = new URL(req[1]);
                        host = u.hostname;
                        port_num = parseInt(u.port || 80);
                    } catch (e) {
                        clientSocket.end();
                        return;
                    }
                }

                const isLocal = ['localhost', '127.0.0.1'].includes(host) || host.endsWith('.local');
                if (isLocal) {
                    const local = net.createConnection(port_num, host, () => {
                        if (method === 'CONNECT') clientSocket.write('HTTP/1.1 200 Connection Established\r\n\r\n');
                        if (extra.length > 0) local.write(extra);
                        clientSocket.pipe(local);
                        local.pipe(clientSocket);
                    });
                    local.on('error', () => clientSocket.destroy());
                    return;
                }

                if (forceHttp || isStable(host)) {
                    connectHttp(clientSocket, host, port_num, extra, method === 'CONNECT');
                } else {
                    connectSocks(clientSocket, host, port_num, extra, method === 'CONNECT');
                }
            }
        };
        clientSocket.on('data', onData);
        clientSocket.on('error', () => { });
    }).listen(port, '127.0.0.1');
}

function connectSocks(client, host, port, initial, isConnect) {
    const s = net.createConnection(SOCKS_PORT, SOCKS_HOST, () => {
        s.write(Buffer.from([0x05, 0x01, 0x02]));
    });
    let state = 0;
    s.on('data', (d) => {
        try {
            if (state === 0) {
                s.write(Buffer.concat([Buffer.from([0x01, SOCKS_USER.length]), Buffer.from(SOCKS_USER), Buffer.from([SOCKS_PASS.length]), Buffer.from(SOCKS_PASS)]));
                state = 1;
            } else if (state === 1) {
                const h = Buffer.from(host);
                const p = Buffer.alloc(2); p.writeUInt16BE(port);
                s.write(Buffer.concat([Buffer.from([0x05, 0x01, 0x00, 0x03, h.length]), h, p]));
                state = 2;
            } else if (state === 2) {
                if (d[0] !== 0x05 || d[1] !== 0x00) throw 1;
                if (isConnect) client.write('HTTP/1.1 200 OK\r\n\r\n');
                if (initial.length > 0) s.write(initial);
                let skip = (d[3] === 0x01) ? 10 : (d[3] === 0x03) ? 7 + d[4] : 22;
                if (d.length > skip) client.write(d.slice(skip));
                s.pause(); s.removeAllListeners('data');
                client.pipe(s); s.pipe(client);
                s.resume(); client.resume();
            }
        } catch (e) { client.destroy(); s.destroy(); }
    });
    s.on('error', () => client.destroy());
}

function connectHttp(client, host, port, initial, isConnect) {
    const s = net.createConnection(HTTP_PROXY_PORT, HTTP_PROXY_HOST, () => {
        const msg = `CONNECT ${host}:${port} HTTP/1.1\r\nHost: ${host}:${port}\r\nProxy-Authorization: ${HTTP_AUTH_HEADER}\r\nConnection: keep-alive\r\n\r\n`;
        s.write(msg);
    });
    let solved = false;
    let buf = Buffer.alloc(0);
    s.on('data', (d) => {
        if (solved) return;
        buf = Buffer.concat([buf, d]);
        const str = buf.toString('binary');
        const end = str.indexOf('\r\n\r\n');
        if (end !== -1) {
            solved = true;
            const resp = buf.slice(0, end).toString();
            if (resp.includes(' 200')) {
                if (isConnect) client.write('HTTP/1.1 200 Connection Established\r\n\r\n');
                if (initial.length > 0) s.write(initial);
                if (buf.length > end + 4) client.write(buf.slice(end + 4));
                s.pause(); s.removeAllListeners('data');
                client.pipe(s); s.pipe(client);
                s.resume(); client.resume();
            } else { client.destroy(); s.destroy(); }
        }
    });
    s.on('error', () => client.destroy());
    client.on('error', () => s.destroy());
}

createProxy(PROXY_PORT, false);
createProxy(HTTP_ONLY_PORT, true);
console.log(`Bridge V5: 8002(Smart), 8003(HTTP-Only)`);
