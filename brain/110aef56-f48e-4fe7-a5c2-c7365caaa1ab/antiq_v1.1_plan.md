# AntiQ v1.1 Implementation Plan
**Кодовое имя**: Context-Driven Swarm  
**Версия**: 1.1.0  
**Дата**: 07.02.2026  
**Статус**: Planning Mode

---

## 🎯 Executive Summary

AntiQ v1.1 интегрирует три критические надстройки 2026 года в существующую систему Antigravity:

1. **Context Builder** — RAG-архитектор проектов (агент-архивариус)
2. **Auditor Agent** — Верификация кода по паттерну "Planner-Solver-Critic"
3. **Task-to-Plan Workflow** — Блокировка выполнения без спецификации

**Принцип**: Минимальные изменения в стабильных узлах (`router.py`, `ralph_loop.py`). Все новые компоненты — модульные расширения.

---

## 📚 Research Findings (2026 Best Practices)

### Conductor Pattern
- **Spec-Centric Development**: Код пишется только после утверждения спецификации в `/specs/*.md`
- **Purposeful Context Management**: RAG вместо «захламления» контекстного окна
- **Long-Term Memory**: Агенты учатся на прошлых ошибках через базу "Experience"

### Swarm Architecture
- **Hierarchical Multi-Agent**: Supervisor → Workers → Auditor
- **Role-Based Coordination**: Planner, Solver, Critic, Verifier
- **Explicit Coordination Rules**: Строгие протоколы для передачи данных между агентами

### Auditor Pattern Verification
- **Multi-Agent Audits**: AI проверяет AI (Believer vs Skeptic)
- **AuditAgent Framework**: Построение цепочек доказательств (evidentiary chains)
- **Audit Trails**: Логирование всех действий агентов для compliance

---

## 🏗️ Architecture Changes

### 1. Context Builder Agent (NEW)

**Цель**: Избавить модели от "Instruction Fog" (туман инструкций) через умную индексацию проекта.

#### Компоненты:
- **`/toolkit/agents/context_builder.py`** (NEW)
  - `scan_project()`: Рекурсивное сканирование репозитория
  - `build_index()`: Создание JSON-индекса файлов с метаданными
  - `retrieve_context()`: Поиск релевантных файлов по запросу через embedding-similarity

- **`/knowledge/*.json`** (NEW)
  - Хранение доменных онтологий (для B2B: словари брендов, категории СИЗ)
  - Интеграция с RAG для генерации КП/Отчетов

#### Integration Points:
- **`orchestrator.py`**: Метод `_prepare_context(task)` вызывает Context Builder перед фазой планирования
- **`compressor.py`**: Context Builder заменяет "тупое" сжатие на "умный" RAG-retrieval

---

### 2. Auditor Agent (NEW)

**Цель**: Двойная верификация кода по паттерну "Planner-Solver-Critic".

#### Компоненты:
- **`/toolkit/agents/auditor.py`** (NEW)
  - `audit_code(code, spec)`: Проверка соответствия коду спецификации
  - `security_scan()`: Поиск небезопасных паттернов (SQL injections, secrets in code)
  - `verify_tests()`: Проверка покрытия тестами (coverage > 80%)

- **Audit Trails**: Логирование в `/logs/audit_trail.jsonl`

#### Integration Points:
- **`orchestrator.py`**: После `Phase 4: Code Generation` добавляется `Phase 4.5: Audit`
- **`ralph_loop.py`**: Ralph Loop вызывает Auditor перед деплоем (Deep Mode)

#### Roles:
- **Believer**: Модель, написавшая код (Kimi/DeepSeek)
- **Skeptic**: Auditor Agent (Gemini Flash или Claude)
- **Judge**: Пользователь или финальный Run Tests

---

### 3. Task-to-Plan Workflow (MODIFY)

**Цель**: Запретить генерацию кода без утвержденной спецификации.

#### Компоненты:
- **`/specs/*.md`** (NEW Directory)
  - Пример: `/specs/api_v2.md`, `/specs/payment_flow.md`

- **Validation Logic** в `orchestrator.py`:
  ```python
  def _validate_spec_exists(self, task: str) -> bool:
      # Check if /specs/{task_name}.md exists
      # If not, prompt user: "Create spec first or proceed without?"
  ```

#### User Flow:
1. USER: "Добавь оплату через Stripe"
2. AGENT: "Спецификация `/specs/stripe_integration.md` не найдена. Создать её на основе вашего запроса?"
3. USER: "Да"
4. AGENT: Создает spec → Просит approval → Генерирует код

---

## 🛠️ Implementation Phases

### Phase 1: Context Builder Integration (3-5 days)

#### Tasks:
- [x] Research RAG best practices (DONE)
- [ ] Create `/toolkit/agents/context_builder.py`
- [ ] Implement `scan_project()` and `build_index()`
- [ ] Create `/knowledge/` directory with sample ontologies
- [ ] Integrate Context Builder into `orchestrator._prepare_context()`
- [ ] Unit tests for RAG retrieval accuracy

#### Deliverables:
- Working Context Builder Agent
- Sample `/knowledge/b2b_categories.json`
- Integration tests

---

### Phase 2: Auditor Agent (2-3 days)

#### Tasks:
- [x] Research Auditor patterns (DONE)
- [ ] Create `/toolkit/agents/auditor.py`
- [ ] Implement `audit_code()` with spec validation
- [ ] Implement `security_scan()` using bandit/semgrep rules
- [ ] Add `Phase 4.5: Audit` to Orchestrator
- [ ] Create audit trail logger

#### Deliverables:
- Auditor Agent with 3 verification modes
- Audit trail logs
- Integration with Ralph Loop

---

### Phase 3: Task-to-Plan Workflow (2 days)

#### Tasks:
- [ ] Create `/specs/` directory structure
- [ ] Implement spec validation in `orchestrator.py`
- [ ] Create spec templates (API, Feature, Refactor)
- [ ] Add user prompts for missing specs
- [ ] Update CLI to support `--spec` flag

#### Deliverables:
- Spec-driven workflow
- 3 spec templates
- User approval flow

---

### Phase 4: System Integration & Testing (3 days)

#### Tasks:
- [ ] End-to-end test: Context Builder → Code Gen → Auditor
- [ ] Stress test: 1000+ file repository indexing
- [ ] Verify minimal impact on existing `router.py` and `ralph_loop.py`
- [ ] Update `task.md` and `walkthrough.md`
- [ ] Create AntiQ v1.1 release notes

#### Deliverables:
- Green CI/CD pipeline
- Performance benchmarks
- Updated documentation

---

## 🔒 Backward Compatibility

### Non-Breaking Changes:
- All new components are **optional** and activated via flags:
  - `--with-context-builder`
  - `--with-auditor`
  - `--require-spec`
- Existing workflows (`swarm`, `consilium`, `agentic`) continue working unchanged

### Migration Path:
- Users can enable features incrementally:
  1. Start with Context Builder only (no code changes required)
  2. Add Auditor for critical projects
  3. Enforce Task-to-Plan for production systems

---

## 📊 Success Metrics

| Metric | Current | Target (v1.1) |
|--------|---------|---------------|
| Code Quality (Audit Pass Rate) | N/A | > 90% |
| Context Window Usage | ~80% | < 50% (via RAG) |
| Time to First Code | ~5 min | ~3 min (with spec) |
| Bug Rate (Post-Deployment) | Baseline | -30% |
| Compliance (Audit Trails) | 0% | 100% (for flagged tasks) |

---

## ⚠️ Risks & Mitigation

### Risk 1: RAG Retrieval Accuracy
**Impact**: Context Builder может "не найти" нужный файл  
**Mitigation**: Fallback на старое поведение (подавать весь контекст). Логировать miss rate.

### Risk 2: Auditor False Positives
**Impact**: Auditor отклоняет валидный код  
**Mitigation**: Пользователь может override с флагом `--skip-audit`. Логировать overrides для тюнинга.

### Risk 3: Spec Overhead
**Impact**: Создание спецификаций замедляет workflow  
**Mitigation**: Агент создает черновик spec автоматически. Пользователь только правит.

---

## 🚀 Deployment Plan

### Pre-Deployment:
1. Backup текущей версии через `git tag v1.0-stable`
2. Create feature branch: `antiq/v1.1-context-swarm`
3. Run regression tests on existing projects

### Deployment:
1. Merge to `main` после approval всех тестов
2. Update CLI help: `antigravity --version` → "AntiQ v1.1"
3. Publish release notes в `/brain/*/walkthrough.md`

### Post-Deployment:
1. Monitor audit trails for first 48h
2. Collect user feedback on spec workflow
3. Tune RAG retrieval parameters based on miss rate

---

## 📝 Next Steps

1. **User Approval**: Ревью этого плана и подтверждение
2. **Phase 1 Kickoff**: Начать с Context Builder (самый низкий риск)
3. **Daily Standups**: Обновление `task.md` после каждой фазы

---

*План составлен на основе исследования 20+ источников по Multi-Agent Orchestration 2026 (Microsoft, Anthropic, Google Research).*
