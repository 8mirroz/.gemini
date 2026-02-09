�import React, { useState } from 'react';
import ProductCard, { Product } from '../components/ProductCard';
import { ShoppingBag } from 'lucide-react';

const mockProducts: Product[] = [
    {
        id: '1',
        name: "Костюм рабочий 'Мастер'",
        price: 2500,
        old_price: 3000,
        category: "Спецодежда",
        images: ["https://via.placeholder.com/400x400?text=Kostum"],
        in_stock: True
    },
    {
        id: '2',
        name: "Ботинки рабочие S3",
        price: 3500,
        category: "Рабочая обувь",
        images: ["https://via.placeholder.com/400x400?text=Shoes"],
        in_stock: True
    },
    {
        id: '3',
        name: "Каска строительная",
        price: 450,
        old_price: 550,
        category: "СИЗ",
        images: ["https://via.placeholder.com/400x400?text=Helmet"],
        in_stock: True
    },
    {
        id: '4',
        name: "Перчатки нитриловые",
        price: 150,
        category: "Защита рук",
        images: ["https://via.placeholder.com/400x400?text=Gloves"],
        in_stock: True
    }
];

const Home: React.FC = () => {
    const [products] = useState<Product[]>(mockProducts);

    const handleAddToCart = (product: Product) => {
        // @ts-ignore
        window.Telegram?.WebApp?.HapticFeedback?.notificationOccurred('success');
        console.log('Added to cart:', product.name);
    };

    return (
        <div className="pb-20">
            {/* Header / Banner */}
            <div className="bg-[var(--tg-theme-secondary-bg-color)] p-6 pt-10 rounded-b-3xl shadow-sm">
                <h1 className="text-2xl font-extrabold flex items-center gap-2">
                    <ShoppingBag className="text-[var(--tg-theme-button-color)]" />
                    TGShiva Store
                </h1>
                <p className="text-[var(--tg-theme-hint-color)] text-sm mt-2">
                    Лучшая спецодежда и инструменты для профессионалов
                </p>
            </div>

            {/* Featured Products */}
            <div className="px-4 mt-8">
                <div className="flex justify-between items-center mb-4">
                    <h2 className="text-lg font-bold">Хиты продаж</h2>
                    <button className="text-[var(--tg-theme-link-color)] text-sm font-semibold">Все</button>
                </div>

                <div className="grid grid-cols-2 gap-4">
                    {products.map(product => (
                        <ProductCard
                            key={product.id}
                            product={product}
                            onAddToCart={handleAddToCart}
                        />
                    ))}
                </div>
            </div>

            {/* Categories Horizontal Scroll */}
            <div className="mt-8 px-4 overflow-hidden">
                <h2 className="text-lg font-bold mb-4">Категории</h2>
                <div className="flex gap-4 overflow-x-auto pb-4 no-scrollbar">
                    {['Спецодежда', 'Обувь', 'СИЗ', 'Инструменты'].map(cat => (
                        <div
                            key={cat}
                            className="px-6 py-3 bg-[var(--tg-theme-secondary-bg-color)] rounded-2xl whitespace-nowrap shadow-sm border border-[var(--tg-theme-hint-color)]/20 font-bold text-sm active:bg-[var(--tg-theme-hint-color)]/10"
                        >
                            {cat}
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
};

export default Home;
�*cascade082Wfile:///Volumes/Macintosh%20HD%20-%20Data/IDE/TGapp/tgshiva/frontend/src/pages/Home.tsx