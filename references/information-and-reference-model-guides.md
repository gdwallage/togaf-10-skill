# Information architecture, sustainability and reference-model guides (G234, G238, G21B, G242, G21D, G21H, G21I, G175)

Contents: 1 When to use these · 2 Information Architecture series (G238, G234, G21B) · 3 Sustainability (G242) · 4 Reference models (G21H, G21D) · 5 Microservices (G21I) · 6 Historical: TRM (G175) · 7 Cross-cutting points

Depth: **summary level**. These guides were read for purpose, structure and main concepts; open the guide before giving detailed procedures from it. All content is guidance ("G### suggests"), not the standard. Quote exact titles only.

## 1 When to use these
Consult when the architecture scope is a data or BI capability (G238, G234, G21B), reducing the environmental impact of information systems (G242), digital business or public-sector reference models (G21H, G21D), or microservices (G21I). The TRM (G175) is historical.

## 2 Information Architecture series
Shared pattern across the three guides: an architecture capability definition, an ADM specialisation for the topic, guidance for the Architecture Vision and roadmap, reference models for business functions and application functions, written using ArchiMate notation; best practices generalised from project experience (G234 preface; G238 §1; G21B §1).
- **G238 Information Architecture: Business Intelligence & Analytics**: reference models for assessing and designing BI & Analytics capabilities (high-level model, business functions, application functions) and an ADM specialisation including reference roadmap steps for Phase F (G238 §2–3). Aims to speed delivery, train data architects, and give data professionals a common language (G238 §1).
- **G234 Information Architecture: Metadata Management**: framework for metadata management capability, with high-level reference model, business functions and application view; TOGAF adaptation, guidelines for a business and for information (G234 §3–4). Emphasises the benefits and effort of data documentation.
- **G21B Information Architecture: Customer Master Data Management (C-MDM)**: capability definition, ADM specialisation, guidelines for the Architecture Vision, architecture principles, reference roadmap steps, kernel customer data scope, detailed functions reference model, and integration of C-MDM systems (G21B §1–6).
- ADM hooks: Vision (capability scope, principles), B/C (functions and applications), E/F (roadmap steps). Pair with G190 (information concepts) and G211 (capabilities).

## 3 G242 Environmentally Sustainable Information Systems
- Proposes a systemic Enterprise Architecture approach to reduce the environmental impact of information systems and support the Paris Agreement goals; opens with ICT growth and emissions, metals, e-waste and water (G242 §1).
- Capabilities (§3): purpose of a digital sustainability capability, deploying a sustainable IS policy, culture, developing and rolling out, architecting and building, measuring impact, engaging customers/providers/partners, operating, and governing the transition.
- ADM specialisation by phase, Preliminary to Requirements Management (G242 §4); reference model with business function descriptions (G242 §5); integration methodologies and standardisation (G242 §6).
- Use: add sustainability principles to the Architecture Principles deliverable, measures to the Capability Assessment, and impact criteria to alternatives and trade-offs.

## 4 Reference models
- **G21H TOGAF Digital Business Reference Model (DBRM)**: context and scope for digital transformation; extensive key-concepts glossary (for example business ecosystem, customer journey, digital platform, digital product); DBRM elements in detail; digital architecture development; TOGAF adoption (G21H §1–6).
- **G21D Government Reference Model (GRM)**: a reference-model template to describe any public-sector business so architects can use common building blocks; organised by government areas including international affairs and trade, defence and security, general government and local services, young people and education, health and community wellbeing, justice and home affairs, financial, growth/housing/environment, policy/performance/population/innovation, shared services, transport and operations (G21D §1–12). Objective: standard template to support collaboration and the Business Architecture profession (G21D §1.1).
- Use: as a starting point for the Business Architecture catalogs and capability map in the relevant industry; adapt, do not adopt wholesale.

## 5 G21I Microservices Architecture (MSA)
- Guidance on using the TOGAF Standard to develop, manage and govern MSA, or architectures where MSA is in scope; MSA only, not SOA (G21I §1).
- Fourteen chapters: definition of MSA, enterprise architecture in a distributed world, using the framework for MSA, then each ADM phase from Preliminary to H, and a summary (G21I §2–14). Phase 5 covers maturity and readiness and governance for MSA.
- Use: when scope includes distributed service-based solutions; pair with G248 (building blocks), G20F/G210 (agile delivery), G152 (security).

## 6 G175 TOGAF Technical Reference Model (TRM): historical (September 2017)
- Defines the TOGAF TRM: motivations, concepts and role of the TRM, high-level breakdown, detailed platform service categories, application-platform taxonomy and detailed platform taxonomy (G175 §1–6). Previously published as G164.
- **Status**: from the TOGAF 9.2 era; it is not in the 10th Edition guide set. The Open Group marks it historical but applicable for compatibility. C220 mentions a TRM only as a gap-analysis example (C220 Part 2 §5.3). Label any use "historical, 9.x" and do not present it as part of the 10th Edition.

## 7 Cross-cutting points
The series guides share one contract: they supplement, never replace, C220 content. Use their reference models as inputs to catalogs and gap analysis, and record choices as "G### suggests". Missing detail: say "summary-level coverage; read the guide for procedure".
