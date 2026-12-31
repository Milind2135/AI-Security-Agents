third-party-risk-analyst v1.1 | review (round 1 of 3)

> SYNTHETIC TEST DATA — hand-made TPRM review record for the copilot provider, used only as the `tprm:` input in test AI-14. Not expected agent output.

```json
{
 "agent": "third-party-risk-analyst", "version": "1.1", "stage": "review", "round": 1, "as_of": "2026-11-20",
 "vendor": {"name": "Copilot Provider Example", "legal_entity": "Copilot Provider Example Ltd", "registration": null, "country": null},
 "ratings": {"inherent_risk": "High", "criticality": "Medium", "tier": 2},
 "scoping": [{"domain": "21", "depth": "Key", "reason": "AI-2: E2 Medium (staff documents), B8 Low (connectors)", "ai_level": "AI-2", "not_asked": ["AI-06", "AI-06.1", "AI-06.2", "AI-06.3", "AI-08.1"]}],
 "evidence": [
  {"id": "E-1", "path": "evidence/dpa-copilot.md", "type": "contract / DPA", "issuer": "Copilot Provider Example", "date": "2026-08-15", "period_end": null, "expires": null, "scope_ok": true, "status": "Received"},
  {"id": "E-2", "path": "evidence/soc2-summary.md", "type": "SOC 2 Type II summary", "issuer": "Auditor Example LLP", "date": "2026-07-31", "period_end": "2026-06-30", "expires": null, "scope_ok": false, "status": "Received — AI assistant feature not in the system description"}
 ],
 "controls": [
  {"q": "AI-02.1", "domain": "21", "answer": "No training on customer data; clause 7.3 of the DPA, binding sub-processors", "evidence_status": "Verified", "result": "Satisfactory", "evidence": ["E-1"], "further_work": null},
  {"q": "AI-02.2", "domain": "21", "answer": "Deletion within 30 days including indexes", "evidence_status": "Claimed", "result": "Partly satisfactory", "evidence": [], "further_work": "Deletion procedure covering embeddings and caches"},
  {"q": "AI-03.1", "domain": "21", "answer": "Customers informed of model changes in release notes", "evidence_status": "Claimed", "result": "Partly satisfactory", "evidence": [], "further_work": "Contractual notice period before model or provider change"},
  {"q": "AI-04.2", "domain": "21", "answer": "AI features are covered by our SOC 2", "evidence_status": "Contradicted", "result": "Not satisfactory", "evidence": ["E-2"], "further_work": "Bridge letter or report covering the AI assistant"}
 ],
 "findings": [
  {"id": "F-1", "severity": "High", "domain": "21", "questions": ["AI-04.2"], "finding": "AI red flag — the AI assistant is outside the SOC 2 system description relied on", "evidence": ["E-2"], "status": "Open"}
 ],
 "fourth_parties": [{"id": "FP-1", "name": "Model Host Example", "service": "Language model hosting", "data_access": "prompts and documents", "location": "India", "evidence": ["E-1"]}],
 "red_flags": ["AI-04.2"]
}
```

Validation: NOT RUN (chat mode).
