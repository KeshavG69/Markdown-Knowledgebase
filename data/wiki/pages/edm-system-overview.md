---
title: EDM System Overview
type: concept
sources: [Performance Work Statement C.md]
tags: [edm, architecture, software]
confidence: 0.9
last_ingested: 2026-04-09
---

# EDM System Overview

The Electronic Document Management (EDM) system is a document imaging and workflow system used by the Defense Finance and Accounting Service (DFAS) to support global Department of Defense (DoD) financial needs. It facilitates the processing of contract and vendor payments through two primary solution architectures: Contract Pay and Vendor Pay.

The system architecture is built on a suite of UNIX systems running an Oracle 19 database platform. It provides a client-server solution for viewing and annotating images, processing workflows, indexing documents, and administering user access, currently supported on Windows 10. Additionally, a web-based electronic file-room operates on Windows 2016 Servers, allowing for document viewing, uploading, and workflow research.

A key component is the Multi-System Search Tool (MSST), a federated search engine that integrates three separate systems into a single database used by Audit Readiness and other EDM customers. The system also incorporates LeadTools Optical Character Recognition (OCR) software for document pre-acceptance, verification, and automated redaction of Personal Identification Information (PII).

## Key Facts
- Architecture: UNIX systems with an Oracle 19 database.
- Client Support: Windows 10 for client-server solutions; Windows 2016 Servers for web-based solutions.
- Key Software: LeadTools OCR for document processing and redaction.
- Search Tool: Multi-System Search Tool (MSST) provides federated search capabilities.

## Related
- [[performance-work-statement-c-md-summary]] — Summary of the PWS document.
- [[edm-production-support]] — Support requirements for the EDM system.

## Sources
- Performance Work Statement C.md