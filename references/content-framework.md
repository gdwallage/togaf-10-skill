# Content framework, metamodel, artifacts, building blocks, continuum, repository (distilled; cite as C220 Part 4)

Contents: 1 Content Framework and ADM · 2 Metamodel · 3 Building blocks, catalogs, matrices, diagrams · 4 Views and viewpoints · 5 Artifacts by ADM phase · 6 Building block specification · 7 Enterprise Continuum · 8 Architecture Repository

## 1 Content Framework and the ADM (C220 Part 4 §1.2–1.3)
- The Content Framework structures the Architecture Description, work products and models. The ADM says what to do; the Content Framework says what the architecture should look like when done (§1.3).
- Aims: detailed model of work products, consistent ADM outputs, a checklist of possible outputs, fewer gaps, mandated terminology (§1.2.4). Choose a content framework (TOGAF, Zachman, DoDAF, NAF...) and adapt it; choosing one matters more than which.
- Organised by ADM phase groups: principles/vision/motivation/requirements; business; information systems; technology; realisation/transformation; change management (§1.2.4).

## 2 Enterprise Metamodel (C220 Part 4 §2)
- A starter set of entity types and relationships to adapt into an Organization-Specific Metamodel in the Preliminary Phase; drop irrelevant entities, add new ones (§2.2). Supports consistency, completeness and traceability (§2.2.1).
- Entities named in the standard include: Actor, Application Service, Assumption, Business Capability, Business Information, Business Service, Capability, Constraint, Contract, Control, Course of Action, Data Entity, Driver, Event, Function, Gap, Goal, Location, Logical/Physical Application, Data and Technology components, Measure, Objective, Organization Unit, Principle, Process, Product, Requirement, Role, Service Quality, Technology Service, Value Stream, Work Package (Table 2-1; not an exhaustive reprint).
- Capability relationships worth knowing: a Business Capability uses Business Information, is influenced by Courses of Action, is delivered by Functions, is used by Organization Units, is operationalised by Processes, and enables Value Streams (§2.6).

## 3 Building blocks, catalogs, matrices, diagrams (C220 Part 4 §3.6.1)
- Building blocks are metamodel entities carrying metadata. Catalogs list building blocks of a type for reference or governance. Matrices show relationships (list-like, e.g. CRUD). Diagrams are graphical renderings; the same diagram can be produced several times in styles suited to different stakeholders.
- Most stakeholders do not need the metamodel; give them targeted catalogs, matrices and diagrams. Ad hoc queries of a tool-backed repository can generate these.

## 4 Views and viewpoints (C220 Part 4 §3)
Viewpoints define the perspective and conventions; views are what stakeholders see, created to address their concerns. Create views by choosing from a viewpoint library or defining new ones (§3.2). The standard stresses a common language and interoperable tools (§3.4.3). Use C220 Part 2 §3 (see adm-techniques.md) to decide which stakeholders need which views.

## 5 Artifacts by ADM phase (C220 Part 4 §3.6.2–3.6.10)
Recommended, not mandatory; select per tailored framework.
- **Preliminary**: Principles catalog.
- **A Vision**: Stakeholder catalog; Value Chain diagram; Solution Concept diagram; Business Model diagram; Business Capability map; Value Stream map. (Stakeholder catalog uses informal methods and no metamodel entities, partly because stakeholder data is sensitive.)
- **B Business**: catalogs: Organization/Actor; Driver/Goal/Objective; Role; Business Service/Function; Location; Process/Event/Control/Product; Contract/Measure; Business Capabilities; Value Stream; Value Stream Stages; Business Glossary. Matrices: Business Interaction; Actor/Role; Value Stream/Capability; Strategy/Capability; Capability/Organization. Diagrams: Business Footprint; Business Service/Information; Functional Decomposition; Product Lifecycle; Goal/Objective/Business Service; Business Use-Case; Organization Decomposition; Process Flow; Business Event; Business Capability map; Value Stream map; Organization map; Information map.
- **C Data**: catalog Data Entity/Data Component; matrices Data Entity/Business Function, Application/Data; diagrams Conceptual Data, Logical Data, Data Dissemination, Data Security, Data Migration, Data Lifecycle.
- **C Application**: catalogs Application Portfolio, Interface; matrices Application/Organization, Role/Application, Application/Function, Application Interaction; diagrams Application Communication, Application and User Location, Application Use-Case, Enterprise Manageability, Process/Application Realization, Software Engineering, Application Migration, Software Distribution.
- **D Technology**: catalogs Technology Standards, Technology Portfolio; matrix Application/Technology; diagrams Environments and Locations, Platform Decomposition, Processing, Networked Computing/Hardware, Network and Communications.
- **E**: Project Context diagram; Benefits diagram; Implementation Factor catalog; Consolidated Gaps, Solutions, and Dependencies matrix; Architecture Definition Increments table.
- **F**: Transition Architecture State Evolution table; Business Value and Risk matrix.
- **Requirements Management**: Requirements catalog.
Definitions to quote exactly: Business Capability map = diagram of capabilities an enterprise needs, with sub-capabilities; Value Stream map = end-to-end value-adding activities for a customer/stakeholder; Organization map = relationships between primary entities, partners and stakeholders; Information map = information concepts and relationships, reflecting business vocabulary (§3.6.3, §3.6.4.26–29). The Value Stream map and Value Stream Stages catalog include the entities Business Capability and Value Stream.

## 6 Building block specification (C220 Part 4 §5)
- Generic traits: a package of functionality with a defined boundary, typed per the metamodel, ideally reusable, replaceable and well specified; boundary loosely coupled to implementation; interfaces published and reasonably stable; level of detail follows the architecture's objectives (§5.2.2).
- ABBs capture architecture requirements and guide SBB development; minimum specification: fundamental functionality and attributes (incl. security and manageability), interfaces, interoperability, dependent building blocks, mapping to business entities and policies (§5.2.3).
- SBBs are product- or vendor-aware, define implementation, fulfil business requirements; minimum specification: specific functionality, implemented interfaces, required SBBs, mapping to IT topology and operational policies, shared attributes (security, manageability, localisability, scalability), performance and configurability, design drivers and constraints, relationships to ABBs (§5.2.4).
- Design guidance: include only building blocks relevant to the problem; classify as reuse, develop or buy; use desired integration level to bind functions (legacy can be one large block) (§5.3.1). Definition grows mostly across Phases A–D, evolving ABBs into SBBs iteratively (§5.3.2). Selection approach: G248.

## 7 Enterprise Continuum (C220 Part 4 §6)
- Two parts: Architecture Continuum and Solutions Continuum, each running Foundation → Common Systems → Industry → Organization-Specific (§6.4). Used to find and reuse assets and place work between generic and specific (§6.2, §6.5).
- Levels of the landscape (Strategic, Segment, Capability) divide the landscape; the Continuum divides each level by abstraction (C220 Part 3 §3.2).

## 8 Architecture Repository (C220 Part 4 §7)
- Components: Architecture Metamodel, Architecture Capability, Architecture Landscape (strategic, segment, capability), Reference Library, Standards Library, Governance Repository, Architecture Requirements Repository, Solutions Landscape (§7.1–7.7). The wider Enterprise Repository holds development, operating-environment and configuration stores (§7.8).
- Standards Library: three classes (legal/regulatory, industry, organizational); lifecycle stages proposed → provisional → standard → phasing-out → retired; review periodically and assess landscape impact of status changes (§7.4.2–7.4.3).
- Governance Repository: decision log, compliance assessments, capability assessments, calendar, project portfolio, performance measurement (§7.5.2).
- Requirements Repository: strategic, segment and capability requirements; met requirements are archived for audit (§7.6.2).
