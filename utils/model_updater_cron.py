"""
Model Updater Cron - Планировщик автоматического обновления моделей каждые 24 часа.

Версия: 1.0
Дата: 8 февраля 2026
"""

import asyncio
import schedule
import time
from datetime import datetime
from model_discovery import ModelDiscovery


class ModelUpdaterCron:
    """Планировщик для автоматического обновления списка бесплатных моделей."""
    
    def __init__(self):
        self.discovery = ModelDiscovery()
        self.is_running = False
    
    async def run_update(self):
        """Запуск обновления моделей."""
        print(f"\n{'='*60}")
        print(f"🕐 Scheduled update started at {datetime.utcnow().isoformat()}")
        print(f"{'='*60}\n")
        
        try:
            await self.discovery.update_free_models_config(force_discovery=False)
            print(f"\n✅ Scheduled update completed successfully")
        except Exception as e:
            print(f"\n❌ Scheduled update failed: {e}")
    
    def schedule_updates(self):
        """Настройка расписания обновлений."""
        # Запуск каждые 24 часа в 03:00 UTC
        schedule.every().day.at("03:00").do(
            lambda: asyncio.run(self.run_update())
        )
        
        print("📅 Model updater scheduled:")
        print("   - Frequency: Every 24 hours")
        print("   - Time: 03:00 UTC")
        print("   - Next run:", schedule.next_run())
    
    def start(self):
        """Запуск планировщика."""
        self.is_running = True
        self.schedule_updates()
        
        print("\n🚀 Model updater cron started")
        print("   Press Ctrl+C to stop\n")
        
        try:
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Проверка каждую минуту
        except KeyboardInterrupt:
            print("\n\n⏹️  Model updater stopped by user")
            self.is_running = False
    
    def stop(self):
        """Остановка планировщика."""
        self.is_running = False


def main():
    """CLI для запуска cron."""
    import sys
    
    cron = ModelUpdaterCron()
    
    if '--once' in sys.argv:
        # Однократный запуск для тестирования
        print("🧪 Running one-time update...")
        asyncio.run(cron.run_update())
    else:
        # Запуск в режиме daemon
        cron.start()


if __name__ == '__main__':
    main()
