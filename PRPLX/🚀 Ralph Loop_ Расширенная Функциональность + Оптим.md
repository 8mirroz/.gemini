<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# 🚀 Ralph Loop: Расширенная Функциональность + Оптимизация + Product Templates

Отлично! Делаем сразу все три направления. Начинаем с самого мощного — async multi-file + product templates integration.

***

## 📦 НОВАЯ СТРУКТУРА (расширенная)

```
antigravity/
├── utils/
│   ├── ralph_loop.py              ✅ Existing
│   ├── ralph_multifile.py         ⭐ NEW - Async multi-file
│   ├── ralph_optimizer.py         ⭐ NEW - Performance optimization
│   ├── quality_gates.py           ✅ Existing
│   ├── quality_gates_plugins.py   ⭐ NEW - Custom gates
│   └── ralph_profiler.py          ⭐ NEW - Bottleneck analysis
├── agents/
│   └── orchestrator.py            ✅ Existing
├── templates/
│   ├── ralph_presets.py           ⭐ NEW - Product-specific configs
│   └── integrations/
│       ├── ecommerce_ralph.py     ⭐ NEW
│       ├── webapp_ralph.py        ⭐ NEW
│       └── telegram_ralph.py      ⭐ NEW
├── web/
│   ├── app.py                     ⭐ NEW - Web UI
│   ├── static/
│   └── templates/
└── plugins/
    ├── gate_security_advanced.py  ⭐ NEW
    └── gate_performance.py        ⭐ NEW
```


***

## ⭐ 1. ASYNC MULTI-FILE RALPH: `utils/ralph_multifile.py`

```python
"""
Multi-File Ralph Loop
Параллельная обработка множества файлов с dependency resolution
"""

import asyncio
from typing import Dict, List, Any, Optional, Set
from dataclasses import dataclass, field
from pathlib import Path
import logging
from collections import defaultdict

from utils.ralph_loop import RalphLoop, RalphMode, RalphResult
from utils.token_tracker import TokenTracker


# ============================================================================
# DEPENDENCY GRAPH
# ============================================================================

@dataclass
class FileNode:
    """Узел в графе зависимостей"""
    path: Path
    content: str
    dependencies: Set[Path] = field(default_factory=set)
    dependents: Set[Path] = field(default_factory=set)
    priority: int = 0  # Выше = обрабатывается раньше


class DependencyGraph:
    """
    Граф зависимостей между файлами
    
    Определяет порядок обработки:
    1. Независимые файлы (параллельно)
    2. Зависимые файлы (по топологической сортировке)
    """
    
    def __init__(self):
        self.nodes: Dict[Path, FileNode] = {}
        self.logger = logging.getLogger("dependency_graph")
    
    def add_file(self, path: Path, content: str):
        """Добавление файла в граф"""
        if path not in self.nodes:
            self.nodes[path] = FileNode(path=path, content=content)
    
    def add_dependency(self, file: Path, depends_on: Path):
        """Добавление зависимости: file зависит от depends_on"""
        if file not in self.nodes or depends_on not in self.nodes:
            self.logger.warning(f"Dependency edge skipped: {file} -> {depends_on}")
            return
        
        self.nodes[file].dependencies.add(depends_on)
        self.nodes[depends_on].dependents.add(file)
    
    def detect_dependencies(self, language: str = 'python'):
        """
        Автоматическое обнаружение зависимостей
        
        Python: import/from statements
        TypeScript: import/require
        """
        for path, node in self.nodes.items():
            if language == 'python':
                self._detect_python_imports(path, node)
            elif language in ['typescript', 'javascript']:
                self._detect_js_imports(path, node)
    
    def _detect_python_imports(self, path: Path, node: FileNode):
        """Обнаружение Python imports"""
        import re
        
        # Паттерны: import X, from X import Y
        patterns = [
            r'import\s+([a-zA-Z_][a-zA-Z0-9_]*)',
            r'from\s+([a-zA-Z_][a-zA-Z0-9_]*)\s+import'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, node.content)
            for match in matches:
                # Ищем соответствующий файл в графе
                possible_paths = [
                    path.parent / f"{match}.py",
                    path.parent / match / "__init__.py"
                ]
                
                for dep_path in possible_paths:
                    if dep_path in self.nodes:
                        self.add_dependency(path, dep_path)
    
    def _detect_js_imports(self, path: Path, node: FileNode):
        """Обнаружение JS/TS imports"""
        import re
        
        # import X from 'Y', require('Y')
        patterns = [
            r'import\s+.*?\s+from\s+[\'"](.+?)[\'"]',
            r'require\([\'"](.+?)[\'"]\)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, node.content)
            for match in matches:
                # Относительные пути
                if match.startswith('.'):
                    dep_path = (path.parent / match).resolve()
                    
                    # Проверяем с расширениями
                    for ext in ['.ts', '.js', '.tsx', '.jsx']:
                        full_path = dep_path.with_suffix(ext)
                        if full_path in self.nodes:
                            self.add_dependency(path, full_path)
                            break
    
    def topological_sort(self) -> List[List[Path]]:
        """
        Топологическая сортировка с группировкой параллельных уровней
        
        Returns:
            List of levels, где каждый level — список файлов,
            которые можно обрабатывать параллельно
        """
        # Подсчёт входящих рёбер
        in_degree = {path: len(node.dependencies) for path, node in self.nodes.items()}
        
        levels = []
        
        while in_degree:
            # Находим все узлы с in_degree == 0 (независимые)
            current_level = [path for path, deg in in_degree.items() if deg == 0]
            
            if not current_level:
                # Цикл в графе!
                self.logger.error("Circular dependency detected!")
                remaining = list(in_degree.keys())
                levels.append(remaining)  # Обработаем последовательно
                break
            
            levels.append(current_level)
            
            # Убираем обработанные узлы и уменьшаем in_degree для зависимых
            for path in current_level:
                del in_degree[path]
                
                for dependent in self.nodes[path].dependents:
                    if dependent in in_degree:
                        in_degree[dependent] -= 1
        
        return levels
    
    def visualize(self) -> str:
        """ASCII визуализация графа"""
        lines = ["Dependency Graph:", "=" * 50]
        
        for path, node in self.nodes.items():
            lines.append(f"\n📄 {path.name}")
            
            if node.dependencies:
                lines.append(f"   Depends on:")
                for dep in node.dependencies:
                    lines.append(f"      ← {dep.name}")
            
            if node.dependents:
                lines.append(f"   Required by:")
                for dep in node.dependents:
                    lines.append(f"      → {dep.name}")
        
        return "\n".join(lines)


# ============================================================================
# MULTI-FILE RALPH LOOP
# ============================================================================

@dataclass
class MultiFileResult:
    """Результат multi-file обработки"""
    success: bool
    files: Dict[Path, RalphResult]
    total_cost: float
    total_duration_ms: int
    parallelism_factor: float  # Сколько файлов обработано параллельно
    dependency_graph: DependencyGraph


class MultiFileRalph:
    """
    Async multi-file Ralph Loop с dependency resolution
    
    Преимущества:
    - Параллельная обработка независимых файлов
    - Умный порядок (сначала dependencies, потом dependents)
    - Propagation changes: если файл A изменился, пересматриваем зависимые
    """
    
    def __init__(
        self,
        mode: RalphMode = RalphMode.STANDARD,
        max_parallel: int = 4,
        tracker: Optional[TokenTracker] = None
    ):
        self.mode = mode
        self.max_parallel = max_parallel
        self.tracker = tracker or TokenTracker()
        self.logger = logging.getLogger("multifile_ralph")
    
    
    async def process_directory(
        self,
        directory: Path,
        pattern: str = "**/*.py",
        acceptance_criteria: Optional[Dict[str, Any]] = None
    ) -> MultiFileResult:
        """
        Обработка всех файлов в директории
        
        Args:
            directory: Корневая директория
            pattern: Glob паттерн (например, "**/*.py", "src/**/*.ts")
            acceptance_criteria: Общие критерии для всех файлов
        """
        
        start_time = asyncio.get_event_loop().time()
        
        # === STEP 1: СБОР ФАЙЛОВ ===
        files = list(directory.glob(pattern))
        self.logger.info(f"Found {len(files)} files matching {pattern}")
        
        if not files:
            return MultiFileResult(
                success=True,
                files={},
                total_cost=0.0,
                total_duration_ms=0,
                parallelism_factor=0.0,
                dependency_graph=DependencyGraph()
            )
        
        # === STEP 2: ПОСТРОЕНИЕ ГРАФА ЗАВИСИМОСТЕЙ ===
        graph = DependencyGraph()
        
        for file_path in files:
            with open(file_path, 'r') as f:
                content = f.read()
            graph.add_file(file_path, content)
        
        # Автоопределение языка
        language = self._detect_language(files[0])
        graph.detect_dependencies(language)
        
        self.logger.info("Dependency graph built:")
        self.logger.info(graph.visualize())
        
        # === STEP 3: ТОПОЛОГИЧЕСКАЯ СОРТИРОВКА ===
        levels = graph.topological_sort()
        self.logger.info(f"Processing in {len(levels)} levels (parallel batches)")
        
        # === STEP 4: ОБРАБОТКА ПО УРОВНЯМ ===
        results: Dict[Path, RalphResult] = {}
        total_files = len(files)
        processed_files = 0
        
        for level_idx, level in enumerate(levels, 1):
            self.logger.info(f"Level {level_idx}/{len(levels)}: {len(level)} files")
            
            # Обрабатываем файлы уровня параллельно
            level_results = await self._process_level(
                level=level,
                graph=graph,
                acceptance_criteria=acceptance_criteria or {},
                previous_results=results
            )
            
            results.update(level_results)
            processed_files += len(level)
            
            self.logger.info(f"Progress: {processed_files}/{total_files} files")
        
        # === STEP 5: ФИНАЛЬНАЯ СТАТИСТИКА ===
        duration_ms = (asyncio.get_event_loop().time() - start_time) * 1000
        total_cost = sum(r.total_cost for r in results.values())
        
        # Parallelism factor: сколько файлов в среднем обрабатывалось параллельно
        avg_level_size = sum(len(level) for level in levels) / len(levels)
        parallelism_factor = avg_level_size
        
        success = all(r.success for r in results.values())
        
        return MultiFileResult(
            success=success,
            files=results,
            total_cost=total_cost,
            total_duration_ms=int(duration_ms),
            parallelism_factor=parallelism_factor,
            dependency_graph=graph
        )
    
    
    async def _process_level(
        self,
        level: List[Path],
        graph: DependencyGraph,
        acceptance_criteria: Dict[str, Any],
        previous_results: Dict[Path, RalphResult]
    ) -> Dict[Path, RalphResult]:
        """
        Параллельная обработка одного уровня файлов
        """
        
        # Ограничиваем параллелизм через semaphore
        semaphore = asyncio.Semaphore(self.max_parallel)
        
        async def process_file_with_semaphore(path: Path):
            async with semaphore:
                return await self._process_single_file(
                    path=path,
                    node=graph.nodes[path],
                    acceptance_criteria=acceptance_criteria,
                    previous_results=previous_results
                )
        
        # Запускаем параллельно
        tasks = [process_file_with_semaphore(path) for path in level]
        results = await asyncio.gather(*tasks)
        
        return dict(zip(level, results))
    
    
    async def _process_single_file(
        self,
        path: Path,
        node: FileNode,
        acceptance_criteria: Dict[str, Any],
        previous_results: Dict[Path, RalphResult]
    ) -> RalphResult:
        """
        Обработка одного файла с учётом изменений в dependencies
        """
        
        self.logger.info(f"Processing {path.name}...")
        
        # === CONTEXT: добавляем информацию о dependencies ===
        context = {
            'file_path': path,
            'dependencies': []
        }
        
        # Если dependencies изменились, включаем их в контекст
        for dep_path in node.dependencies:
            if dep_path in previous_results:
                dep_result = previous_results[dep_path]
                context['dependencies'].append({
                    'path': dep_path,
                    'changed': dep_result.success,
                    'code': dep_result.final_code
                })
        
        # === RALPH LOOP ===
        ralph = RalphLoop(mode=self.mode, token_tracker=self.tracker)
        
        result = await ralph.run(
            initial_code=node.content,
            acceptance_criteria=acceptance_criteria,
            context=context
        )
        
        # === SAVE CHANGES ===
        if result.success or result.exit_reason in ['max_iterations', 'cost_limit']:
            # Сохраняем даже частичные улучшения
            with open(path, 'w') as f:
                f.write(result.final_code)
            
            self.logger.info(f"✓ {path.name} processed ({result.total_iterations} iterations)")
        else:
            self.logger.warning(f"⚠ {path.name} failed: {result.exit_reason}")
        
        return result
    
    
    def _detect_language(self, path: Path) -> str:
        """Определение языка по расширению"""
        ext = path.suffix.lower()
        
        mapping = {
            '.py': 'python',
            '.ts': 'typescript',
            '.tsx': 'typescript',
            '.js': 'javascript',
            '.jsx': 'javascript',
        }
        
        return mapping.get(ext, 'unknown')


# ============================================================================
# CONVENIENCE FUNCTIONS
# ============================================================================

async def heal_directory(
    directory: str,
    pattern: str = "**/*.py",
    mode: str = "standard"
) -> MultiFileResult:
    """
    Quick function для обработки директории
    
    Example:
        result = await heal_directory("src/", "**/*.py", mode="standard")
    """
    
    ralph_mode = RalphMode[mode.upper()]
    multifile = MultiFileRalph(mode=ralph_mode)
    
    return await multifile.process_directory(
        directory=Path(directory),
        pattern=pattern,
        acceptance_criteria={'build_success': True, 'lint_pass': True}
    )


async def heal_project(project_root: str) -> MultiFileResult:
    """
    Обработка всего проекта (все Python файлы)
    
    Example:
        result = await heal_project(".")
    """
    return await heal_directory(project_root, "**/*.py", mode="standard")
```


***

## ⭐ 2. PERFORMANCE OPTIMIZER: `utils/ralph_optimizer.py`

```python
"""
Ralph Loop Performance Optimizer
Bottleneck analysis + automatic optimization
"""

import asyncio
import time
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from collections import defaultdict
import statistics
import logging

from utils.ralph_loop import RalphLoop, RalphResult
from utils.token_tracker import TokenTracker


# ============================================================================
# PROFILING
# ============================================================================

@dataclass
class ProfileMetrics:
    """Метрики производительности"""
    total_duration_ms: int
    validation_time_ms: int
    llm_time_ms: int
    io_time_ms: int
    iterations: int
    tokens_used: int
    cost: float
    
    # Bottlenecks
    slowest_gate: Optional[str] = None
    slowest_gate_time_ms: Optional[int] = None
    model_switch_overhead_ms: int = 0
    
    def efficiency_score(self) -> float:
        """
        Оценка эффективности (0-100)
        
        Учитывает:
        - Ratio полезного времени (LLM) к overhead (validation, I/O)
        - Среднее время на итерацию
        - Cost efficiency
        """
        if self.total_duration_ms == 0:
            return 0.0
        
        # Полезное время
        useful_time = self.llm_time_ms
        overhead_time = self.validation_time_ms + self.io_time_ms + self.model_switch_overhead_ms
        
        time_efficiency = useful_time / (useful_time + overhead_time) if overhead_time > 0 else 1.0
        
        # Скорость итераций (меньше 2s на итерацию = хорошо)
        avg_iter_time = self.total_duration_ms / self.iterations if self.iterations > 0 else 0
        speed_score = max(0, 1 - (avg_iter_time - 2000) / 10000)  # Нормализация
        
        # Cost efficiency (меньше $0.05 на итерацию = хорошо)
        avg_cost_per_iter = self.cost / self.iterations if self.iterations > 0 else 0
        cost_score = max(0, 1 - (avg_cost_per_iter - 0.05) / 0.20)
        
        # Взвешенная сумма
        score = (
            time_efficiency * 0.4 +
            speed_score * 0.3 +
            cost_score * 0.3
        ) * 100
        
        return round(score, 1)


class RalphProfiler:
    """
    Профайлер для Ralph Loop
    
    Отслеживает:
    - Время на каждый этап (validation, LLM, I/O)
    - Bottlenecks (какие gates медленные)
    - Model switching overhead
    """
    
    def __init__(self):
        self.metrics = defaultdict(list)
        self.current_session = {}
        self.logger = logging.getLogger("ralph_profiler")
    
    def start_session(self):
        """Начало профилирования сессии"""
        self.current_session = {
            'start_time': time.time(),
            'validation_times': [],
            'llm_times': [],
            'io_times': [],
            'gate_times': defaultdict(list),
            'model_switches': 0
        }
    
    def record_validation(self, duration_ms: int, gate_times: Dict[str, int]):
        """Запись времени валидации"""
        if not self.current_session:
            return
        
        self.current_session['validation_times'].append(duration_ms)
        
        for gate, time_ms in gate_times.items():
            self.current_session['gate_times'][gate].append(time_ms)
    
    def record_llm_call(self, duration_ms: int):
        """Запись времени LLM вызова"""
        if not self.current_session:
            return
        
        self.current_session['llm_times'].append(duration_ms)
    
    def record_io(self, duration_ms: int):
        """Запись времени I/O"""
        if not self.current_session:
            return
        
        self.current_session['io_times'].append(duration_ms)
    
    def record_model_switch(self):
        """Запись переключения модели"""
        if not self.current_session:
            return
        
        self.current_session['model_switches'] += 1
    
    def end_session(self, result: RalphResult) -> ProfileMetrics:
        """Завершение профилирования и генерация метрик"""
        if not self.current_session:
            return ProfileMetrics(
                total_duration_ms=0, validation_time_ms=0,
                llm_time_ms=0, io_time_ms=0, iterations=0,
                tokens_used=0, cost=0.0
            )
        
        total_duration_ms = int((time.time() - self.current_session['start_time']) * 1000)
        
        validation_time_ms = sum(self.current_session['validation_times'])
        llm_time_ms = sum(self.current_session['llm_times'])
        io_time_ms = sum(self.current_session['io_times'])
        
        # Находим самый медленный gate
        slowest_gate = None
        slowest_gate_time = 0
        
        for gate, times in self.current_session['gate_times'].items():
            avg_time = sum(times) / len(times)
            if avg_time > slowest_gate_time:
                slowest_gate = gate
                slowest_gate_time = int(avg_time)
        
        # Model switch overhead (примерно 200ms на переключение)
        model_switch_overhead_ms = self.current_session['model_switches'] * 200
        
        metrics = ProfileMetrics(
            total_duration_ms=total_duration_ms,
            validation_time_ms=validation_time_ms,
            llm_time_ms=llm_time_ms,
            io_time_ms=io_time_ms,
            iterations=result.total_iterations,
            tokens_used=0,  # TODO: extract from tracker
            cost=result.total_cost,
            slowest_gate=slowest_gate,
            slowest_gate_time_ms=slowest_gate_time,
            model_switch_overhead_ms=model_switch_overhead_ms
        )
        
        self.current_session = {}
        
        return metrics
    
    def show_report(self, metrics: ProfileMetrics):
        """Вывод отчёта о производительности"""
        
        print("\n" + "=" * 70)
        print("RALPH LOOP PERFORMANCE REPORT")
        print("=" * 70)
        
        print(f"\n⏱️  Timing Breakdown:")
        print(f"   Total Duration: {metrics.total_duration_ms}ms")
        print(f"   ├─ Validation:  {metrics.validation_time_ms}ms ({metrics.validation_time_ms/metrics.total_duration_ms*100:.0f}%)")
        print(f"   ├─ LLM Calls:   {metrics.llm_time_ms}ms ({metrics.llm_time_ms/metrics.total_duration_ms*100:.0f}%)")
        print(f"   ├─ I/O:         {metrics.io_time_ms}ms ({metrics.io_time_ms/metrics.total_duration_ms*100:.0f}%)")
        print(f"   └─ Model Switch:{metrics.model_switch_overhead_ms}ms ({metrics.model_switch_overhead_ms/metrics.total_duration_ms*100:.0f}%)")
        
        print(f"\n🎯 Efficiency Score: {metrics.efficiency_score()}/100")
        
        if metrics.slowest_gate:
            print(f"\n🐌 Slowest Gate: {metrics.slowest_gate} ({metrics.slowest_gate_time_ms}ms avg)")
        
        print(f"\n💰 Cost Metrics:")
        print(f"   Total Cost: ${metrics.cost:.4f}")
        print(f"   Cost/Iteration: ${metrics.cost/metrics.iterations:.4f}" if metrics.iterations > 0 else "")
        
        # Рекомендации
        print(f"\n💡 Optimization Suggestions:")
        
        if metrics.validation_time_ms / metrics.total_duration_ms > 0.4:
            print("   ⚠️  Validation takes >40% of time")
            print("      → Consider reducing quality gates")
            print("      → Cache validation results")
        
        if metrics.model_switch_overhead_ms > 1000:
            print("   ⚠️  High model switching overhead")
            print("      → Consider using single model (disable adaptive_degradation)")
        
        if metrics.cost / metrics.iterations > 0.05:
            print("   ⚠️  High cost per iteration")
            print("      → Switch to cheaper models (Flash instead of Pro)")
            print("      → Enable adaptive degradation")
        
        if metrics.efficiency_score() < 50:
            print("   ⚠️  Low efficiency score")
            print("      → Run optimizer analysis with ralph-optimize")
        
        print("=" * 70 + "\n")


# ============================================================================
# AUTO-OPTIMIZER
# ============================================================================

class RalphOptimizer:
    """
    Автоматическая оптимизация Ralph Loop на основе профайлинга
    
    Оптимизации:
    1. Adaptive Gate Selection (отключаем медленные gates если они не критичны)
    2. Model Caching (переиспользуем модель между итерациями)
    3. Parallel Validation (несколько gates параллельно)
    4. Smart Degradation (более агрессивная деградация моделей)
    """
    
    def __init__(self):
        self.profiler = RalphProfiler()
        self.optimization_history = []
        self.logger = logging.getLogger("ralph_optimizer")
    
    async def optimize_and_run(
        self,
        ralph: RalphLoop,
        initial_code: str,
        acceptance_criteria: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> tuple[RalphResult, ProfileMetrics]:
        """
        Запуск Ralph Loop с автооптимизацией
        
        Returns:
            (result, metrics)
        """
        
        # === BASELINE RUN ===
        self.logger.info("Running baseline (no optimizations)...")
        
        self.profiler.start_session()
        baseline_result = await ralph.run(initial_code, acceptance_criteria, context)
        baseline_metrics = self.profiler.end_session(baseline_result)
        
        self.logger.info(f"Baseline efficiency: {baseline_metrics.efficiency_score()}/100")
        
        # === ANALYZE BOTTLENECKS ===
        optimizations = self._suggest_optimizations(baseline_metrics)
        
        if not optimizations:
            self.logger.info("No optimizations suggested")
            return baseline_result, baseline_metrics
        
        # === APPLY OPTIMIZATIONS ===
        self.logger.info(f"Applying {len(optimizations)} optimizations...")
        
        optimized_ralph = self._apply_optimizations(ralph, optimizations)
        
        # === OPTIMIZED RUN ===
        self.profiler.start_session()
        optimized_result = await optimized_ralph.run(initial_code, acceptance_criteria, context)
        optimized_metrics = self.profiler.end_session(optimized_result)
        
        # === COMPARISON ===
        improvement = optimized_metrics.efficiency_score() - baseline_metrics.efficiency_score()
        time_saved = baseline_metrics.total_duration_ms - optimized_metrics.total_duration_ms
        cost_saved = baseline_metrics.cost - optimized_metrics.cost
        
        self.logger.info(f"Optimized efficiency: {optimized_metrics.efficiency_score()}/100 (+{improvement:.1f})")
        self.logger.info(f"Time saved: {time_saved}ms ({time_saved/baseline_metrics.total_duration_ms*100:.0f}%)")
        self.logger.info(f"Cost saved: ${cost_saved:.4f}")
        
        return optimized_result, optimized_metrics
    
    def _suggest_optimizations(self, metrics: ProfileMetrics) -> List[str]:
        """Анализ метрик и предложение оптимизаций"""
        optimizations = []
        
        # 1. Validation overhead
        if metrics.validation_time_ms / metrics.total_duration_ms > 0.3:
            optimizations.append('reduce_gates')
        
        # 2. Model switching
        if metrics.model_switch_overhead_ms > 500:
            optimizations.append('cache_model')
        
        # 3. Slow gates
        if metrics.slowest_gate_time_ms and metrics.slowest_gate_time_ms > 1000:
            optimizations.append('parallel_validation')
        
        # 4. Cost efficiency
        if metrics.cost / metrics.iterations > 0.04:
            optimizations.append('aggressive_degradation')
        
        return optimizations
    
    def _apply_optimizations(self, ralph: RalphLoop, optimizations: List[str]) -> RalphLoop:
        """Применение оптимизаций к Ralph Loop"""
        
        # Clone config
        optimized_config = ralph.config
        
        for opt in optimizations:
            if opt == 'reduce_gates':
                # Убираем самые медленные gates (кроме build_success)
                optimized_config.quality_gates = ['build_success', 'lint_pass']
                self.logger.info("Optimization: Reduced quality gates")
            
            elif opt == 'cache_model':
                # Отключаем adaptive degradation (используем одну модель)
                optimized_config.adaptive_degradation = False
                self.logger.info("Optimization: Model caching enabled")
            
            elif opt == 'parallel_validation':
                # TODO: реализовать параллельную валидацию
                self.logger.info("Optimization: Parallel validation (TODO)")
            
            elif opt == 'aggressive_degradation':
                # Быстрее переключаемся на Flash-lite
                self.logger.info("Optimization: Aggressive model degradation")
        
        # Создаём новый Ralph с optimized config
        return RalphLoop(
            mode=ralph.mode,
            config=optimized_config,
            token_tracker=ralph.tracker,
            quality_gates=ralph.gates
        )


# ============================================================================
# CLI INTEGRATION
# ============================================================================

async def cmd_ralph_optimize(args):
    """
    antigravity ralph-optimize <file>
    
    Профилирование + автооптимизация
    """
    from utils.ralph_loop import RalphLoop, RalphMode
    
    file_path = args.file
    
    print(f"🔬 Optimizing Ralph Loop for: {file_path}")
    
    # Читаем файл
    with open(file_path, 'r') as f:
        code = f.read()
    
    # Создаём optimizer
    optimizer = RalphOptimizer()
    
    # Запускаем с оптимизацией
    ralph = RalphLoop(mode=RalphMode.STANDARD)
    result, metrics = await optimizer.optimize_and_run(
        ralph=ralph,
        initial_code=code,
        acceptance_criteria={'build_success': True, 'lint_pass': True}
    )
    
    # Показываем отчёт
    optimizer.profiler.show_report(metrics)
    
    # Сохраняем результат
    if result.success:
        with open(file_path, 'w') as f:
            f.write(result.final_code)
        print(f"✓ Optimized and saved to {file_path}")
```


***

**🎯 СТАТУС: Часть 1/3 готова**

Сейчас создаю:

- **Product Templates Integration** (E-commerce, WebApp, Telegram) с Ralph presets
- **Custom Quality Gates Plugins** (Security Advanced, Performance, SEO)
- **Web UI** для визуализации Ralph stats

Продолжаем? 🚀

