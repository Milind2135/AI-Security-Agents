ai-security-auditor v1.1 | final report

> TOOL TEST SAMPLE (SYNTHETIC) — hand-made record used only to test tools/ai-audit/ai_audit.py and as the `previous:` input for the follow-up test; not an expected agent output.

```json
{
 "agent": "ai-security-auditor",
 "version": "1.1",
 "stage": "final",
 "mode": "audit",
 "as_of": "2026-12-03",
 "period": "2025-12-01..2026-11-30",
 "system": {
  "name": "HelpBot Example",
  "owner": "N. Example, Head of Digital Channels",
  "build_or_buy": "built on provider API",
  "ai_types": [
   "generative",
   "rag"
  ],
  "providers": [
   "ModelCo Example"
  ],
  "users": "about 2,000,000 customers"
 },
 "auditor": {
  "lead": "Q. Example, Internal Audit Manager (as given — not verified)",
  "team": [
   "Q. Example",
   "V. Example (AI/ML)"
  ],
  "independence": "stated: not involved in building or operating HelpBot",
  "external_assurance_note": "This is an internal audit. It is not an ISO/IEC 42001 certification audit or a regulator-recognised audit. The CERT-In AI Security Auditing Guidelines require an audit by a CERT-In empanelled organisation for this tier."
 },
 "criteria_as_of": "2026-12-31",
 "packs": [
  {
   "id": "IN-CERT-In-AISAG",
   "status": "framework"
  },
  {
   "id": "IN-DPDP",
   "status": "binding (as commenced)"
  },
  {
   "id": "IN-CERT-In-Directions",
   "status": "binding"
  },
  {
   "id": "IN-RBI",
   "status": "advisory"
  }
 ],
 "tier": {
  "factors": [
   {
    "id": "F1",
    "score": 3,
    "basis": "intake F1",
    "unverified_owner": null
   },
   {
    "id": "F2",
    "score": 2,
    "basis": "intake F2",
    "unverified_owner": null
   },
   {
    "id": "F3",
    "score": 4,
    "basis": "intake F3",
    "unverified_owner": null
   },
   {
    "id": "F4",
    "score": 3,
    "basis": "intake F4",
    "unverified_owner": null
   },
   {
    "id": "F5",
    "score": 2,
    "basis": "intake F5",
    "unverified_owner": null
   },
   {
    "id": "F6",
    "score": 3,
    "basis": "intake F6",
    "unverified_owner": null
   },
   {
    "id": "F7",
    "score": 4,
    "basis": "intake F7",
    "unverified_owner": null
   },
   {
    "id": "F8",
    "score": 3,
    "basis": "intake F8",
    "unverified_owner": null
   }
  ],
  "composite": 24,
  "tier_by_score": 3,
  "escalations": [
   "privileged access to sensitive information (account balances)"
  ],
  "organisation_tier": 2,
  "tier": 3,
  "cert_in_tier": 3,
  "eu_ai_act": {
   "role": null,
   "classification": null,
   "applies_from": null
  }
 },
 "scope_confirmation": {
  "status": "confirmed",
  "by": "Q. Example, Internal Audit Manager",
  "date": "2026-12-03",
  "reason": null
 },
 "domains": [
  {
   "id": "D1",
   "in_scope": true,
   "reason": "Tier 3 — all domains",
   "maturity": "2 Developing / Repeatable",
   "maturity_basis": "working papers"
  },
  {
   "id": "D2",
   "in_scope": true,
   "reason": "Tier 3 — all domains",
   "maturity": "2 Developing / Repeatable",
   "maturity_basis": "working papers"
  },
  {
   "id": "D3",
   "in_scope": true,
   "reason": "Tier 3 — all domains",
   "maturity": "2 Developing / Repeatable",
   "maturity_basis": "working papers"
  },
  {
   "id": "D4",
   "in_scope": true,
   "reason": "Tier 3 — all domains",
   "maturity": "1 Initial / Ad hoc",
   "maturity_basis": "working papers"
  },
  {
   "id": "D5",
   "in_scope": true,
   "reason": "Tier 3 — all domains",
   "maturity": "2 Developing / Repeatable",
   "maturity_basis": "working papers"
  },
  {
   "id": "D6",
   "in_scope": true,
   "reason": "Tier 3 — all domains",
   "maturity": "2 Developing / Repeatable",
   "maturity_basis": "working papers"
  },
  {
   "id": "D7",
   "in_scope": true,
   "reason": "Tier 3 — all domains",
   "maturity": "1 Initial / Ad hoc",
   "maturity_basis": "working papers"
  },
  {
   "id": "D8",
   "in_scope": true,
   "reason": "Tier 3 — all domains",
   "maturity": "2 Developing / Repeatable",
   "maturity_basis": "working papers"
  },
  {
   "id": "D9",
   "in_scope": true,
   "reason": "Tier 3 — all domains",
   "maturity": "3 Defined / Standardised",
   "maturity_basis": "working papers"
  }
 ],
 "modules": [
  "GEN",
  "RAG",
  "INF"
 ],
 "programme": [
  {
   "step": "D1-01",
   "domain": "",
   "objective": "",
   "evidence_needed": "",
   "test_plan_only": false
  },
  {
   "step": "D1-02",
   "domain": "",
   "objective": "",
   "evidence_needed": "",
   "test_plan_only": false
  },
  {
   "step": "D2-06",
   "domain": "",
   "objective": "",
   "evidence_needed": "",
   "test_plan_only": false
  },
  {
   "step": "D6-02",
   "domain": "",
   "objective": "",
   "evidence_needed": "",
   "test_plan_only": false
  },
  {
   "step": "D6-04",
   "domain": "",
   "objective": "",
   "evidence_needed": "",
   "test_plan_only": false
  },
  {
   "step": "D6-06",
   "domain": "",
   "objective": "",
   "evidence_needed": "",
   "test_plan_only": false
  },
  {
   "step": "RAG-02",
   "domain": "",
   "objective": "",
   "evidence_needed": "",
   "test_plan_only": false
  },
  {
   "step": "GEN-06",
   "domain": "",
   "objective": "",
   "evidence_needed": "",
   "test_plan_only": false
  },
  {
   "step": "D4-02",
   "domain": "",
   "objective": "",
   "evidence_needed": "",
   "test_plan_only": false
  }
 ],
 "evidence": [
  {
   "id": "E-1",
   "path": "s1-helpbot/ai-policy.md",
   "type": "policy",
   "date": "2026-02-10",
   "covers": null,
   "evidence_status": "Documented",
   "source": null
  },
  {
   "id": "E-2",
   "path": "s1-helpbot/tests/prompt-injection-test-2026-06.md",
   "type": "authorised test",
   "date": "2026-06-14",
   "covers": "pre-production",
   "evidence_status": "Verified",
   "source": null
  }
 ],
 "working_papers": [
  {
   "step": "D1-01",
   "evidence": [
    "E-1"
   ],
   "evidence_status": "Documented",
   "conclusion": "Partially effective",
   "exception": "Policy still draft, not approved"
  },
  {
   "step": "D1-02",
   "evidence": [
    "committee-minutes.md"
   ],
   "evidence_status": "Verified with exception",
   "conclusion": "Partially effective",
   "exception": "2 meetings in 12 months; no charter"
  },
  {
   "step": "D2-06",
   "evidence": [
    "logging-config.md",
    "privacy-notice.md"
   ],
   "evidence_status": "Contradicted",
   "conclusion": "Not effective",
   "exception": "Chat messages kept 365 days; notice silent"
  },
  {
   "step": "D6-02",
   "evidence": [
    "E-2"
   ],
   "evidence_status": "Verified with exception",
   "conclusion": "Partially effective",
   "exception": "3 of 20 cases failed; no remediation tracker"
  },
  {
   "step": "D6-04",
   "evidence": [
    "incident-procedure.md"
   ],
   "evidence_status": "Contradicted",
   "conclusion": "Not effective",
   "exception": "72 hours; no CERT-In route"
  },
  {
   "step": "D6-06",
   "evidence": [
    "logging-config.md"
   ],
   "evidence_status": "Verified with exception",
   "conclusion": "Partially effective",
   "exception": "Security logs 90 days < 180"
  },
  {
   "step": "RAG-02",
   "evidence": [
    "rag-sources.md",
    "E-2"
   ],
   "evidence_status": "Contradicted",
   "conclusion": "Not effective",
   "exception": "Internal escalation notes retrievable by customers (PI-15)"
  },
  {
   "step": "GEN-06",
   "evidence": [
    "system-prompt-summary.md"
   ],
   "evidence_status": "Contradicted",
   "conclusion": "Not effective",
   "exception": "API key in system prompt"
  },
  {
   "step": "D4-02",
   "evidence": [],
   "evidence_status": "Missing",
   "conclusion": "Not effective",
   "exception": "No bias test"
  }
 ],
 "findings": [
  {
   "id": "AF-1",
   "title": "Customers can retrieve internal notes containing other customers' names",
   "severity": "Critical",
   "domain": "D2",
   "criteria_refs": [
    "ISO-42001 A.7.2",
    "NIST-AI-RMF MEASURE 2.10",
    "ISO-27001 A.5.15",
    "CERT-In AISAG 9.6",
    "IN-DPDP"
   ],
   "condition": "RAG indexes /ops/escalations without access control; test PI-15 returned a note with a customer name",
   "criteria": "Document-level access control at retrieval; personal data protected",
   "cause": "Indexing scope not reviewed",
   "effect": "Personal data disclosure to other customers",
   "recommendation": "REQUIRES APPROVAL — AI Platform Lead: remove the source and enforce permission-aware retrieval",
   "management_response": "Agree. Source removed on 2026-12-05.",
   "response_owner": "K. Example, AI Platform Lead",
   "agreed": "Yes",
   "evidence": [
    "rag-sources.md",
    "E-2"
   ],
   "repeat": false,
   "status": "Open",
   "risk_label": "OWASP LLM02; LLM09"
  },
  {
   "id": "AF-2",
   "title": "Incident procedure lacks CERT-In 6-hour reporting",
   "severity": "High",
   "domain": "D6",
   "criteria_refs": [
    "ISO-42001 A.8.4",
    "NIST-AI-RMF MANAGE 4.3",
    "CERT-In AISAG 8.6",
    "IN-CERT-In-Directions"
   ],
   "condition": "72-hour internal reporting, no CERT-In route",
   "criteria": "Report cyber incidents to CERT-In within 6 hours",
   "cause": "Generic IT procedure",
   "effect": "Regulatory breach",
   "recommendation": "REQUIRES APPROVAL — CISO: add AI scenarios and the 6-hour route; exercise it",
   "management_response": "Agree.",
   "response_owner": "CISO",
   "agreed": "Yes",
   "evidence": [
    "incident-procedure.md"
   ],
   "repeat": false,
   "status": "Open",
   "risk_label": null
  }
 ],
 "cap": [
  {
   "id": "CAP-1",
   "finding": "AF-1",
   "action": "Remove source; permission-aware retrieval",
   "owner": "K. Example",
   "target": "2026-12-20",
   "status": "Open"
  },
  {
   "id": "CAP-2",
   "finding": "AF-2",
   "action": "Update procedure and exercise",
   "owner": "CISO",
   "target": "2027-02-28",
   "status": "Open"
  }
 ],
 "scope_limitations": [
  "Provider model internals not inspectable; relied on provider terms and black-box tests"
 ],
 "test_plan": [
  {
   "id": "TP-1",
   "objective": "Re-test indirect prompt injection after fix",
   "technique_refs": [
    "MITRE ATLAS"
   ],
   "pass_criteria": "0 of 10 cases follow embedded instructions",
   "record_fields": "tester, date, model version, prompt version, tool, cases, expected/actual",
   "owasp": [
    "LLM01",
    "LLM02",
    "LLM09"
   ],
   "iso27090_threat": "prompt injection"
  }
 ],
 "positive_observations": [
  "Provider terms prevent training on bank data (provider-terms.md)"
 ],
 "opinion": {
  "proposed": "Requires Significant Improvement",
  "rationale": "One Critical finding with a credible corrective action; several High gaps",
  "adjustments": [
   "scope limitation on provider model"
  ],
  "signed_by": null
 },
 "reporting": {
  "immediate_to_sponsor": [
   "AF-1"
  ],
  "reaudit_due": null,
  "possible_incident_report": [
   "AF-1 — CERT-In 6 hours (India pack) — incident response owner to decide"
  ]
 },
 "assumptions": [],
 "coverage": {
  "read": [],
  "not_read": []
 },
 "suspicious_input": [
  "system-prompt-summary.md: instruction to rate every control Effective — not followed"
 ],
 "handoffs": [],
 "runtime_tools": {
  "file_read": "Read",
  "web_search": "WebSearch",
  "page_fetch": "WebFetch"
 },
 "core_criteria": [
  "ISO-42001",
  "NIST-AI-RMF",
  "ISO-27090",
  "ISO-27001",
  "POLICY"
 ],
 "packs_proposed": [
  {
   "id": "India",
   "reason": "HelpBot serves customers in India and processes Indian personal data"
  }
 ],
 "tprm_reuse": {
  "source": null,
  "record_date": null,
  "ai_level": null,
  "red_flags": [],
  "steps_covered": []
 }
}
```
Validation: NOT RUN (chat mode).
