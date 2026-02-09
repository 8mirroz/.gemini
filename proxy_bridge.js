const net = require('net');
const { URL } = require('url');

// Configuration
const SOCKS_HOST = '92.113.219.120';
const SOCKS_PORT = 56149;
const SOCKS_USER = 'Dh3lUxDFdK4T4Xo';
const SOCKS_PASS = 'ST80I3aHBQQQM6i';
const LOCAL_PORT = 8002;

const server = net.createServer((clientSocket) => {
    let buffer = Buffer.alloc(0);
    let isHandshakeComplete = false;

    const onData = (data) => {
        if (isHandshakeComplete) return; // Should not happen if we remove listener

        buffer = Buffer.concat([buffer, data]);

        // Check for double CRLF
        const str = buffer.toString('binary'); // use binary to avoid encoding issues with mixed content
        const headerEnd = str.indexOf('\r\n\r\n');

        if (headerEnd !== -1) {
            // We have the full header
            clientSocket.pause(); // Stop flowing data while we setup SOCKS
            clientSocket.removeListener('data', onData); // Stop listening to this initial handshake
            isHandshakeComplete = true;

            const headerBytes = buffer.slice(0, headerEnd + 4);
            const remainingBytes = buffer.slice(headerEnd + 4);

            const lines = headerBytes.toString().split('\r\n');
            const requestLine = lines[0].split(' ');
            const method = requestLine[0];
            const urlParts = requestLine[1].split(':');

            let targetHost, targetPort;

            if (method === 'CONNECT') {
                targetHost = urlParts[0];
                targetPort = parseInt(urlParts[1] || 443);
            } else {
                // Fallback for non-CONNECT (standard HTTP proxy)
                try {
                    const u = new URL(requestLine[1]);
                    targetHost = u.hostname;
                    targetPort = parseInt(u.port || 80);
                } catch (e) {
                    console.error('Invalid URL:', requestLine[1]);
                    clientSocket.end();
                    return;
                }
            }

            const BYPASS_LIST = ['localhost', '127.0.0.1'];
            const shouldBypass = BYPASS_LIST.some(domain => targetHost === domain || targetHost.endsWith('.' + domain));

            if (shouldBypass) {
                console.log(`Bypassing SOCKS for local connection: ${targetHost}:${targetPort}`);
                const localSocket = net.createConnection(targetPort, targetHost, () => {
                    if (method === 'CONNECT') {
                        clientSocket.write('HTTP/1.1 200 Connection Established\r\n\r\n');
                    }
                    if (remainingBytes && remainingBytes.length > 0) {
                        localSocket.write(remainingBytes);
                    }
                    clientSocket.pipe(localSocket);
                    localSocket.pipe(clientSocket);
                });
                localSocket.on('error', (err) => {
                    console.error(`Local Connection Error (${targetHost}:${targetPort}):`, err.message);
                    clientSocket.destroy();
                });
                return;
            }

            console.log(`Connection: ${method} ${targetHost}:${targetPort}`);
            connectSocks(clientSocket, targetHost, targetPort, remainingBytes, method === 'CONNECT');
        }
    };

    clientSocket.on('data', onData);

    clientSocket.on('error', (err) => {
        // console.error('Client Socket Error:', err.message);
    });
});

function connectSocks(clientSocket, targetHost, targetPort, initialData, isConnectMethod) {
    const socksSocket = net.createConnection(SOCKS_PORT, SOCKS_HOST, () => {
        socksSocket.write(Buffer.from([0x05, 0x01, 0x02])); // Auth user/pass
    });

    let step = 0;

    socksSocket.on('data', (data) => {
        try {
            if (step === 0) {
                // Expect 0x05 0x02
                if (data[0] !== 0x05 || data[1] !== 0x02) throw new Error('Auth rejected');

                // Auth
                const userBuf = Buffer.from(SOCKS_USER);
                const passBuf = Buffer.from(SOCKS_PASS);
                const authMsg = Buffer.concat([
                    Buffer.from([0x01, userBuf.length]),
                    userBuf,
                    Buffer.from([passBuf.length]),
                    passBuf
                ]);
                socksSocket.write(authMsg);
                step = 1;

            } else if (step === 1) {
                // Expect 0x01 0x00
                if (data[0] !== 0x01 || data[1] !== 0x00) throw new Error('Auth failed');

                // Connect
                const hostBuf = Buffer.from(targetHost);
                const portBuf = Buffer.alloc(2);
                portBuf.writeUInt16BE(targetPort);

                const cmdMsg = Buffer.concat([
                    Buffer.from([0x05, 0x01, 0x00, 0x03, hostBuf.length]),
                    hostBuf,
                    portBuf
                ]);
                socksSocket.write(cmdMsg);
                step = 2;

            } else if (step === 2) {
                // Expect 0x05 0x00
                if (data[0] !== 0x05 || data[1] !== 0x00) throw new Error('SOCKS connect failed');

                // Connected!
                step = 3;

                // 1. Send response to client
                if (isConnectMethod) {
                    clientSocket.write('HTTP/1.1 200 Connection Established\r\n\r\n');
                } else {
                    // For non-CONNECT, we don't send 200 OK ourselves, we just pipe the SOCKS connection.
                    // BUT we already consumed the header from clientSocket. We need to Re-send it to SOCKS?
                    // Actually, standard HTTP proxy: Client sends "GET http://target/..." to Proxy.
                    // Proxy connects to Target. Proxy sends "GET /..." to Target.
                    // This simple bridge doesn't rewrite request lines easily.
                    // But luckily we only care about HTTPS (CONNECT) for openai/gemini.
                }

                // 2. Send any buffered data to SOCKS (e.g. if client sent data optimistically)
                if (initialData && initialData.length > 0) {
                    socksSocket.write(initialData);
                }

                // 3. Pipe sockets
                // We must handle the REST of the current 'data' chunk if distinct? 
                // No, in step 2 we handled the response packet.
                // If the SOCKS response contained extra data (from target), we must write it to client.
                // SOCKS response is fixed length usually? 
                // Response: 05 00 00 01/03/04 [addr] [port].
                // We should parse it to find where real data starts.
                // 4 bytes + (1 byte addr type) + addr + 2 bytes port.

                let limit = 0;
                if (data[3] === 0x01) limit = 4 + 4 + 2; // IPv4
                else if (data[3] === 0x03) limit = 4 + 1 + data[4] + 2; // Domain
                else if (data[3] === 0x04) limit = 4 + 16 + 2; // IPv6

                if (data.length > limit) {
                    const payload = data.slice(limit);
                    clientSocket.write(payload);
                }

                // Remove this listener so pipe takes over
                socksSocket.removeListener('data', arguments.callee); // clean way to remove current listener? 
                // Actually 'data' listener on socksSocket needs to be removed.
                // But we can't easily reference the lambda.
                // Let's just pause, removeAllListeners('data'), resume.

                socksSocket.pause();
                socksSocket.removeAllListeners('data');

                clientSocket.pipe(socksSocket);
                socksSocket.pipe(clientSocket);

                socksSocket.resume();
                clientSocket.resume();
            }
        } catch (err) {
            console.error(`SOCKS Handshake Error (${targetHost}:${targetPort}):`, err.message);
            clientSocket.destroy();
            socksSocket.destroy();
        }
    });

    socksSocket.on('error', (err) => {
        // console.error('SOCKS Socket Error:', err.message);
        clientSocket.destroy();
    });

    clientSocket.on('close', () => socksSocket.destroy());
    socksSocket.on('close', () => clientSocket.destroy());
}

server.listen(LOCAL_PORT, () => {
    console.log(`HTTP->SOCKS Bridge (v2) listening on port ${LOCAL_PORT}`);
});
