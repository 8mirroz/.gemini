import os
import shutil
import subprocess
from datetime import datetime

class LifecycleManager:
    """
    Система тестирования, отката и самоанализа.
    """
    
    def __init__(self, project_root: str):
        self.project_root = project_root
        self.backup_dir = os.path.join(project_root, ".backups")
        os.makedirs(self.backup_dir, exist_ok=True)

    def create_snapshot(self, label: str = "auto"):
        """Создает бэкап текущих критических файлов."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        snapshot_path = os.path.join(self.backup_dir, f"{label}_{timestamp}")
        os.makedirs(snapshot_path, exist_ok=True)
        
        # Список файлов для бэкапа
        targets = [
            "toolkit/agents/orchestrator.py",
            "toolkit/cli/main.py",
            ".env"
        ]
        
        for target in targets:
            src = os.path.join(self.project_root, target)
            if os.path.exists(src):
                dst = os.path.join(snapshot_path, os.path.basename(target))
                shutil.copy2(src, dst)
        
        print(f"✅ Snapshot created: {snapshot_path}")
        return snapshot_path

    def rollback(self):
        """Откатывает к последнему стабильному снимку."""
        snapshots = sorted([d for d in os.listdir(self.backup_dir) if os.path.isdir(os.path.join(self.backup_dir, d))])
        if not snapshots:
            print("❌ No snapshots found for rollback.")
            return False
            
        last_snap = os.path.join(self.backup_dir, snapshots[-1])
        print(f"🔄 Rolling back to: {last_snap}")
        
        for filename in os.listdir(last_snap):
            # Mapping back to relative paths
            mapping = {
                "orchestrator.py": "toolkit/agents/orchestrator.py",
                "main.py": "toolkit/cli/main.py",
                ".env": ".env"
            }
            if filename in mapping:
                src = os.path.join(last_snap, filename)
                dst = os.path.join(self.project_root, mapping[filename])
                shutil.copy2(src, dst)
                
        print("✅ Rollback complete.")
        return True

    def run_tests(self):
        """Запускает базовые тесты на работоспособность."""
        print("🧪 Running lifecycle integrity tests...")
        try:
            res = subprocess.run(["pytest", "toolkit/tests"], capture_output=True, text=True)
            if res.returncode == 0:
                print("✅ Tests passed.")
                return True
            else:
                print(f"❌ Tests failed: {res.stdout}")
                return False
        except Exception as e:
            print(f"❌ Error running tests: {e}")
            return False
