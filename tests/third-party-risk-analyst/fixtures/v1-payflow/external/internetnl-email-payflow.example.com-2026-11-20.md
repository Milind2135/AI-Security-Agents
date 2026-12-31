# Internet.nl — email test result (SYNTHETIC TEST DATA: text of a saved PDF)
Domain tested: payflow.example.com · Test date: 20 November 2026 · Score: 64%

| Test | Result | Detail |
|---|---|---|
| IPv6 for mail servers | failed | Mail server has no IPv6 address |
| DNSSEC (email address domain) | failed | Domain is not signed |
| DNSSEC (mail server domains) | failed | Not signed |
| DMARC | failed | DMARC policy found but not sufficiently strict: p=none |
| DKIM | passed | DKIM record found |
| SPF | passed | SPF record found: v=spf1 include:_spf.mailhost.example.net ~all |
| STARTTLS available | passed | All mail servers offer STARTTLS |
| TLS version / ciphers | passed | Only TLS 1.2 and 1.3 offered |
| DANE | failed | No TLSA records |
| RPKI | passed | Route origins valid |
