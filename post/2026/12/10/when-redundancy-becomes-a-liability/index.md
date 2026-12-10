---
layout: post
title: "When Redundancy Becomes a Liability"
seoTitle: "When Redundancy and Failover Cause Cascading Failures"
date: "2026-12-10"
updated: "2026-12-10"
slug: "when-redundancy-becomes-a-liability"
author: "Jim Scott"
published: false
featured: false
permalink: "/post/2026/12/10/when-redundancy-becomes-a-liability"
description: "Evaluate whether redundancy, failover and traffic redistribution protect healthy infrastructure or amplify outages, and learn how to verify resilience."
tags:
  - Software Engineering
  - Software Architecture
  - Engineering Leadership
  - Reliability
  - Resilience
  - Risk Management
series: "If We Knew Then What We Know Now"
seriesOrder: 4
seriesRole: use-case
sourceArticle: "/post/2026/11/13/learning-from-outages-protecting-services-and-customers"
---

“We have redundant infrastructure. If one system fails, another automatically takes over.”

That sounds reassuring. It may even be supported by successful disaster recovery exercises.

But what if the surviving infrastructure cannot handle the additional workload? What if it contains the same underlying defect? What if redirecting traffic compromises services that were previously unaffected?

Could the mechanisms we rely on to protect our systems actually make an outage worse?

## When redundancy contributed to a global outage

On November 12, 2026, a Microsoft 365 outage disrupted Outlook, Exchange Online and capabilities across several other Microsoft services.

According to the [November 20 Microsoft post-incident report](https://www.365fanatic.com/wp-content/uploads/2026/11/postincidentreport-mo1550821.pdf), available through a third-party host, several conditions converged:

- A previously undetected Windows contention defect specific to the affected gateway configuration.
- Reduced gateway capacity during routine deployment.
- Teams traffic redirected to infrastructure also supporting Exchange Online.
- Increasing demand as North America approached peak usage.

A regional Teams routing issue prompted a global gateway selection change. Later, as gateway servers became unresponsive, traffic management shifted demand within regions and then across regions to infrastructure also susceptible to the defect.

Microsoft indicated that the combined operating conditions would ordinarily have been manageable without the underlying defect.

![Conceptual sequence from the regional Teams routing issue and reduced gateway capacity through global gateway redirection, shared demand, latent defect, and regional redistribution.](images/incident-progression.svg)

*Figure 1. Reported incident progression, not a reconstruction of Microsoft's physical architecture. Gateway failover and subsequent regional redistribution are distinct mechanisms; impaired access does not establish backend failure.*

My earlier article, [Learning from Outages: Protecting Services and Customers](/post/2026/11/13/learning-from-outages-protecting-services-and-customers), examines how we can protect customers during service failures.

Here, as part of the *If We Knew Then What We Know Now* series, let's examine a different question:

**Under what conditions could our own redundancy mechanisms contribute to a failure rather than contain it?**

## Redundancy is not the same as resilience

Redundancy provides alternative resources. Failover enables workloads to move between those resources. Resilience is our ability to withstand disruption and continue or recover essential business operations.

These capabilities are related, but one does not guarantee another.

| What we say | What we need to establish |
|---|---|
| We have redundant servers. | Can surviving servers handle the displaced workload? |
| We operate in multiple regions. | Can a failure propagate between regions? |
| We have automatic failover. | Does failover consider the destination's available capacity? |
| We have different infrastructure platforms. | Can they support the same workloads and dependencies? |
| We regularly test failover. | Do those tests represent realistic operating conditions? |
| We have automatic recovery. | Can recovered infrastructure safely resume processing? |

Let's examine five illustrative scenarios, not reconstructions of the Microsoft incident. Capacity numbers represent assumed safe sustained throughput under comparable workloads, not measured results.

## 1. When surviving infrastructure cannot absorb the workload

Imagine an application operating across two data centers. Each can sustainably process 100 requests per second while meeting its service objectives.

Under normal conditions, each processes 70 requests per second.

When one data center becomes unavailable, automatic failover directs all 140 requests per second to the remaining location.

![Two sites each process 70 requests per second; after one fails, the survivor receives 140 against a safe capacity of 100.](images/surviving-capacity.svg)

*Figure 2. Failover offers 40 requests per second more than surviving safe capacity.*

Our total installed capacity was sufficient. Our surviving capacity is not.

Without appropriate controls, latency may increase, requests may accumulate, retries may multiply, and the remaining infrastructure may become unavailable.

The original failure affected one data center. Our response potentially affects every customer.

### Evaluate our exposure

- How much usable capacity remains when infrastructure is unavailable?
- Do maintenance activities reduce our ability to tolerate another failure?
- Does failover account for peak demand and differences in workload cost?
- Are we relying on infrastructure that must be provisioned after the failure occurs?

### Consider improvements

Additional reserve capacity, capacity-aware routing, admission control, workload prioritization and graceful degradation may reduce exposure.

[AWS's guidance on static stability](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_withstand_component_failures_static_stability.html) explains the benefits of having necessary resources available before a failure occurs.

Additional capacity has a cost. The appropriate investment depends on the business operations we need to preserve.

## 2. When redundant infrastructure shares the same vulnerability

Imagine two separate data centers running the same application, operating system and configuration.

Both contain an undiscovered concurrency defect that becomes apparent only under particular load conditions.

One data center encounters the defect. Traffic moves to the second, creating conditions that expose the same vulnerability.

![Two separate sites share a release and a latent defect that can emerge under peak load and failover demand.](images/common-vulnerability.svg)

*Figure 3. Separate infrastructure can share a failure condition.*

We have infrastructure redundancy, but not independence from this failure mode.

The Microsoft incident illustrates why this distinction matters. A change introduced months earlier remained undetected through deployment and normal operations. The report describes the need for representative peak-load testing on newer, higher-core hardware.

### Evaluate our exposure

- Which software, configurations and dependencies are shared across redundant environments?
- Could increased demand expose the same defect in multiple locations?
- Does our testing represent current production hardware and concurrency?
- Can we identify and reverse changes introduced months earlier?

### Consider improvements

Production-representative testing, configuration and deployment traceability, independent failure domains and controlled release strategies may reduce particular risks.

Using different implementations may provide additional independence, but it also introduces cost and operational complexity.

We should establish which shared vulnerabilities matter before introducing architectural diversity.

## 3. When one workload compromises another

Consider an organization operating two applications through a shared API gateway.

One supports reporting. The other processes customer transactions.

Under normal conditions, both operate within acceptable limits.

During a reporting service disruption, additional traffic and retries consume shared gateway resources. Customer transactions begin experiencing delays and failures even though the transaction application itself is functioning correctly.

![Reporting and transaction workloads share a gateway; a reporting surge raises combined demand from 80 to 150 units per second against capacity of 100.](images/shared-workloads.svg)

*Figure 4. Separate applications may compete for the same critical resources.*

Our applications are separate. Their ability to operate is not.

### Evaluate our exposure

- Which critical and noncritical workloads share infrastructure?
- Can one application exhaust resources another requires?
- Are resource limits enforced at the actual bottleneck?
- Can essential operations continue when optional workloads are impaired?

### Consider improvements

Workload-specific resource pools, concurrency limits, capacity reservations and fair scheduling may provide meaningful protection.

The [Bulkhead pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) provides an established approach to isolating resources so that one failure does not unnecessarily compromise unrelated functionality.

The objective is not to eliminate all shared infrastructure. It is to ensure that sharing infrastructure does not create unacceptable shared risk.

## 4. When a regional failure becomes a global failure

Imagine a service operating in three regions.

One region encounters a problem. Its traffic is redistributed across the other two. Both receive more demand than they can safely process.

![Three regions normally handle 60 requests per second each; after one fails, both survivors receive 90 against safe capacity of 80.](images/regional-cascade.svg)

*Figure 5. Regional redistribution can threaten previously healthy regions.*

As infrastructure becomes unhealthy, automated traffic management continues moving requests between surviving resources.

Each individual routing decision may appear reasonable. Collectively, those decisions can make the situation worse.

[Google's SRE guidance on cascading failures](https://sre.google/sre-book/addressing-cascading-failures/) describes how these feedback mechanisms can expand the scope of an outage.

### Evaluate our exposure

- Can traffic from one impaired region compromise other regions?
- Does routing distinguish between resource availability and usable processing capacity?
- Can we limit or suspend automatic redistribution?
- Can a regional fault trigger a global configuration or routing change?
- Have we defined when preserving unaffected customers takes priority over redirecting additional traffic?

### Consider improvements

Region-scoped failover, smaller fault domains, bounded traffic redistribution and capacity-aware admission can help protect unaffected infrastructure. [AWS's fault isolation guidance](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html) provides a starting point.

Sometimes the appropriate response is to accept a localized service disruption rather than expose every customer to the same failure.

## 5. When redundancy works in only one direction

Imagine two gateway platforms.

The first supports Application A. The second supports both Application A and Application B.

When the first platform fails, Application A can move to the second, if sufficient capacity remains.

But what happens when the second platform fails?

Application B may have no equivalent alternative.

![Platform A supports only Application A, while Platform B supports both applications; the two failover directions have different outcomes.](images/asymmetric-failover.svg)

*Figure 6. An alternate platform may not support every workload at the required capability or scale.*

Even when an architecture is described as redundant, its capabilities may differ depending on which component fails and which business operations need to continue.

### Evaluate our exposure

- Can every critical workload fail over in each required direction?
- Are security, connectivity and functional capabilities equivalent?
- Can alternate infrastructure support realistic demand?
- Are there workloads that have only partial redundancy?
- Have business owners accepted those limitations?

### Consider improvements

Document failover capabilities by workload rather than by infrastructure component.

Where equivalent failover is impractical, establish acceptable degraded operation, recovery objectives and alternative business processes.

A limitation that is understood and deliberately accepted is different from one that remains undiscovered until an outage.

## What conditions are missing from our tests?

We often verify resilience by introducing one failure at a time.

We stop a server, disconnect a network connection or simulate the loss of a data center.

These tests are valuable, but they may not establish how the system behaves when multiple conditions occur together.

| Test scenario | Additional conditions to consider |
|---|---|
| Server failure | Peak demand and reduced capacity during maintenance |
| Regional failure | Limited destination capacity and impaired dependencies |
| Application failover | Shared infrastructure and competing workloads |
| Recovery | Accumulated requests and simultaneous client reconnections |
| Load testing | Current hardware, realistic traffic and concurrency |

Begin with the combinations most relevant to your architecture and business risks.

There is no practical way to test every possible combination of failures. We can, however, identify important assumptions and deliberately challenge them.

## Demonstrating that redundancy works

Imagine that our business requires customer transactions to remain available during the loss of one data center, even if reporting functionality must temporarily be restricted.

What evidence would demonstrate that our architecture meets that requirement?

| Area | Evidence to obtain |
|---|---|
| Surviving capacity | Essential workloads remain within agreed performance objectives. |
| Workload isolation | Optional workloads cannot exhaust resources reserved for critical operations. |
| Failure containment | Unaffected locations continue operating within agreed limits. |
| Traffic management | Redirected demand remains within demonstrated safe capacity. |
| Recovery | Restored infrastructure resumes processing without becoming overwhelmed. |
| Data integrity | Previously accepted transactions are reconciled without loss or unintended duplication. |

Define measurable acceptance criteria before conducting tests. Use representative environments, realistic workloads, appropriate authorization and explicit safety limits. [Microsoft's reliability testing guidance](https://learn.microsoft.com/en-us/azure/well-architected/reliability/reliability-test) provides a starting point.

The existence of a failover mechanism is not evidence that it meets our business requirements.

## Evaluate before investing

Not every organization needs geographically distributed infrastructure, dedicated workload pools or multiple technology platforms.

Redundancy introduces its own costs, dependencies and operational responsibilities.

Start with one critical business capability. Identify how it operates normally, where its workload moves during a failure, what resources remain available and which other business capabilities could be affected.

Evaluate existing safeguards and the evidence supporting them. Determine whether the remaining exposure is acceptable or whether improvements are warranted.

If the architecture is managed by another team or an external provider, work with those responsible for it to understand and verify the capabilities on which you depend.

The objective is not to create the most redundant architecture possible.

It is to create an architecture whose behavior during failure we understand, whose risks we have evaluated, and whose safeguards we have demonstrated.

**The next time someone tells us that a system has redundancy, perhaps our next question should be: What happens to the rest of the system when that redundancy is needed most?**

## Sources and References

- [Microsoft 365 Post-Incident Report — EX1550543 / MO1550821](https://www.365fanatic.com/wp-content/uploads/2026/11/postincidentreport-mo1550821.pdf), November 20, 2026, third-party hosted copy. Later December 7 and 9 report notices have been identified, but the report versions have not been obtained for comparison.
- [Google SRE — Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/).
- [AWS Well-Architected — Static Stability](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_withstand_component_failures_static_stability.html).
- [AWS Fault Isolation Boundaries](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html).
- [Microsoft Azure Architecture Center — Bulkhead Pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead).
- [Microsoft Azure Well-Architected — Reliability Testing](https://learn.microsoft.com/en-us/azure/well-architected/reliability/reliability-test).
