�import { useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import Home from './pages/Home';
import Navbar from './components/Navbar';

const queryClient = new QueryClient();

function App() {
    useEffect(() => {
        const tg = window.Telegram?.WebApp;
        if (tg) {
            tg.ready();
            tg.expand();
            // Set header color
            tg.setHeaderColor('secondary_bg_color');
        }
    }, []);

    return (
        <QueryClientProvider client={queryClient}>
            <Router>
                <div className="app-container">
                    <Routes>
                        <Route path="/" element={<Home />} />
                        <Route path="/catalog" element={<Catalog />} />
                        <Route path="/cart" element={<Cart />} />
                        <Route path="/profile" element={<Profile />} />
                    </Routes>
                    <Navbar />
                </div>
            </Router>
        </QueryClientProvider>
    );
}

// Simple placeholders for other routes
const Catalog = () => (
    <div className="p-4">
        <h1 className="text-xl font-bold">Каталог</h1>
        <p className="text-[var(--tg-theme-hint-color)] mt-4 text-center">Раздел в разработке...</p>
    </div>
);

const Cart = () => (
    <div className="p-4">
        <h1 className="text-xl font-bold">Корзина</h1>
        <p className="text-[var(--tg-theme-hint-color)] mt-4 text-center">Ваша корзина пуста</p>
    </div>
);

const Profile = () => (
    <div className="p-4">
        <h1 className="text-xl font-bold">Профиль</h1>
        <p className="text-[var(--tg-theme-hint-color)] mt-4 text-center">Информация профиля скоро здесь появится</p>
    </div>
);

export default App;
�*cascade082Pfile:///Volumes/Macintosh%20HD%20-%20Data/IDE/TGapp/tgshiva/frontend/src/App.tsx