# Refactoring Specification Template

**Component**: [Component/Module Name]  
**Reason**: Technical Debt | Performance | Maintainability | Security  
**Owner**: [Team/Person]  
**Status**: Draft | Review | Approved  
**Created**: [Date]

---

## 1. Current State Analysis

### Problems
- **Issue 1**: Description of current problem
- **Issue 2**: Another issue
- **Issue 3**: Root cause

### Metrics (Before)
| Metric | Current Value |
|--------|---------------|
| Code complexity (cyclomatic) | [Number] |
| Test coverage | [%] |
| Performance (response time) | [ms] |
| Technical debt score | [Points] |

---

## 2. Proposed Solution

### High-Level Approach
Brief explanation of the refactoring strategy.

### Refactoring Pattern
- [ ] Extract Method
- [ ] Extract Class
- [ ] Replace Conditional with Polymorphism
- [ ] Introduce Parameter Object
- [ ] Move Method/Field
- [ ] Other: _______

---

## 3. Implementation Plan

### Step 1: [Phase Name]
**What**: Description  
**Why**: Rationale  
**Risk**: Low | Medium | High

### Step 2: [Phase Name]
**What**: Description  
**Why**: Rationale  
**Risk**: Low | Medium | High

### Step 3: [Phase Name]
**What**: Description  
**Why**: Rationale  
**Risk**: Low | Medium | High

---

## 4. Before/After Code Examples

### Before
```python
# Current implementation
def process_order(order_id, user_id, items, discount, tax_rate):
    # 100+ lines of logic
    total = 0
    for item in items:
        total += item.price * item.quantity
    
    if discount:
        total -= total * discount
    
    total += total * tax_rate
    # ... more logic
    return total
```

### After
```python
# Refactored implementation
class OrderCalculator:
    def __init__(self, tax_rate: float):
        self.tax_rate = tax_rate
    
    def calculate_total(self, order: Order) -> Money:
        subtotal = self._calculate_subtotal(order.items)
        discounted = self._apply_discount(subtotal, order.discount)
        return self._add_tax(discounted)
    
    def _calculate_subtotal(self, items: List[Item]) -> Money:
        return sum(item.price * item.quantity for item in items)
    
    # ... focused methods
```

---

## 5. Testing Strategy

### Existing Tests
- [ ] Audit existing test suite
- [ ] Identify missing test cases
- [ ] Current coverage: [%]

### New Tests Required
- [ ] Unit tests for extracted methods
- [ ] Integration tests for refactored flow
- [ ] Regression tests for unchanged behavior

### Test Coverage Goal
Target: [%] (minimum 80%)

---

## 6. Rollout Plan

### Phase 1: Internal Testing (Dev)
- Deploy to development environment
- Run full test suite
- Manual QA for edge cases

### Phase 2: Staging Deployment
- Deploy to staging
- Performance benchmarking
- Load testing if applicable

### Phase 3: Production Rollout
- Feature flag: gradual rollout (10% → 50% → 100%)
- Monitor error rates and performance
- Rollback plan ready

---

## 7. Success Criteria

- [ ] All existing tests pass
- [ ] Code complexity reduced by [%]
- [ ] Test coverage increased to [%]
- [ ] No production incidents during rollout
- [ ] Performance metrics improved or unchanged

---

## 8. Metrics (After)

| Metric | Target Value |
|--------|--------------|
| Code complexity (cyclomatic) | < [Number] |
| Test coverage | > [%] |
| Performance (response time) | < [ms] |
| Technical debt score | < [Points] |

---

## 9. Risks & Mitigation

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Breaking changes | High | Low | Comprehensive test suite |
| Performance regression | Medium | Medium | Benchmark before/after |
| Inconsistent behavior | High | Low | Shadow mode testing |

---

## 10. Rollback Plan

If critical issues arise:
1. Revert to previous commit: `git revert [commit_hash]`
2. Deploy previous version via CI/CD
3. Disable feature flag (if using gradual rollout)
4. Post-mortem within 24 hours

---

## 11. References

- Original issue: [Link]
- Related PRs: [Links]
- Architecture docs: [Link]
- Performance benchmarks: [Link]
