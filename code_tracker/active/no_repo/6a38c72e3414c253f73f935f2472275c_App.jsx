àimport React, { useState, useEffect } from 'react';

function App() {
    const [serverStatus, setServerStatus] = useState('Checking...');

    useEffect(() => {
        fetch('/api/health')
            .then(res => res.json())
            .then(data => setServerStatus(data.message))
            .catch(err => setServerStatus('Server not responding'));
    }, []);

    return (
        <div className="min-h-screen flex items-center justify-center bg-slate-900 text-white">
            <div className="glass p-12 rounded-2xl shadow-2xl max-w-md w-full animate-in fade-in zoom-in duration-700">
                <h1 className="text-4xl font-bold mb-6 bg-gradient-to-r from-blue-400 to-emerald-400 bg-clip-text text-transparent">
                    RIVO Web
                </h1>
                <p className="text-slate-400 mb-8">
                    Fullstack application initialized with React, Tailwind, and Node.js.
                </p>

                <div className="space-y-4">
                    <div className="flex items-center justify-between p-4 bg-white/5 rounded-lg border border-white/10 hover:border-blue-500/50 transition-colors cursor-default">
                        <span>Backend Status:</span>
                        <span className={`font-mono ${serverStatus === 'Server is running' ? 'text-emerald-400' : 'text-amber-400'}`}>
                            {serverStatus}
                        </span>
                    </div>

                    <div className="flex items-center justify-between p-4 bg-white/5 rounded-lg border border-white/10 hover:border-blue-500/50 transition-colors cursor-default">
                        <span>Frontend:</span>
                        <span className="text-blue-400 font-mono">Vite + React</span>
                    </div>

                    <div className="flex items-center justify-between p-4 bg-white/5 rounded-lg border border-white/10 hover:border-blue-500/50 transition-colors cursor-default">
                        <span>Styling:</span>
                        <span className="text-emerald-400 font-mono">Tailwind CSS</span>
                    </div>
                </div>

                <div className="mt-10">
                    <button className="w-full py-3 px-6 bg-blue-600 hover:bg-blue-500 transition-all rounded-xl font-semibold shadow-lg shadow-blue-500/20 active:scale-95">
                        Get Started
                    </button>
                </div>
            </div>
        </div>
    );
}

export default App;
à*cascade082Dfile:///Volumes/Macintosh%20HD%20-%20Data/IDE/RIVO%20web/src/App.jsx