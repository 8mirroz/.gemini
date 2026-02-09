�import React from 'react';
import { ShoppingCart, Star } from 'lucide-react';
import { motion } from 'framer-motion';

export interface Product {
    id: string;
    name: string;
    price: number;
    old_price?: number;
    images: string[];
    category: string;
    in_stock: boolean;
}

interface ProductCardProps {
    product: Product;
    onAddToCart: (product: Product) => void;
}

const ProductCard: React.FC<ProductCardProps> = ({ product, onAddToCart }) => {
    const discount = product.old_price
        ? Math.round(((product.old_price - product.price) / product.old_price) * 100)
        : 0;

    return (
        <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-[var(--tg-theme-bg-color)] rounded-2xl overflow-hidden shadow-sm border border-[var(--tg-theme-hint-color)] flex flex-col h-full"
            style={{ opacity: product.in_stock ? 1 : 0.6 }}
        >
            {/* Product Image */}
            <div className="relative aspect-square">
                <img
                    src={product.images[0] || 'https://via.placeholder.com/400x400?text=No+Image'}
                    alt={product.name}
                    className="w-full h-full object-cover"
                />
                {discount > 0 && (
                    <div className="absolute top-2 left-2 bg-red-500 text-white px-2 py-0.5 rounded-lg text-xs font-bold shadow-md">
                        -{discount}%
                    </div>
                )}
            </div>

            {/* Content */}
            <div className="p-3 flex-grow flex flex-col">
                <p className="text-[var(--tg-theme-hint-color)] text-[10px] uppercase font-bold tracking-tight">
                    {product.category}
                </p>
                <h3 className="text-[var(--tg-theme-text-color)] text-sm font-semibold line-clamp-2 mt-1 leading-tight mb-2 h-8">
                    {product.name}
                </h3>

                {/* Price Section */}
                <div className="mt-auto flex items-baseline gap-1.5">
                    <span className="text-lg font-extrabold text-[var(--tg-theme-text-color)]">
                        {product.price.toLocaleString()} ₽
                    </span>
                    {product.old_price && (
                        <span className="text-xs text-[var(--tg-theme-hint-color)] line-through">
                            {product.old_price.toLocaleString()} ₽
                        </span>
                    )}
                </div>

                {/* Add to Cart Button */}
                <button
                    disabled={!product.in_stock}
                    onClick={() => onAddToCart(product)}
                    className={`w-full mt-3 py-2 rounded-xl flex items-center justify-center gap-2 font-bold text-xs transition-all active:scale-95 ${product.in_stock
                            ? 'bg-[var(--tg-theme-button-color)] text-[var(--tg-theme-button-text-color)] shadow-md'
                            : 'bg-[var(--tg-theme-hint-color)] text-white cursor-not-allowed'
                        }`}
                >
                    <ShoppingCart size={14} />
                    {product.in_stock ? 'В корзину' : 'Нет в наличии'}
                </button>
            </div>
        </motion.div>
    );
};

export default ProductCard;
�*cascade082cfile:///Volumes/Macintosh%20HD%20-%20Data/IDE/TGapp/tgshiva/frontend/src/components/ProductCard.tsx