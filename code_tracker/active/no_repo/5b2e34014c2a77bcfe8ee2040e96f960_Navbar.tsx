�import React from 'react';
import { Home, Grid, ShoppingCart, User } from 'lucide-react';
import { Link, useLocation } from 'react-router-dom';

const Navbar: React.FC = () => {
    const location = useLocation();

    const navItems = [
        { icon: Home, label: 'Главная', path: '/' },
        { icon: Grid, label: 'Каталог', path: '/catalog' },
        { icon: ShoppingCart, label: 'Корзина', path: '/cart' },
        { icon: User, label: 'Профиль', path: '/profile' },
    ];

    return (
        <nav className="fixed bottom-0 left-0 right-0 bg-[var(--tg-theme-secondary-bg-color)] border-t border-[var(--tg-theme-hint-color)]/20 px-4 py-2 flex justify-between items-center z-50 backdrop-blur-md pb-[env(safe-area-inset-bottom)]">
            {navItems.map((item) => {
                const isActive = location.pathname === item.path;
                return (
                    <Link
                        key={item.path}
                        to={item.path}
                        className={`flex flex-col items-center gap-1 transition-all ${isActive
                                ? 'text-[var(--tg-theme-link-color)]'
                                : 'text-[var(--tg-theme-hint-color)]'
                            }`}
                    >
                        <item.icon size={22} fill={isActive ? 'currentColor' : 'none'} strokeWidth={isActive ? 2.5 : 2} />
                        <span className="text-[10px] font-medium">{item.label}</span>
                    </Link>
                );
            })}
        </nav>
    );
};

export default Navbar;
�*cascade082^file:///Volumes/Macintosh%20HD%20-%20Data/IDE/TGapp/tgshiva/frontend/src/components/Navbar.tsx