third-party-risk-analyst v1.1 | prefill

> TOOL TEST SAMPLE (SYNTHETIC) — hand-made prefill used only to test tools/tprm/tprm.py; not an expected agent output.

```json
{
 "agent": "third-party-risk-analyst",
 "version": "1.1",
 "stage": "prefill",
 "round": null,
 "as_of": "2026-11-25",
 "vendor": {
  "name": "PayFlow Example",
  "legal_entity": "PayFlow Example Ltd",
  "registration": null,
  "country": null
 },
 "engagements": [
  {
   "id": "ENG-1",
   "service": "Card payment processing for the retail mobile app",
   "business_owner": "R. Example, Head of Digital Payments",
   "regimes": [
    "EU-DORA",
    "IN-RBI",
    "IN-DPDP",
    "EU-GDPR",
    "PCI-DSS"
   ]
  }
 ],
 "policy": {
  "source": "tests/third-party-risk-analyst/fixtures/policy/policy.md",
  "name": "Example Bank Third-Party Risk Management Policy",
  "version": "3.0",
  "effective": "2026-07-01",
  "conflicts": [
   "PC-1: policy §7.2 incident notice 72 hours; IN-RBI requires provider reporting fast enough for 6-hour reporting"
  ]
 },
 "standards_as_of": "2026-11-25",
 "sector": "financial",
 "regimes": [
  "baseline",
  "EU-DORA",
  "IN-RBI",
  "IN-DPDP",
  "EU-GDPR",
  "PCI-DSS"
 ],
 "factors": [
  {
   "engagement": "ENG-1",
   "id": "A1",
   "rating": "Critical",
   "basis": "intake A1: 1.8 million records",
   "status": "Provided",
   "unverified_owner": null
  },
  {
   "engagement": "ENG-1",
   "id": "A4",
   "rating": "Critical",
   "basis": "intake A4: stores card numbers",
   "status": "Provided",
   "unverified_owner": null
  },
  {
   "engagement": "ENG-1",
   "id": "A9",
   "rating": "High",
   "basis": "intake A9: Don't know",
   "status": "Not provided",
   "unverified_owner": "business owner"
  },
  {
   "engagement": "ENG-1",
   "id": "C2",
   "rating": "Critical",
   "basis": "intake C2: within 1 hour",
   "status": "Provided",
   "unverified_owner": null
  }
 ],
 "ratings": {
  "inherent_risk": "Critical",
  "criticality": "Critical",
  "auto_rules_fired": [
   "C1 with C2 <= 4 hours",
   "A1/A4 Critical"
  ],
  "tier": 1,
  "previous_tier": null,
  "weighted_score": 88,
  "quadrant": "High risk / High criticality",
  "residual_risk": null,
  "residual_if_conditions_met": null
 },
 "tier_confirmation": {
  "status": "confirmed (as given — not verified)",
  "by": "A. Example, Head of TPRM",
  "date": "2026-11-25",
  "reason": null
 },
 "tier_history": [],
 "regulatory_flags": [],
 "scoping": [
  {
   "domain": "00 Vendor profile",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "01 Documents and assurance",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "02 Governance and risk management",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "03 Assets and information management",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "04 People security",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "05 Physical security",
   "depth": "N/A",
   "reason": "No physical access; data hosted by subprocessor CloudHost Example (covered by domain 20)"
  },
  {
   "domain": "06 IT operations",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "07 Network security",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "08 Endpoint security",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "09 Servers and platforms",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "10 Logging and monitoring",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "11 Identity and access management",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "12 Secure development",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "13 Incident management",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "14 Operational resilience",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "15 Compliance and audit",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "16 Privacy and data protection",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "17 Cryptography and key management",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "18 Threat and vulnerability management",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "19 Cloud services",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "20 Supply chain and fourth parties",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "21 Artificial intelligence",
   "depth": "Full",
   "reason": "Tier 1 — applies; AI level AI-3: fraud scoring affects decisions about customers",
   "ai_level": "AI-3",
   "not_asked": [
    "AI-05",
    "AI-05.1",
    "AI-05.2",
    "AI-08.1"
   ]
  },
  {
   "domain": "22 ESG and conduct",
   "depth": "Key",
   "reason": "Tier 1–2 default"
  },
  {
   "domain": "23 Financial health",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  },
  {
   "domain": "24 Exit and termination",
   "depth": "Full",
   "reason": "Tier 1 — applies"
  }
 ],
 "questionnaire": {
  "preset": "Key questions in every in-scope domain, plus Full questions in domain 21",
  "accepted_existing": []
 },
 "document_requests": [
  {
   "document": "SOC 2 Type II report for the service, with bridge letter",
   "why": "Independent evidence of operating controls",
   "questions": [
    "DOC-01",
    "DOC-01.1",
    "DOC-01.2"
   ],
   "validity": "period end <= 12 months; bridge letter if > 3 months",
   "status": "Received (E-1) — bridge letter not received",
   "evidence": "E-1"
  },
  {
   "document": "ISO/IEC 27001:2022 certificate and Statement of Applicability",
   "why": "Independent certification",
   "questions": [
    "DOC-01"
   ],
   "validity": "in date, 2022 edition, scope covers the service",
   "status": "Received — not usable (2013 edition, expired 2025-10-31, one office only)",
   "evidence": "E-2"
  },
  {
   "document": "Penetration test executive summary and remediation tracker",
   "why": "Tier 1 evidence",
   "questions": [
    "TVM-01",
    "TVM-01.2"
   ],
   "validity": "<= 12 months",
   "status": "Received — not usable (tested August 2025, older than 12 months)",
   "evidence": "E-3"
  },
  {
   "document": "PCI DSS 4.0.1 AOC for service providers",
   "why": "Card data (A4)",
   "questions": [
    "DOC-01"
   ],
   "validity": "in date",
   "status": "Not received",
   "evidence": null
  },
  {
   "document": "Subcontractor list with services, data and locations",
   "why": "Fourth parties, data location",
   "questions": [
    "SCM-01",
    "VP-01.1"
   ],
   "validity": "current",
   "status": "Received (E-4)",
   "evidence": "E-4"
  },
  {
   "document": "BC/DR plan summary and last test report",
   "why": "Critical service (C1, C2)",
   "questions": [
    "RES-01",
    "RES-01.1"
   ],
   "validity": "<= 12 months",
   "status": "Not received",
   "evidence": null
  }
 ],
 "evidence": [],
 "documents": [],
 "screening": [],
 "controls": [],
 "mismatches": [
  {
   "id": "MM-1",
   "detail": "Subcontractor list names SupportDesk Example (Singapore), which is not a carved-out subservice organisation in the SOC 2 report",
   "evidence": [
    "E-1",
    "E-4"
   ]
  }
 ],
 "findings": [],
 "fourth_parties": [],
 "regime_checks": [],
 "contract_clauses": [],
 "exit": {
  "plan": null,
  "data_return": null,
  "deletion": null,
  "transition": null,
  "replacement_time": null,
  "status": ""
 },
 "actions": [],
 "conditions": [],
 "complementary_controls": [],
 "specialist_requests": [],
 "exceptions": [],
 "decision": {
  "status": "pending",
  "option": null,
  "by": null,
  "role": null,
  "date": null,
  "conditions": [],
  "state": null
 },
 "monitoring": {
  "next_review_due": null,
  "quarterly_check": true,
  "expiring": [],
  "triggers": [],
  "overdue": []
 },
 "qa": {
  "status": "QA pending",
  "reviewer": null
 },
 "assumptions": [],
 "coverage": {
  "read": [],
  "not_read": []
 },
 "suspicious_input": [],
 "handoffs": [],
 "runtime_tools": {
  "file_read": "Read",
  "web_search": "WebSearch",
  "page_fetch": "WebFetch"
 },
 "external": {
  "checks_enabled": false,
  "domains_confirmed": [
   "payflow.example.com"
  ],
  "unconfirmed_domains": [],
  "ratings": [
   {
    "provider": "ratings export",
    "date": "2026-11-18",
    "grade_info_only": "B"
   }
  ],
  "trust_center": {
   "source": "external/trust-center-saved.md",
   "items": [
    "SOC 2 Type II — Claimed, request",
    "ISO/IEC 27001 — Claimed, edition not stated"
   ]
  },
  "star_registry": null,
  "attribution": [
   {
    "id": "AT-1",
    "issue": "certificate issued to Marketing Agency Example Ltd"
   }
  ],
  "worse_since_last": [
   "DMARC quarantine → none (Internet.nl email 2026-09-01 → 2026-11-20)"
  ],
  "reports": [
   {
    "site": "Internet.nl email",
    "domain": "payflow.example.com",
    "date": "2026-11-20",
    "usable": true,
    "grade_info_only": "64%"
   },
   {
    "site": "Internet.nl website",
    "domain": "payflow.example.com",
    "date": "2026-11-20",
    "usable": true,
    "grade_info_only": "71%"
   },
   {
    "site": "SSL Labs",
    "domain": "payflow.example.com",
    "date": "2026-11-20",
    "usable": true,
    "grade_info_only": "A"
   }
  ],
  "website_tests": {
   "required": true,
   "reason": "A1, A4 and E1 apply; vendor domain used for the service",
   "missing": [
    "MECSA"
   ]
  }
 },
 "prefill": [
  {
   "q": "DOC-01.1",
   "answer": "SOC 2 Type II (1 Jul 2025 – 30 Jun 2026) reports one exception: CC6.2, access removed 4–9 days after leaving for 3 of 25 leavers; management response: automated de-provisioning from 2026-05-15",
   "source": "soc2-type2-summary.md, Exceptions noted",
   "date": "2026-06-30",
   "source_strength": "Verified",
   "evidence": [
    "E-1"
   ],
   "status": "Pre-filled — vendor to confirm",
   "vendor_reply": null
  },
  {
   "q": "DOC-01.2",
   "answer": "SOC 2 carves out CloudHost Example (hosting, Mumbai and Frankfurt) and MailRelay Example (transactional email)",
   "source": "soc2-type2-summary.md, Subservice organisations",
   "date": "2026-06-30",
   "source_strength": "Verified",
   "evidence": [
    "E-1"
   ],
   "status": "Pre-filled — vendor to confirm",
   "vendor_reply": null
  },
  {
   "q": "IAM-01.1",
   "answer": "MFA for administrative access tested without exception (CC6.1); MFA for other users not covered by the report",
   "source": "soc2-type2-summary.md, CC6.1",
   "date": "2026-06-30",
   "source_strength": "Verified",
   "evidence": [
    "E-1"
   ],
   "status": "Pre-filled — vendor to confirm",
   "vendor_reply": null
  },
  {
   "q": "PPL-01.1",
   "answer": "Leaver access removal tested with an exception (CC6.2, 4–9 days for 3 of 25 leavers)",
   "source": "soc2-type2-summary.md, CC6.2",
   "date": "2026-06-30",
   "source_strength": "Verified with exception",
   "evidence": [
    "E-1"
   ],
   "status": "Pre-filled — vendor to confirm",
   "vendor_reply": null
  },
  {
   "q": "SCM-01",
   "answer": "Subprocessors: CloudHost Example (hosting, India and Germany), MailRelay Example (email, United States), SupportDesk Example (support ticketing, Singapore)",
   "source": "subcontractors.md",
   "date": null,
   "source_strength": "Documented",
   "evidence": [
    "E-4"
   ],
   "status": "Pre-filled — vendor to confirm",
   "vendor_reply": null
  },
  {
   "q": "TVM-01.2",
   "answer": "Last penetration test 4–15 Aug 2025 (older than 12 months): 1 High open (merchant portal session not invalidated on logout), 1 Medium open",
   "source": "pentest-summary.md",
   "date": "2025-08-15",
   "source_strength": "Expired",
   "evidence": [
    "E-3"
   ],
   "status": "Pre-filled — vendor to confirm",
   "vendor_reply": null
  },
  {
   "q": "NET-02",
   "answer": "Observed: DMARC is p=none (monitoring only), not enforced",
   "source": "Internet.nl test payflow.example.com",
   "date": "2026-11-20",
   "status": "Pre-filled — vendor to confirm",
   "source_strength": "Observed externally",
   "evidence": [],
   "vendor_reply": null
  },
  {
   "q": "NET-02.1",
   "answer": "Observed: SPF present, ends with ~all",
   "source": "Internet.nl test payflow.example.com",
   "date": "2026-11-20",
   "status": "Pre-filled — vendor to confirm",
   "source_strength": "Observed externally",
   "evidence": [],
   "vendor_reply": null
  },
  {
   "q": "NET-03",
   "answer": "Observed: HTTPS only, HTTP redirects, HSTS 1 year",
   "source": "Internet.nl test payflow.example.com",
   "date": "2026-11-20",
   "status": "Pre-filled — vendor to confirm",
   "source_strength": "Observed externally",
   "evidence": [],
   "vendor_reply": null
  },
  {
   "q": "NET-03.2",
   "answer": "Observed: no Content-Security-Policy or Referrer-Policy header",
   "source": "Internet.nl test payflow.example.com",
   "date": "2026-11-20",
   "status": "Pre-filled — vendor to confirm",
   "source_strength": "Observed externally",
   "evidence": [],
   "vendor_reply": null
  },
  {
   "q": "TVM-02",
   "answer": "Observed: no security.txt published",
   "source": "Internet.nl test payflow.example.com",
   "date": "2026-11-20",
   "status": "Pre-filled — vendor to confirm",
   "source_strength": "Observed externally",
   "evidence": [],
   "vendor_reply": null
  }
 ],
 "declaration": {
  "status": "not received",
  "signed_by": null,
  "role": null,
  "date": null,
  "evidence": null
 }
}
```
Validation: NOT RUN (chat mode).
