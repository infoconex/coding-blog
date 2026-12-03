---
layout: post
title: "If We Knew Then What We Know Now: Learning from Real-World Failures"
seoTitle: "If We Knew Then What We Know Now: Learning from Failures"
date: "2026-12-02"
updated: "2026-12-02"
slug: "if-we-knew-then-what-we-know-now"
author: "Jim Scott"
published: true
featured: false
permalink: "/post/2026/12/02/if-we-knew-then-what-we-know-now"
description: "Learn from real-world technology failures, evaluate risks across teams and systems, determine which improvements are warranted, and verify safeguards."
tags:
  - Software Engineering
  - Engineering Leadership
  - Risk Management
  - Reliability
  - Incident Response
series: "If We Knew Then What We Know Now"
seriesOrder: 1
seriesRole: introduction
image: /post/2026/12/02/if-we-knew-then-what-we-know-now/images/if-we-knew-then-what-we-know-now-banner.jpg
---

![Illustration of a crystal ball revealing a major service outage in a busy incident response center, symbolizing lessons learned from real-world failures](images/if-we-knew-then-what-we-know-now-banner.jpg)

*Learn from incidents elsewhere before similar failures affect us.*

When a security breach, software defect, infrastructure outage, or operational failure makes headlines, we often find ourselves asking familiar questions.

How did this happen? Could it have been prevented? What should have been done differently?

But perhaps the most valuable question is:

**Could something similar happen to us?**

Understanding what went wrong elsewhere is only the beginning. The greater opportunity is to evaluate our own exposure, determine whether improvements are warranted, and establish whether the safeguards we rely on are effective.

That is the purpose of this series, **If We Knew Then What We Know Now**.

## Learning Without Experiencing the Failure

Organizations make decisions based on the information, resources, priorities, and constraints that exist at the time. As technology, threats, and organizations evolve, the assumptions behind those decisions may no longer hold.

Real-world incidents provide opportunities to revisit those assumptions.

A compromised software package might prompt us to evaluate our dependency management practices. A cloud provider outage might expose assumptions about service availability. A failed deployment might raise questions about change management and recovery procedures.

We do not need to use the same technology, operate in the same industry, or have the same organizational structure to benefit from these experiences.

The lessons may be transferable, even when the appropriate solutions are not.

## Moving Beyond Incident Reporting

News coverage helps us understand what happened. Technical investigations examine how it happened. Postmortems can identify contributing factors and corrective actions within the affected organization.

This series builds on those activities by using real-world incidents as a starting point for evaluating our own environments and practices.

We will use publicly available information, recognizing that incident details may be incomplete, disputed, or evolving. We will distinguish established facts from reported findings, assumptions, and unanswered questions.

We will also recognize that information available after an incident may not have been available to those making decisions beforehand. A proposed safeguard should not be presented as something that would have prevented a historical incident without supporting evidence.

Our objective is not to assign blame or conduct independent investigations into other organizations. It is to ask better questions about our own exposure and make informed decisions about what, if anything, we should do differently.

## Looking Beyond What We Directly Control

Delivering and operating reliable, secure software involves an ecosystem of technologies, services, processes, and people.

That ecosystem includes:

- **Software and architecture:** Applications, dependencies, integrations, and architectural decisions.
- **Infrastructure:** Networking, hosting, computing platforms, databases, and storage.
- **Processes and governance:** Policies, approvals, quality assurance, and change management.
- **Deployment and operations:** Build and release pipelines, configuration, monitoring, maintenance, and recovery.
- **Organizational responsibilities:** Ownership, accountability, communication, and team handoffs.
- **External services:** Vendors, managed services, and third-party platforms.

Software may function exactly as designed and still become unavailable, insecure, or unusable because of a failure elsewhere in this ecosystem.

Development teams rely on infrastructure and deployment teams. Infrastructure teams rely on application owners to communicate resource and recovery requirements. Security and operations teams depend on accurate information, effective controls, and cooperation across organizational boundaries.

An incident may reveal a weakness in the technology itself, the processes surrounding it, or the way responsibilities are shared between teams.

Understanding our exposure does not necessarily mean we own the affected systems or have the authority to implement improvements. We may need to clarify responsibilities, communicate risks, request evidence, collaborate with other teams, or escalate decisions to those with the appropriate authority.

**Not owning a dependency does not eliminate the need to understand the risks associated with relying on it.**

## Turning Lessons into Action

Six steps will guide our analysis, with the depth and emphasis adapted to each incident and the available evidence.

### 1. Understand the incident

Examine what happened, what the available evidence establishes, and what remains unknown.

### 2. Identify relevant risks

Identify the conditions, dependencies, decisions, or practices that could allow comparable failures or consequences to occur elsewhere.

Consider what contributed to the incident as well as what influenced its impact.

### 3. Evaluate our exposure

Determine where comparable risks might exist within our own environments and practices.

Consider potential business and operational consequences, existing safeguards, assumptions, dependencies, and remaining uncertainties.

### 4. Determine whether improvements are warranted

Explore opportunities to prevent similar failures, detect them earlier, contain their impact, improve our response, or support recovery.

Evaluate potential improvements against existing safeguards, business impact, effectiveness, cost, complexity, and operational constraints.

Retaining existing safeguards, gathering additional evidence, or deferring lower-priority improvements may be appropriate outcomes.

### 5. Determine how to implement improvements

Where improvements are warranted, examine practical approaches for introducing them.

Identify responsible parties, necessary collaboration, implementation constraints, and dependencies.

Improvements may involve technical changes, revised processes, clearer responsibilities, or working with service providers.

### 6. Verify effectiveness

Identify what evidence would provide confidence that existing safeguards perform as intended and how proposed improvements could be evaluated once implemented.

Distinguish planned verification from demonstrated results. Where direct verification is not possible, identify what evidence can reasonably be obtained and what uncertainty remains.

These steps guide our analysis rather than prescribe a rigid sequence. New information or verification results may require us to revisit earlier conclusions.

## Verifying the Safeguards We Rely On

Having a safeguard is not the same as demonstrating that it works.

| Safeguard | What evidence would provide confidence? |
|---|---|
| Dependency approval policy | Tests demonstrate that unapproved dependencies are rejected across relevant installation paths, except where explicitly authorized. |
| Deployment approval process | Tests demonstrate that changes lacking required authorization are blocked across evaluated deployment paths. |
| Disaster recovery plan | Recovery exercises demonstrate whether established recovery time and data-loss objectives can be met. |
| Monitoring and alerting | Relevant failure scenarios generate actionable alerts that reach responsible teams within acceptable timeframes. |
| Infrastructure redundancy | Services continue operating or recover as designed under the failure conditions being evaluated. |
| Incident response procedures | Exercises demonstrate that responsible teams can coordinate, contain, and respond to defined incident scenarios. |

Verification may involve automated tests, configuration validation, controlled failure simulations, recovery exercises, process walkthroughs, or reviews of operational evidence.

For services managed by other teams or external providers, service commitments establish expectations, while test results, audit findings, and operational data can provide evidence of performance.

We may not have sufficient visibility or influence to independently verify every safeguard. In some circumstances, we may need to communicate the remaining risk, consider contingency options, or refer risk acceptance decisions to those with appropriate authority.

Verification provides confidence within the scope and conditions of the evidence obtained. It does not eliminate every uncertainty or guarantee that failures cannot occur.

Verification activities must also be conducted without introducing unacceptable operational or security risks.

## What to Expect from This Series

Articles in this series will help readers identify relevant risks, ask informed questions about their own environments, evaluate potential improvements, and determine what evidence would provide confidence in their safeguards.

Where useful, individual articles may include assessment checklists, technical examples, reference implementations, process examples, or verification procedures.

The format and depth will depend on the incident, the available information, and the lessons that can reasonably be drawn from it.

Other articles published on this blog may examine incidents without following the complete methodology of this series and provide complementary perspectives where relevant.

## Making Experience a Shared Advantage

We cannot predict every failure, but we can challenge our assumptions, strengthen our safeguards, and improve our ability to respond when failures occur.

When we find ourselves asking what another organization might have done differently if it knew then what it knows now, we should also ask what we can do differently today.

**We have an opportunity to learn from what happened. What will we do with that knowledge?**
