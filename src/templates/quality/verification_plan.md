# 🛡️ Plano de Verificação — [Nome da Task/Feature]

> **ID:** [ITERACAO].[TASK] | **Alvo:** [Código/Arquitetura/Documentação]
> **Data:** [DATA]

---

## 1. Objetivos da Verificação
[Descreva o que este plano pretende validar: integridade de dados, transições de estado, segurança, etc.]

---

## 2. Estratégia de Testes
### 2.1 Testes Automatizados (RSpec)
- [ ] **Model Specs:** Validar [Entidades] e [Associações].
- [ ] **Request Specs:** Validar fluxos de [Controllers] e [Permissões].
- [ ] **System Specs:** Validar interações [Hotwire/Stimulus].

### 2.2 Verificação Manual / Adversarial
- [ ] **Edge Case 1:** [Descrição]
- [ ] **Injeção de Erro:** [Descrição do cenário de falha esperada]

---

## 3. Checklist de Governança
- [ ] **Auditoria:** PaperTrail ativo em modelos modificados?
- [ ] **FSM:** Transições de estado protegidas?
- [ ] **I18n:** Traduções aplicadas corretamente?
- [ ] **UX:** Alinhado com AdminLTE 4?

---

## 4. Resultados Esperados
- [Resultado A]
- [Resultado B]

---

> **Executor:** Code Reviewer / Bug Finder
