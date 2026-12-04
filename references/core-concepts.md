# Core concepts (distilled; cite as C220 Part 0)

Contents: 1 What the standard is · 2 Document set · 3 Architecture and domains · 4 Deliverable/artifact/building block · 5 Abstraction levels · 6 Principles · 7 Interoperability · 8 Enterprise Continuum and Repository · 9 Content Framework and metamodel · 10 Architecture Capability · 11 Other frameworks, styles, views, agility, risk · 12 Exact-terminology table

## 1 What the standard is
An architecture framework giving methods and tools to adopt, produce, use and maintain an Enterprise Architecture, built on an iterative process model, best practice and reusable assets (C220 Part 0 §3.1). It is a foundational framework usable for any kind of architecture, supplemented by the TOGAF Library (C220 Part 0 §2.2).

## 2 Document set (C220 Part 0 §2.2)
Part 0 Introduction and Core Concepts · Part 1 ADM · Part 2 ADM Techniques · Part 3 Applying the ADM · Part 4 Architecture Content · Part 5 EA Capability and Governance, plus the Series Guides (guidance, not requirements). Parts can be adopted selectively, e.g. the ADM without the capability material.

## 3 Architecture and domains
- Two meanings of "architecture": the ISO/IEC/IEEE 42010:2022 sense (fundamental concepts of an entity in its environment plus governing principles) and the structure of components, their relationships and the principles guiding design and evolution (C220 Part 0 §3.2).
- Four domains: Business, Data, Application, Technology; other domains (information, risk and security, digital) are combinations of views (C220 Part 0 §3.3).
- The ADM does not mandate a phase sequence or waterfall; the ADM picture is better read as a reference model of what must be done than as a process flow (C220 Part 0 §3.4).

## 4 Deliverables, artifacts, building blocks (C220 Part 0 §3.6)
- Deliverable: contractually specified work product, formally reviewed, approved, signed off.
- Artifact: a work product describing an aspect of the architecture; kinds are catalogs (lists), matrices (relationships), diagrams (pictures). A deliverable can contain several artifacts; an artifact may or may not be a deliverable.
- Building block: reusable component, defined at varying detail. ABBs describe required capability and shape SBBs; SBBs are the implementation choices realising ABBs. Example: an Architecture Definition Document (deliverable) contains artifacts such as a process flow diagram, which describes building blocks such as a call-handling process.
Never use "building block" and "artifact" interchangeably.

## 5 Abstraction levels (C220 Part 0 §3.7)
Contextual (why), conceptual (what; service models), logical (how; implementation-independent components), physical (with what). They cut across all four domains.

## 6 Principles (C220 Part 0 §3.8)
Principles are enduring rules. Enterprise Principles are overarching; Architecture Principles relate to architecture work and must stay within the bounds of those above them. The architecture should be traceable to principles. Technique detail: adm-techniques.md.

## 7 Interoperability (C220 Part 0 §3.9)
Defined as the ability to share information and services. Revealed in Phase A scenarios, defined in business terms in B, detailed for information in C-Data, for applications in C-Application, for mechanisms in D, solved with real products in E, and implemented in F. Useful categories: operational/business, information, technical; also presentation, information, application and technical integration.

## 8 Enterprise Continuum and Architecture Repository (C220 Part 0 §3.10)
- Enterprise Continuum: classification of assets from generic Foundation Architectures to Organization-Specific Architectures; comprises the Architecture Continuum and the Solutions Continuum.
- Architecture Repository components: Architecture Metamodel, Architecture Capability, Architecture Landscape, Standards Library, Reference Library, Governance Repository, Architecture Requirements Repository, Solutions Landscape.
- Landscape levels vs partitions: levels divide the landscape by granularity; partitions divide architecture to ease development and management; they are different (C220 Part 0 §4.16, §4.18).

## 9 Content Framework and Enterprise Metamodel (C220 Part 0 §3.11)
- Content Framework: categorisation scheme for building blocks and artifacts; aligned to ADM phases (principles/vision/motivation/requirements; business; information systems; technology; realisation/transformation; change management). Choosing one matters more than which one.
- Enterprise Metamodel: the entity types and relationships to capture, supporting consistency, completeness, traceability. The standard does not constrain artifact selection or notation (ArchiMate, BPMN, UML etc. may be used).
Detail: content-framework.md.

## 10 Architecture Capability (C220 Part 0 §3.12–3.13)
An EA practice should run like an operational unit, adding to the ADM capabilities such as financial, performance, service, risk and opportunity, resource, communications and stakeholder, quality, supplier, configuration and environment management; governance is central. Detail: capability-and-governance.md.

## 11 Frameworks, styles, views, agility, risk
- Other frameworks: TOGAF's content may be replaced or extended by another framework's deliverables; tailoring integrates with ITIL, COBIT, CMMI, PRINCE2 etc. (C220 Part 0 §3.14).
- Styles: handled by adjusting models, viewpoints and tools, not by restructuring the framework; may send you back to the Preliminary Phase (C220 Part 0 §3.15).
- Views and viewpoints: views tailor information to stakeholder concerns (C220 Part 0 §3.16).
- Agility: partitions, levels and iteration support responsiveness; broader than Agile software development (C220 Part 0 §3.17).
- Risk: initial vs residual risk; process = classify, identify, assess, mitigate and re-assess, monitor; governance accepts risk (C220 Part 0 §3.18).

## 12 Exact terminology (C220 Part 0 §4)
| Term | Meaning to use |
|---|---|
| Business Capability | A particular ability a business may possess or exchange to achieve a specific purpose |
| Capability | General ability of an organisation, person or system |
| Value Stream | End-to-end collection of activities creating an overall result for a customer, stakeholder or end user |
| Business Function | Collection of behaviour grouped by chosen criteria, aligned to an organisation |
| Business Service | Encapsulates a unique element of business behaviour |
| Capability Architecture / Capability Increment | Architecture of abilities; a discrete portion delivering specific value |
| Baseline | A formally agreed specification changed only through formal change control (not simply "as-is") |
| Gap | Statement of difference between two states (baseline vs target) |
| Roadmap | Abstracted plan for change across disciplines over years |
| Transition Architecture | One architectural state at a significant point in time between baseline and target |
| Work Package | Set of actions for one or more business objectives; part of, or a whole, project or programme |
| Segment / Strategic Architecture | Detailed description of an area for programme/portfolio use / summary executive view for direction setting |
| Architecture Landscape | Architectural representation of assets in use or planned at points in time |
