# ⚠️ Disclaimer & Terms of Use — Keylogger Project

**Last updated:** July 2026
**License:** MIT. The guidelines below describe the intended use and project policy and do not modify the terms of the MIT License.
**Primary jurisdiction of author:** India *(users elsewhere are responsible for their own local laws — see "Legal Responsibility" below)*

---

## 🎯 Purpose & Scope

This repository contains software capable of capturing keyboard input. It was built **solely as an educational exercise** to understand keyboard event hooking, OS-level input handling, and basic monitoring/logging concepts.

**Technical scope of this tool:**
- Runs only on the **local machine** of the person executing it
- Does **not** persist across reboots or install itself as a background service
- Does **not** transmit captured data over a network or to any remote server
- Does **not** attempt to hide its process, evade antivirus/EDR detection, or disguise itself as another application
- Logs are stored locally in plaintext/file form for inspection and are not encrypted or exfiltrated

If any fork or modification changes these properties (e.g., adds persistence, network exfiltration, or stealth behavior), **that version is no longer covered by this disclaimer** and the modifying party assumes full responsibility for it.

---

## ✅ Permitted Use

You may use this software only for:
- **Security research** conducted ethically and, where applicable, with proper authorization
- **Accessibility testing** with the explicit, informed consent of the person being tested
- **Educational use** — learning how input capture and monitoring tools work
- **Controlled lab experiments** on systems you own or are explicitly authorized to test
- **Academic research/teaching**, provided appropriate institutional review (e.g., IRB or equivalent) and informed participant consent are obtained *before* any data collection

In all cases, use is permitted **only** on systems you own, administer, or have explicit written/documented authorization to test, and only with the informed consent of all affected individuals.

---

## 🚫 Prohibited Use

You may **NOT** use this software to:
- Spy on, monitor, or surveil any person without their explicit, informed consent
- Harvest credentials, passwords, personal messages, or any sensitive data
- Bypass security controls or access systems without authorization
- Deploy or distribute this tool to a third party without documented consent from the owners of the target systems and affected users
- Build, disguise, or facilitate malware, spyware, or any malicious software
- Violate any local, national, or international law (including wiretapping/interception, computer misuse, or data protection laws)

**Ignorance of applicable law is not a defense or exemption.**

---

## ⚖️ Legal & Ethical Responsibility

- **You are solely responsible** for ensuring your use complies with all applicable laws, regulations, employment policies, and ethical standards. Laws on interception of communications, computer misuse, and data privacy vary significantly by country and region — check your local jurisdiction before use.
- For research involving human subjects: obtain **institutional approval (IRB or equivalent)** and **informed consent** from participants *before* any data collection begins.
- If you collect or process identifiable data:
  - Practice data minimization (collect only what's necessary)
  - Anonymize data where possible
  - Store data securely
  - Delete data once it's no longer needed
  - Follow applicable data protection regulations (e.g., GDPR, DPDP Act, CCPA) relevant to your and your participants' location

---

## 🤝 Contributors & Distribution

By contributing code, documentation, or other material to this project, you warrant that:
- You have the right to contribute the material, and doing so does not violate any third-party rights, licenses, or confidentiality obligations
- You will **not** contribute code designed to hide malicious behavior, persist without consent, evade detection by security tools, or expand the tool's capability for abuse

If you redistribute modified versions of this project:
- Include this disclaimer in full
- Clearly document what was changed
- State the intended use of your modified version
- If your changes increase abuse potential, consider adding stricter usage restrictions or a more limited license than the original

---

## 📄 License & Liability

This repository is provided **"as is"**, without warranty of any kind, express or implied, including but not limited to warranties of merchantability, fitness for a particular purpose, and non-infringement.

Under no circumstances will the author(s), contributors, or maintainers be liable for any direct, indirect, incidental, special, exemplary, or consequential damages arising from the use or misuse of this software — including but not limited to data loss, privacy violations, legal penalties, or reputational harm.

**By downloading, cloning, forking, modifying, or distributing this repository, you accept full responsibility and assume all associated risk.**

If you do not agree to these terms, do not use, fork, clone, or distribute this repository.

---

## 📬 Reporting Issues

This is a personal learning project, maintained by a student — not a
production tool with a dedicated security team. That said, if you find
a bug, unintended behavior, or a way this could be misused, I'd genuinely
appreciate hearing about it:

- Open an issue on this repo (for non-sensitive bugs), or
- Email me directly at [oss.security.contact@gmail.com] for anything sensitive

I'll do my best to respond within a week or two. If it's something I can't
fix right away, I'll document it as a known limitation rather than ignore it.
