<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# 🚀 Ralph Loop: Product Templates + Custom Gates + Web UI (Часть 2/3)

Продолжаем! Теперь интеграция с вашими product templates и расширенная функциональность.[^1]

***

## ⭐ 3. PRODUCT TEMPLATES INTEGRATION

### 3.1 Ralph Presets: `templates/ralph_presets.py`

```python
"""
Ralph Loop Presets для Product Templates
Оптимизированные конфигурации для E-commerce, WebApp, Telegram
"""

from typing import Dict, Any, List
from dataclasses import dataclass
from utils.ralph_loop import RalphConfig, RalphMode


# ============================================================================
# PRODUCT-SPECIFIC PRESETS
# ============================================================================

@dataclass
class ProductPreset:
    """Пресет для конкретного типа продукта"""
    name: str
    description: str
    ralph_config: RalphConfig
    quality_gates: List[str]
    acceptance_criteria: Dict[str, Any]
    custom_validation: Dict[str, Any]
    estimated_cost: float
    estimated_duration_min: int


# === E-COMMERCE PRESET ===
ECOMMERCE_PRESET = ProductPreset(
    name="E-commerce",
    description="Online store with payment processing, cart, product catalog",
    ralph_config=RalphConfig(
        mode=RalphMode.DEEP,
        scope=['all', 'security', 'performance', 'tests', 'seo'],
        max_iterations=10,
        cost_limit_usd=0.50,
        initial_model='gemini-2.0-pro',
        quality_gates=[
            'build_success',
            'lint_pass',
            'type_check',
            'tests_pass',
            'security_check',       # Критично для payment
            'performance_check',    # Page load < 2s
            'accessibility_check',  # WCAG 2.2
            'seo_check'            # Meta tags, structured data
        ],
        show_progress=True,
        allow_interrupt=True,
        adaptive_degradation=True
    ),
    quality_gates=[
        'build_success',
        'security_check',      # PCI DSS compliance hints
        'performance_check',   # Lighthouse score > 80
        'accessibility_check', # WCAG Level AA
        'seo_check'           # Structured data (Product schema)
    ],
    acceptance_criteria={
        'build_success': True,
        'security_score': 90,      # 0-100 scale
        'performance_score': 80,   # Lighthouse
        'accessibility_score': 85, # axe-core
        'seo_valid': True,
        'payment_validation': True # Stripe/PayPal integration check
    },
    custom_validation={
        'payment_providers': ['stripe', 'paypal'],
        'required_pages': ['product', 'cart', 'checkout', 'thank-you'],
        'required_components': ['ProductCard', 'ShoppingCart', 'CheckoutForm'],
        'responsive_breakpoints': [320, 768, 1024, 1440]
    },
    estimated_cost=0.45,
    estimated_duration_min=15
)


# === WEB APP (SaaS) PRESET ===
WEBAPP_PRESET = ProductPreset(
    name="Web App (SaaS)",
    description="Dashboard, authentication, real-time features",
    ralph_config=RalphConfig(
        mode=RalphMode.STANDARD,
        scope=['code_gen', 'refactor', 'tests', 'security'],
        max_iterations=8,
        cost_limit_usd=0.30,
        initial_model='gemini-2.0-pro',
        quality_gates=[
            'build_success',
            'lint_pass',
            'type_check',
            'tests_pass',
            'security_check',
            'architecture_check'  # SOLID principles
        ],
        show_progress=True,
        allow_interrupt=True,
        adaptive_degradation=True
    ),
    quality_gates=[
        'build_success',
        'type_check',          # TypeScript strict mode
        'tests_pass',          # Unit + Integration
        'security_check',      # Auth validation
        'architecture_check'   # Clean architecture
    ],
    acceptance_criteria={
        'build_success': True,
        'type_coverage': 95,   # % of typed code
        'test_coverage': 80,   # % code coverage
        'security_score': 85,
        'architecture_score': 80  # SOLID compliance
    },
    custom_validation={
        'auth_providers': ['jwt', 'oauth'],
        'required_features': ['dashboard', 'user-profile', 'settings'],
        'state_management': ['redux', 'zustand', 'context'],
        'api_patterns': ['REST', 'GraphQL'],
        'realtime_support': True  # WebSocket/SSE
    },
    estimated_cost=0.25,
    estimated_duration_min=10
)


# === TELEGRAM BOT/MINI APP PRESET ===
TELEGRAM_PRESET = ProductPreset(
    name="Telegram Bot/Mini App",
    description="Telegram integration with Web App, payments, inline keyboards",
    ralph_config=RalphConfig(
        mode=RalphMode.STANDARD,
        scope=['code_gen', 'tests', 'telegram_specific'],
        max_iterations=6,
        cost_limit_usd=0.20,
        initial_model='gemini-2.0-flash',  # Cheaper для bot logic
        quality_gates=[
            'build_success',
            'lint_pass',
            'tests_pass',
            'telegram_api_check'  # Custom gate
        ],
        show_progress=True,
        allow_interrupt=True,
        adaptive_degradation=True
    ),
    quality_gates=[
        'build_success',
        'tests_pass',
        'telegram_api_check'  # Validate API calls
    ],
    acceptance_criteria={
        'build_success': True,
        'telegram_api_valid': True,
        'webhook_configured': True,
        'commands_registered': True
    },
    custom_validation={
        'telegram_features': [
            'commands',           # /start, /help
            'inline_keyboards',   # Buttons
            'web_app',           # Mini App
            'payments'           # Telegram Stars/TON
        ],
        'required_handlers': ['message', 'callback_query', 'inline_query'],
        'error_handling': True,  # Telegram-specific error codes
        'rate_limiting': True    # Avoid hitting API limits
    },
    estimated_cost=0.15,
    estimated_duration_min=7
)


# === LANDING PAGE PRESET ===
LANDING_PRESET = ProductPreset(
    name="Landing Page",
    description="Marketing page with SEO, performance, mobile-first",
    ralph_config=RalphConfig(
        mode=RalphMode.MINIMAL,
        scope=['syntax', 'performance', 'seo'],
        max_iterations=4,
        cost_limit_usd=0.08,
        initial_model='gemini-2.0-flash',
        quality_gates=[
            'build_success',
            'performance_check',
            'seo_check',
            'accessibility_check'
        ],
        show_progress=False,  # Quick & silent
        allow_interrupt=False,
        adaptive_degradation=False
    ),
    quality_gates=[
        'build_success',
        'performance_check',  # Lighthouse 90+
        'seo_check',         # Meta tags, OG
        'accessibility_check' # Basic WCAG
    ],
    acceptance_criteria={
        'build_success': True,
        'performance_score': 90,
        'seo_valid': True,
        'mobile_friendly': True
    },
    custom_validation={
        'required_sections': ['hero', 'features', 'cta', 'footer'],
        'meta_tags': ['title', 'description', 'og:image', 'twitter:card'],
        'performance_budget': {
            'first_contentful_paint': 1.5,  # seconds
            'largest_contentful_paint': 2.5,
            'total_blocking_time': 300,     # ms
            'cumulative_layout_shift': 0.1
        }
    },
    estimated_cost=0.06,
    estimated_duration_min=3
)


# === REGISTRY ===
PRODUCT_PRESETS: Dict[str, ProductPreset] = {
    'ecommerce': ECOMMERCE_PRESET,
    'webapp': WEBAPP_PRESET,
    'telegram': TELEGRAM_PRESET,
    'landing': LANDING_PRESET
}


# ============================================================================
# PRESET LOADER
# ============================================================================

def get_preset(product_type: str) -> ProductPreset:
    """Получение пресета по типу продукта"""
    preset = PRODUCT_PRESETS.get(product_type.lower())
    
    if not preset:
        raise ValueError(
            f"Unknown product type: {product_type}. "
            f"Available: {', '.join(PRODUCT_PRESETS.keys())}"
        )
    
    return preset


def list_presets() -> List[ProductPreset]:
    """Список всех доступных пресетов"""
    return list(PRODUCT_PRESETS.values())


# ============================================================================
# PRESET-AWARE ORCHESTRATOR
# ============================================================================

async def generate_with_preset(
    product_type: str,
    task: str,
    additional_requirements: Dict[str, Any] = None
):
    """
    Генерация кода с автоматическим выбором пресета
    
    Example:
        result = await generate_with_preset(
            product_type='ecommerce',
            task='create product catalog with filters',
            additional_requirements={'payment_provider': 'stripe'}
        )
    """
    from agents.orchestrator import Orchestrator
    from utils.ralph_loop import RalphLoop
    
    # Загружаем пресет
    preset = get_preset(product_type)
    
    print(f"🎯 Using preset: {preset.name}")
    print(f"   Estimated cost: ${preset.estimated_cost:.2f}")
    print(f"   Estimated time: {preset.estimated_duration_min} minutes")
    
    # Создаём orchestrator
    orchestrator = Orchestrator(enable_minimal_loop=False)
    
    # Базовая генерация
    result = await orchestrator.execute(task)
    
    # Применяем Ralph Loop с preset конфигурацией
    ralph = RalphLoop(config=preset.ralph_config)
    
    # Объединяем критерии
    acceptance_criteria = preset.acceptance_criteria.copy()
    if additional_requirements:
        acceptance_criteria.update(additional_requirements)
    
    # Контекст с preset validation rules
    context = {
        'product_type': product_type,
        'preset_name': preset.name,
        'custom_validation': preset.custom_validation
    }
    
    # Запускаем Ralph Loop
    ralph_result = await ralph.run(
        initial_code=result['code'],
        acceptance_criteria=acceptance_criteria,
        context=context
    )
    
    return {
        'code': ralph_result.final_code,
        'preset': preset.name,
        'ralph_result': ralph_result,
        'plan': result['plan'],
        'architecture': result['architecture']
    }
```


***

### 3.2 E-commerce Specific: `templates/integrations/ecommerce_ralph.py`

```python
"""
E-commerce specific Ralph Loop integration
Payment validation, performance optimization, SEO checks
"""

from typing import Dict, Any, List
import re
from utils.quality_gates import QualityGates, GateResult


class EcommerceQualityGates(QualityGates):
    """Extended quality gates для E-commerce"""
    
    async def _check_payment_integration(self, code: str, context: Dict) -> GateResult:
        """
        Проверка интеграции платёжных систем
        
        Validates:
        - Stripe/PayPal SDK usage
        - Error handling
        - Webhook handlers
        - PCI compliance hints
        """
        issues = []
        
        payment_providers = context.get('custom_validation', {}).get('payment_providers', [])
        
        for provider in payment_providers:
            if provider == 'stripe':
                # Проверка Stripe integration
                if 'stripe' not in code.lower():
                    issues.append(f"Stripe integration not found")
                    continue
                
                # Проверка секретов (не должны быть hardcoded)
                if re.search(r'sk_live_[a-zA-Z0-9]+', code):
                    issues.append("⚠️ SECURITY: Stripe secret key hardcoded!")
                
                # Проверка webhook handler
                if 'webhook' not in code.lower() and 'stripe.event' not in code.lower():
                    issues.append("Stripe webhook handler missing")
            
            elif provider == 'paypal':
                if 'paypal' not in code.lower():
                    issues.append(f"PayPal integration not found")
        
        if issues:
            return GateResult(
                passed=False,
                message=f"Payment integration issues: {len(issues)}",
                details={'issues': issues}
            )
        
        return GateResult(passed=True, message="Payment integration valid")
    
    
    async def _check_product_schema(self, code: str, context: Dict) -> GateResult:
        """
        Проверка structured data (Schema.org Product)
        
        Required for SEO: Google Shopping, Rich Snippets
        """
        
        required_fields = [
            'name',
            'image',
            'description',
            'sku',
            'brand',
            'offers' # with price, availability
        ]
        
        # Ищем JSON-LD или Microdata
        has_schema = False
        missing_fields = []
        
        if 'application/ld+json' in code or 'itemscope' in code:
            has_schema = True
            
            # Проверяем наличие обязательных полей
            for field in required_fields:
                if field not in code:
                    missing_fields.append(field)
        else:
            return GateResult(
                passed=False,
                message="Product schema (Schema.org) not found",
                details={'hint': 'Add JSON-LD structured data'}
            )
        
        if missing_fields:
            return GateResult(
                passed=False,
                message=f"Product schema missing fields: {', '.join(missing_fields)}",
                details={'missing': missing_fields}
            )
        
        return GateResult(passed=True, message="Product schema valid")
    
    
    async def _check_cart_functionality(self, code: str, context: Dict) -> GateResult:
        """Проверка корзины: add/remove/update/clear"""
        
        required_functions = ['addToCart', 'removeFromCart', 'updateQuantity', 'clearCart']
        missing = []
        
        for func in required_functions:
            # Ищем функцию в разных форматах
            patterns = [
                rf'function {func}',
                rf'const {func}',
                rf'{func}:',  # Object method
                rf'def {func}',  # Python
            ]
            
            if not any(re.search(pattern, code) for pattern in patterns):
                missing.append(func)
        
        if missing:
            return GateResult(
                passed=False,
                message=f"Cart functions missing: {', '.join(missing)}",
                details={'missing': missing}
            )
        
        return GateResult(passed=True, message="Cart functionality complete")
    
    
    async def _check_responsive_product_grid(self, code: str, context: Dict) -> GateResult:
        """Проверка responsive grid для каталога"""
        
        breakpoints = context.get('custom_validation', {}).get('responsive_breakpoints', [])
        
        # Ищем CSS Grid или Flexbox с media queries
        has_grid = 'display: grid' in code or 'display: flex' in code
        has_media_queries = '@media' in code
        
        if not has_grid:
            return GateResult(
                passed=False,
                message="Product grid layout not found (use CSS Grid/Flexbox)"
            )
        
        if not has_media_queries and len(breakpoints) > 1:
            return GateResult(
                passed=False,
                message="Responsive breakpoints missing (no @media queries)"
            )
        
        return GateResult(passed=True, message="Responsive product grid valid")
    
    
    async def _run_gate(self, gate: str, code: str, context: Dict) -> GateResult:
        """Override для добавления e-commerce gates"""
        
        # E-commerce specific gates
        if gate == 'payment_integration':
            return await self._check_payment_integration(code, context)
        elif gate == 'product_schema':
            return await self._check_product_schema(code, context)
        elif gate == 'cart_functionality':
            return await self._check_cart_functionality(code, context)
        elif gate == 'responsive_grid':
            return await self._check_responsive_product_grid(code, context)
        
        # Fallback to parent
        return await super()._run_gate(gate, code, context)


# ============================================================================
# E-COMMERCE TEMPLATES
# ============================================================================

ECOMMERCE_TEMPLATES = {
    'product_card': '''
<!-- Product Card Component -->
<div class="product-card" itemscope itemtype="https://schema.org/Product">
    <img itemprop="image" src="{{image}}" alt="{{name}}">
    <h3 itemprop="name">{{name}}</h3>
    <p itemprop="description">{{description}}</p>
    
    <div itemprop="offers" itemscope itemtype="https://schema.org/Offer">
        <span itemprop="price" content="{{price}}">{{formattedPrice}}</span>
        <meta itemprop="priceCurrency" content="USD">
        <link itemprop="availability" href="https://schema.org/InStock">
    </div>
    
    <button onclick="addToCart('{{id}}')">Add to Cart</button>
</div>
''',
    
    'checkout_form': '''
<!-- Checkout Form with Stripe -->
<form id="checkout-form">
    <div id="card-element"></div>
    <button type="submit">Pay ${{amount}}</button>
</form>

<script src="https://js.stripe.com/v3/"></script>
<script>
const stripe = Stripe(STRIPE_PUBLIC_KEY); // From env, not hardcoded
const elements = stripe.elements();
const cardElement = elements.create('card');
cardElement.mount('#card-element');

document.getElementById('checkout-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    try {
        const {paymentMethod, error} = await stripe.createPaymentMethod({
            type: 'card',
            card: cardElement
        });
        
        if (error) {
            console.error(error);
            showError(error.message);
            return;
        }
        
        // Send to backend
        const response = await fetch('/api/checkout', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                paymentMethodId: paymentMethod.id,
                amount: {{amount}}
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            window.location.href = '/thank-you';
        }
    } catch (err) {
        console.error('Payment failed:', err);
        showError('Payment processing error');
    }
});
</script>
'''
}


async def generate_ecommerce_component(component_type: str, data: Dict[str, Any]) -> str:
    """
    Генерация e-commerce компонента с автоматической валидацией
    
    Example:
        component = await generate_ecommerce_component(
            'product_card',
            {'name': 'Laptop', 'price': 999.99, 'image': '/laptop.jpg'}
        )
    """
    from utils.ralph_loop import RalphLoop, RalphMode
    
    # Получаем шаблон
    template = ECOMMERCE_TEMPLATES.get(component_type)
    if not template:
        raise ValueError(f"Unknown component: {component_type}")
    
    # Подставляем данные
    code = template
    for key, value in data.items():
        code = code.replace(f"{{{{{key}}}}}", str(value))
    
    # Валидируем через Ralph Loop с e-commerce gates
    ralph = RalphLoop(mode=RalphMode.MINIMAL)
    ralph.gates = EcommerceQualityGates()  # Используем расширенные gates
    
    result = await ralph.run(
        initial_code=code,
        acceptance_criteria={'build_success': True, 'product_schema': True},
        context={'product_type': 'ecommerce', 'component': component_type}
    )
    
    return result.final_code
```


***

### 3.3 Telegram Specific: `templates/integrations/telegram_ralph.py`

```python
"""
Telegram Bot/Mini App specific Ralph Loop integration
"""

from typing import Dict, Any
import re
from utils.quality_gates import QualityGates, GateResult


class TelegramQualityGates(QualityGates):
    """Extended quality gates для Telegram"""
    
    async def _check_telegram_api(self, code: str, context: Dict) -> GateResult:
        """
        Проверка Telegram Bot API usage
        
        Validates:
        - Correct API methods
        - Error handling (Telegram-specific codes)
        - Rate limiting
        - Webhook vs polling
        """
        issues = []
        
        # Проверка библиотеки
        telegram_libs = ['python-telegram-bot', 'aiogram', 'telebot', 'grammy']
        has_lib = any(lib in code for lib in telegram_libs)
        
        if not has_lib:
            issues.append("Telegram Bot library not imported")
        
        # Проверка токена (не должен быть hardcoded)
        if re.search(r'\d{10}:[A-Za-z0-9_-]{35}', code):
            issues.append("⚠️ SECURITY: Bot token hardcoded!")
        
        # Проверка обработчиков
        required_handlers = context.get('custom_validation', {}).get('required_handlers', [])
        for handler in required_handlers:
            if handler not in code:
                issues.append(f"Missing handler: {handler}")
        
        # Проверка error handling
        telegram_error_codes = ['400', '401', '403', '404', '429', '500']
        has_error_handling = any(code in code for code in telegram_error_codes)
        
        if not has_error_handling:
            issues.append("Telegram-specific error handling missing")
        
        if issues:
            return GateResult(
                passed=False,
                message=f"Telegram API issues: {len(issues)}",
                details={'issues': issues}
            )
        
        return GateResult(passed=True, message="Telegram API integration valid")
    
    
    async def _check_commands(self, code: str, context: Dict) -> GateResult:
        """Проверка bot commands (/start, /help, etc)"""
        
        essential_commands = ['/start', '/help']
        missing = []
        
        for cmd in essential_commands:
            if cmd not in code:
                missing.append(cmd)
        
        if missing:
            return GateResult(
                passed=False,
                message=f"Essential commands missing: {', '.join(missing)}",
                details={'missing': missing}
            )
        
        return GateResult(passed=True, message="Bot commands configured")
    
    
    async def _check_inline_keyboard(self, code: str, context: Dict) -> GateResult:
        """Проверка inline keyboard implementation"""
        
        if 'inline_keyboards' not in context.get('custom_validation', {}).get('telegram_features', []):
            return GateResult(passed=True, message="Inline keyboards not required")
        
        # Ищем InlineKeyboardMarkup/InlineKeyboardButton
        patterns = [
            'InlineKeyboardMarkup',
            'InlineKeyboardButton',
            'reply_markup'
        ]
        
        has_keyboard = any(pattern in code for pattern in patterns)
        
        if not has_keyboard:
            return GateResult(
                passed=False,
                message="Inline keyboard not implemented"
            )
        
        # Проверка callback_query handler
        if 'callback_query' not in code:
            return GateResult(
                passed=False,
                message="Callback query handler missing (for inline buttons)"
            )
        
        return GateResult(passed=True, message="Inline keyboard implemented")
    
    
    async def _check_web_app(self, code: str, context: Dict) -> GateResult:
        """Проверка Telegram Mini App integration"""
        
        if 'web_app' not in context.get('custom_validation', {}).get('telegram_features', []):
            return GateResult(passed=True, message="Web App not required")
        
        # Проверка WebApp API
        webapp_required = [
            'window.Telegram.WebApp',
            'MainButton',
            'BackButton'
        ]
        
        missing = [item for item in webapp_required if item not in code]
        
        if missing:
            return GateResult(
                passed=False,
                message=f"Telegram WebApp API missing: {', '.join(missing)}"
            )
        
        return GateResult(passed=True, message="Telegram Mini App integration valid")
    
    
    async def _run_gate(self, gate: str, code: str, context: Dict) -> GateResult:
        """Override для Telegram gates"""
        
        if gate == 'telegram_api_check':
            return await self._check_telegram_api(code, context)
        elif gate == 'commands_check':
            return await self._check_commands(code, context)
        elif gate == 'inline_keyboard_check':
            return await self._check_inline_keyboard(code, context)
        elif gate == 'web_app_check':
            return await self._check_web_app(code, context)
        
        return await super()._run_gate(gate, code, context)


# ============================================================================
# TELEGRAM TEMPLATES
# ============================================================================

TELEGRAM_TEMPLATES = {
    'basic_bot': '''
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Bot token from environment (never hardcode!)
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler for /start command"""
    await update.message.reply_text(
        'Welcome! Use /help to see available commands.'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler for /help command"""
    help_text = """
Available commands:
/start - Start the bot
/help - Show this help message
"""
    await update.message.reply_text(help_text)

def main():
    """Start the bot"""
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Register handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    
    # Error handler
    async def error_handler(update, context):
        print(f'Update {update} caused error {context.error}')
    
    application.add_error_handler(error_handler)
    
    # Run bot
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
''',
    
    'inline_keyboard_bot': '''
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show menu with inline buttons"""
    keyboard = [
        [InlineKeyboardButton("Option 1", callback_data='opt1')],
        [InlineKeyboardButton("Option 2", callback_data='opt2')],
        [InlineKeyboardButton("Help", callback_data='help')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        'Please choose:',
        reply_markup=reply_markup
    )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle button presses"""
    query = update.callback_query
    await query.answer()  # Acknowledge button press
    
    if query.data == 'opt1':
        await query.edit_message_text(text="You selected Option 1")
    elif query.data == 'opt2':
        await query.edit_message_text(text="You selected Option 2")
    elif query.data == 'help':
        await query.edit_message_text(text="Help information here")

# Register handlers
application.add_handler(CommandHandler("menu", menu))
application.add_handler(CallbackQueryHandler(button_callback))
''',
    
    'mini_app': '''
<!DOCTYPE html>
<html>
<head>
    <title>Telegram Mini App</title>
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
    <style>
        body {
            font-family: var(--tg-theme-text-color);
            background: var(--tg-theme-bg-color);
            color: var(--tg-theme-text-color);
        }
    </style>
</head>
<body>
    <h1>Telegram Mini App</h1>
    <button id="mainButton">Click Me</button>
    
    <script>
        // Initialize Telegram WebApp
        let tg = window.Telegram.WebApp;
        tg.expand();  // Expand to full height
        
        // Theme colors
        document.body.style.backgroundColor = tg.themeParams.bg_color;
        
        // Main button
        tg.MainButton.text = "Send Data";
        tg.MainButton.show();
        tg.MainButton.onClick(() => {
            tg.sendData(JSON.stringify({
                action: 'submit',
                value: 'test'
            }));
        });
        
        // Back button
        tg.BackButton.show();
        tg.BackButton.onClick(() => {
            tg.close();
        });
    </script>
</body>
</html>
'''
}
```


***

### 3.4 WebApp Specific: `templates/integrations/webapp_ralph.py`

```python
"""
Web App (SaaS) specific Ralph Loop integration
Authentication, real-time features, state management
"""

from typing import Dict, Any
import re
from utils.quality_gates import QualityGates, GateResult


class WebAppQualityGates(QualityGates):
    """Extended quality gates для Web Apps"""
    
    async def _check_authentication(self, code: str, context: Dict) -> GateResult:
        """
        Проверка authentication implementation
        
        Validates:
        - JWT/OAuth setup
        - Protected routes
        - Token refresh
        - Logout functionality
        """
        issues = []
        
        auth_providers = context.get('custom_validation', {}).get('auth_providers', [])
        
        for provider in auth_providers:
            if provider == 'jwt':
                # Проверка JWT implementation
                jwt_patterns = ['jsonwebtoken', 'jwt.sign', 'jwt.verify', 'Bearer']
                if not any(pattern in code for pattern in jwt_patterns):
                    issues.append("JWT implementation not found")
                
                # Проверка секрета (не hardcoded)
                if re.search(r'secret["\']?\s*[:=]\s*["\'][^"\']+["\']', code, re.I):
                    issues.append("⚠️ JWT secret may be hardcoded")
            
            elif provider == 'oauth':
                # Проверка OAuth flow
                oauth_patterns = ['oauth', 'authorize', 'callback', 'access_token']
                if not any(pattern in code for pattern in oauth_patterns):
                    issues.append("OAuth implementation not found")
        
        # Проверка protected routes
        if 'middleware' not in code and 'authenticate' not in code:
            issues.append("Route protection middleware missing")
        
        if issues:
            return GateResult(
                passed=False,
                message=f"Authentication issues: {len(issues)}",
                details={'issues': issues}
            )
        
        return GateResult(passed=True, message="Authentication implementation valid")
    
    
    async def _check_state_management(self, code: str, context: Dict) -> GateResult:
        """Проверка state management (Redux/Zustand/Context)"""
        
        state_libs = context.get('custom_validation', {}).get('state_management', [])
        
        if not state_libs:
            return GateResult(passed=True, message="State management not required")
        
        found_lib = None
        for lib in state_libs:
            if lib in code.lower():
                found_lib = lib
                break
        
        if not found_lib:
            return GateResult(
                passed=False,
                message=f"State management not found (expected: {', '.join(state_libs)})"
            )
        
        # Проверка структуры (для Redux)
        if found_lib == 'redux':
            required = ['store', 'reducer', 'action']
            missing = [item for item in required if item not in code.lower()]
            
            if missing:
                return GateResult(
                    passed=False,
                    message=f"Redux structure incomplete: missing {', '.join(missing)}"
                )
        
        return GateResult(passed=True, message=f"State management ({found_lib}) implemented")
    
    
    async def _check_api_layer(self, code: str, context: Dict) -> GateResult:
        """Проверка API layer (REST/GraphQL)"""
        
        api_patterns = context.get('custom_validation', {}).get('api_patterns', [])
        
        if not api_patterns:
            return GateResult(passed=True, message="API not required")
        
        found_pattern = None
        
        if 'REST' in api_patterns:
            rest_methods = ['GET', 'POST', 'PUT', 'DELETE', 'fetch', 'axios']
            if any(method in code for method in rest_methods):
                found_pattern = 'REST'
        
        if 'GraphQL' in api_patterns:
            graphql_patterns = ['query', 'mutation', 'apollo', 'graphql']
            if any(pattern in code for pattern in graphql_patterns):
                found_pattern = 'GraphQL'
        
        if not found_pattern:
            return GateResult(
                passed=False,
                message=f"API layer not found (expected: {', '.join(api_patterns)})"
            )
        
        # Проверка error handling
        if 'catch' not in code and 'error' not in code.lower():
            return GateResult(
                passed=False,
                message="API error handling missing"
            )
        
        return GateResult(passed=True, message=f"API layer ({found_pattern}) implemented")
    
    
    async def _check_realtime_support(self, code: str, context: Dict) -> GateResult:
        """Проверка real-time features (WebSocket/SSE)"""
        
        if not context.get('custom_validation', {}).get('realtime_support'):
            return GateResult(passed=True, message="Real-time not required")
        
        realtime_patterns = ['WebSocket', 'socket.io', 'EventSource', 'SSE']
        
        has_realtime = any(pattern in code for pattern in realtime_patterns)
        
        if not has_realtime:
            return GateResult(
                passed=False,
                message="Real-time support not implemented"
            )
        
        # Проверка reconnection logic
        if 'reconnect' not in code.lower() and 'retry' not in code.lower():
            return GateResult(
                passed=False,
                message="Real-time reconnection logic missing"
            )
        
        return GateResult(passed=True, message="Real-time support implemented")
    
    
    async def _run_gate(self, gate: str, code: str, context: Dict) -> GateResult:
        """Override для WebApp gates"""
        
        if gate == 'authentication_check':
            return await self._check_authentication(code, context)
        elif gate == 'state_management_check':
            return await self._check_state_management(code, context)
        elif gate == 'api_layer_check':
            return await self._check_api_layer(code, context)
        elif gate == 'realtime_check':
            return await self._check_realtime_support(code, context)
        
        return await super()._run_gate(gate, code, context)
```


***

## ⭐ 4. CUSTOM QUALITY GATES PLUGINS

### 4.1 Security Advanced: `plugins/gate_security_advanced.py`

```python
"""
Advanced Security Quality Gate Plugin
OWASP Top 10, SQL Injection, XSS, CSRF, etc.
"""

from typing import Dict, Any, List
from utils.quality_gates import GateResult
import re


class SecurityAdvancedGate:
    """
    Advanced security checks beyond basic validation
    
    Checks:
    - OWASP Top 10
    - SQL Injection patterns
    - XSS vulnerabilities
    - CSRF protection
    - Insecure dependencies
    - Sensitive data exposure
    """
    
    async def check(self, code: str, context: Dict) -> GateResult:
        """Main security audit"""
        
        issues = []
        severity_critical = []
        severity_high = []
        severity_medium = []
        
        # === 1. SQL INJECTION ===
        sql_issues = self._check_sql_injection(code)
        if sql_issues:
            issues.extend(sql_issues)
            severity_critical.extend(sql_issues)
        
        # === 2. XSS ===
        xss_issues = self._check_xss(code)
        if xss_issues:
            issues.extend(xss_issues)
            severity_high.extend(xss_issues)
        
        # === 3. CSRF ===
        csrf_issues = self._check_csrf(code)
        if csrf_issues:
            issues.extend(csrf_issues)
            severity_high.extend(csrf_issues)
        
        # === 4. SENSITIVE DATA ===
        data_issues = self._check_sensitive_data_exposure(code)
        if data_issues:
            issues.extend(data_issues)
            severity_critical.extend(data_issues)
        
        # === 5. INSECURE CRYPTO ===
        crypto_issues = self._check_insecure_crypto(code)
        if crypto_issues:
            issues.extend(crypto_issues)
            severity_high.extend(crypto_issues)
        
        # === 6. AUTHENTICATION ===
        auth_issues = self._check_broken_authentication(code)
        if auth_issues:
            issues.extend(auth_issues)
            severity_high.extend(auth_issues)
        
        # Calculate security score
        score = self._calculate_security_score(
            len(severity_critical),
            len(severity_high),
            len(severity_medium)
        )
        
        if issues:
            return GateResult(
                passed=(score >= 80),  # Pass if score >= 80
                message=f"Security issues found (Score: {score}/100)",
                details={
                    'issues': issues,
                    'critical': len(severity_critical),
                    'high': len(severity_high),
                    'medium': len(severity_medium),
                    'score': score
                }
            )
        
        return GateResult(
            passed=True,
            message=f"Security audit passed (Score: {score}/100)",
            details={'score': score}
        )
    
    
    def _check_sql_injection(self, code: str) -> List[str]:
        """Detect SQL injection vulnerabilities"""
        issues = []
        
        # Pattern 1: String concatenation in SQL
        patterns = [
            r'SELECT.*\+.*WHERE',
            r'INSERT.*\+.*VALUES',
            r'f["\']SELECT.*{.*}',  # Python f-strings
            r'\$\{.*\}.*SELECT',     # Template literals
            r'query\s*=\s*["\'].*\+',
        ]
        
        for pattern in patterns:
            if re.search(pattern, code, re.I):
                issues.append("🔴 CRITICAL: Possible SQL injection (string concatenation in query)")
                break
        
        # Pattern 2: No parameterized queries
        if 'SELECT' in code.upper() and 'WHERE' in code.upper():
            has_params = any(marker in code for marker in ['?', '$1', ':param', '%s'])
            if not has_params:
                issues.append("⚠️ SQL query without parameterized statements")
        
        return issues
    
    
    def _check_xss(self, code: str) -> List[str]:
        """Detect XSS vulnerabilities"""
        issues = []
        
        # Pattern 1: innerHTML without sanitization
        if 'innerHTML' in code:
            if 'DOMPurify' not in code and 'sanitize' not in code:
                issues.append("🟠 HIGH: innerHTML usage without sanitization (XSS risk)")
        
        # Pattern 2: eval() usage
        if 'eval(' in code:
            issues.append("🔴 CRITICAL: eval() usage (XSS + code injection risk)")
        
        # Pattern 3: Unescaped user input
        if 'dangerouslySetInnerHTML' in code:
            issues.append("🟠 HIGH: dangerouslySetInnerHTML (React XSS risk)")
        
        return issues
    
    
    def _check_csrf(self, code: str) -> List[str]:
        """Detect missing CSRF protection"""
        issues = []
        
        # Проверка POST/PUT/DELETE без CSRF токена
        has_state_changing = any(method in code.upper() for method in ['POST', 'PUT', 'DELETE'])
        
        if has_state_changing:
            csrf_markers = ['csrf', 'x-csrf-token', '_token', 'authenticity_token']
            has_csrf = any(marker in code.lower() for marker in csrf_markers)
            
            if not has_csrf:
                issues.append("🟠 HIGH: State-changing operations without CSRF protection")
        
        return issues
    
    
    def _check_sensitive_data_exposure(self, code: str) -> List[str]:
        """Detect hardcoded secrets and sensitive data"""
        issues = []
        
        # Pattern 1: API keys, tokens, passwords
        secret_patterns = [
            (r'api[_-]?key\s*=\s*["\'][a-zA-Z0-9]{20,}["\']', 'API key'),
            (r'password\s*=\s*["\'][^"\']+["\']', 'Password'),
            (r'secret\s*=\s*["\'][^"\']+["\']', 'Secret'),
            (r'token\s*=\s*["\'][a-zA-Z0-9]{30,}["\']', 'Token'),
            (r'sk_live_[a-zA-Z0-9]+', 'Stripe secret key'),
            (r'-----BEGIN PRIVATE KEY-----', 'Private key'),
        ]
        
        for pattern, name in secret_patterns:
            if re.search(pattern, code, re.I):
                issues.append(f"🔴 CRITICAL: Hardcoded {name} found!")
        
        # Pattern 2: Console.log с sensitive data
        if 'console.log' in code:
            sensitive_vars = ['password', 'token', 'secret', 'key', 'credit']
            for var in sensitive_vars:
                if var in code.lower():
                    issues.append(f"⚠️ Possible sensitive data in console.log()")
                    break
        
        return issues
    
    
    def _check_insecure_crypto(self, code: str) -> List[str]:
        """Detect weak cryptography"""
        issues = []
        
        # Weak algorithms
        weak_algos = ['md5', 'sha1', 'des', 'rc4']
        for algo in weak_algos:
            if algo in code.lower():
                issues.append(f"🟠 HIGH: Weak cryptographic algorithm ({algo.upper()})")
        
        # Hardcoded encryption keys
        if 'encrypt' in code.lower() and re.search(r'key\s*=\s*["\']', code):
            issues.append("🔴 CRITICAL: Hardcoded encryption key")
        
        return issues
    
    
    def _check_broken_authentication(self, code: str) -> List[str]:
        """Detect authentication issues"""
        issues = []
        
        # No password hashing
        if 'password' in code.lower():
            hash_libs = ['bcrypt', 'argon2', 'scrypt', 'pbkdf2']
            if not any(lib in code for lib in hash_libs):
                issues.append("🟠 HIGH: Password storage without hashing")
        
        # JWT without expiry
        if 'jwt.sign' in code:
            if 'expiresIn' not in code and 'exp' not in code:
                issues.append("⚠️ JWT tokens without expiration")
        
        return issues
    
    
    def _calculate_security_score(self, critical: int, high: int, medium: int) -> int:
        """Calculate security score (0-100)"""
        
        # Penalties
        score = 100
        score -= critical * 30  # -30 per critical
        score -= high * 15      # -15 per high
        score -= medium * 5     # -5 per medium
        
        return max(0, score)
```


***

**🎯 СТАТУС: Часть 2/3 готова**

Создано:

- ✅ Product Templates (E-commerce, WebApp, Telegram, Landing)
- ✅ Custom Quality Gates для каждого типа
- ✅ Security Advanced Plugin
- ✅ Preset-aware generation

Осталось:

- **Performance Gate Plugin**
- **Web UI Dashboard**
- **CLI integration для новых команд**

Продолжаем с Web UI? 🚀

<div align="center">⁂</div>

[^1]: gemini-agent-configuration-age-kSTLWON.SxWfAN7aD7tFPA.md

