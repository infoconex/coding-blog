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
image: /post/2026/12/10/when-redundancy-becomes-a-liability/images/when-redundancy-becomes-a-liability-banner.webp
---

![Illustration of engineers monitoring an escalating outage as failover redirects traffic from a failed gateway cluster to an overloaded redundant cluster.](images/when-redundancy-becomes-a-liability-banner.webp)

“We have redundant infrastructure. If one system fails, another automatically takes over.”

That sounds reassuring.

But what if the surviving infrastructure cannot handle the additional workload? What if it contains the same underlying defect? What if redirecting traffic compromises services that were previously unaffected?

**Could the mechanisms we rely on to protect our systems actually make an outage worse?**

## When redundancy contributed to a global outage

On November 12, 2026, a Microsoft 365 outage disrupted Outlook, Exchange Online and capabilities across several other Microsoft services.

According to Microsoft's [November 20 post-incident report](https://www.365fanatic.com/wp-content/uploads/2026/11/postincidentreport-mo1550821.pdf), several conditions converged:

- Reduced gateway capacity during routine deployment.
- A regional Teams routing issue that triggered worldwide redirection of Teams traffic to gateways also supporting Exchange Online.
- Increasing demand as North America approached peak usage.
- A previously undetected Windows contention defect specific to the affected gateway configuration.

As gateway servers became unresponsive, automated traffic management redistributed demand to surviving infrastructure, first within regions and eventually across regions.

Microsoft indicated that the combined operating conditions would ordinarily have been manageable without the underlying defect.

![Conceptual sequence from the regional Teams routing issue and reduced gateway capacity through global gateway redirection, shared demand, latent defect, and regional redistribution.](images/incident-progression.svg)

*Figure 1. Conceptual illustration of the reported incident progression. Global gateway failover and subsequent regional traffic redistribution are distinct mechanisms.*

My earlier article, [Learning from Outages: Protecting Services and Customers](/post/2026/11/13/learning-from-outages-protecting-services-and-customers), explores how we can protect customers during service failures.

Here, let's examine a different question: **How do we know our redundancy mechanisms will contain a failure rather than amplify it?**

## Five ways redundancy can become a liability

Redundancy provides alternative resources. Resilience is our ability to withstand disruption and continue or recover essential business operations.

Redundancy can amplify an outage when failover sends more work to surviving resources than they can safely handle, or exposes them to the same failure condition.

Consider these five illustrative scenarios. They are not reconstructions of Microsoft's architecture.

### 1. Insufficient surviving capacity

Imagine two data centers, each capable of sustainably processing 100 requests per second. Under normal conditions, each processes 70.

When one becomes unavailable, automatic failover directs all 140 requests per second to the remaining location.

![Failover exceeds surviving infrastructure capacity: one site receives 140 requests per second against safe capacity of 100.](images/surviving-capacity.svg)

*Figure 2. Available capacity falls below demand.*

Latency can increase, requests can accumulate, and retries may introduce additional demand.

**Our total installed capacity was sufficient. Our surviving capacity is not.**

Additional reserve capacity, capacity-aware routing and admission controls can help prevent the original failure from overwhelming the remaining infrastructure.

### 2. Shared underlying defects

Imagine two geographically separate data centers running the same software and configuration.

Both contain an undiscovered concurrency defect. When one encounters the defect, failover introduces additional demand to the other, potentially exposing the same vulnerability.

![Redundant infrastructure shares a common defect that can emerge under peak load and failover demand.](images/common-vulnerability.svg)

*Figure 3. Separate infrastructure can share the same failure condition.*

This is particularly relevant to the Microsoft outage, where a change introduced months earlier contributed to the failure under particular operating conditions.

Production-representative testing and understanding shared dependencies can help identify risks that infrastructure redundancy alone cannot address.

### 3. Competing workloads

Imagine a reporting application and a customer transaction application using the same API gateway.

A surge in reporting traffic consumes shared resources, causing customer transactions to experience delays even though the transaction application itself is functioning correctly.

![Independent applications compete for shared gateway capacity, with combined demand increasing from 80 to 150 units per second against capacity of 100.](images/shared-workloads.svg)

*Figure 4. One workload can compromise another.*

**Our applications are separate. Their ability to operate is not.**

Resource isolation, capacity reservations and workload prioritization can help protect critical business operations.

### 4. Regional cascading failures

Imagine three regions operating within their individual capacity limits.

One region fails. Its workload is redistributed to the remaining two, pushing both beyond their sustainable capacity.

![Regional traffic redistribution overloads surviving regions, each receiving 90 requests per second against safe capacity of 80.](images/regional-cascade.svg)

*Figure 5. Regional failover can expand the scope of a failure.*

Each routing decision may appear reasonable. Collectively, those decisions can compromise the entire system.

Region-scoped failover, smaller failure domains and bounded traffic redistribution can help contain the impact. [Google's SRE guidance on cascading failures](https://sre.google/sre-book/addressing-cascading-failures/) explains this feedback effect.

**Sometimes accepting a localized disruption is preferable to exposing every customer to it.**

### 5. Asymmetric failover

Imagine two gateway platforms. One supports Application A, while the other supports both Application A and Application B.

Application A can move between platforms, subject to available capacity. Application B cannot.

![Gateway platforms provide unequal failover capabilities: one supports only Application A while the other supports both applications.](images/asymmetric-failover.svg)

*Figure 6. Redundancy capabilities can differ by workload.*

An architecture described as redundant may provide very different levels of protection depending on which component fails.

**Failover capabilities should be evaluated by business operation, not simply by infrastructure component.**

## Evaluating our own exposure

We do not need to experience a major outage to determine whether similar risks exist in our environments.

Start by selecting a critical business capability and identifying the infrastructure, software and external services it depends on.

| Area | Questions to investigate |
|---|---|
| Capacity | Can surviving infrastructure handle peak demand during a failure or maintenance? |
| Shared vulnerabilities | Which defects, configurations or dependencies could affect multiple environments? |
| Workload isolation | Can less critical workloads exhaust resources needed by essential operations? |
| Failure containment | Can automated failover expand a localized disruption? |
| Failover capabilities | Which business operations cannot move to alternate infrastructure? |
| Recovery | Can restored infrastructure safely absorb waiting demand? |

Established practices can help address these risks, including [static stability](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_withstand_component_failures_static_stability.html), the [Bulkhead pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) and [fault isolation boundaries](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html).

Not every system requires additional infrastructure or architectural changes. Evaluate existing safeguards against business requirements, operational constraints, cost and available evidence before deciding whether improvements are warranted.

## Are we testing the right conditions?

A successful failover test demonstrates how a system behaves under the conditions tested.

But what happens when those conditions change?

Consider testing failover while:

- Demand is approaching its expected peak.
- Infrastructure is unavailable for maintenance.
- Multiple workloads compete for shared resources.
- Current production hardware and software configurations are represented.
- Recovered infrastructure must absorb accumulated demand.

Define what success means before conducting these tests.

For example, a business might require customer transactions to remain within agreed performance objectives during the loss of a data center, even if reporting functionality must temporarily be restricted.

Verification should demonstrate whether critical operations remain available, failures stay within acceptable boundaries, and previously accepted transactions are not lost or unintentionally duplicated.

Begin with controlled tests in representative nonproduction environments, using appropriate safeguards and explicit stopping conditions. [Microsoft's reliability testing guidance](https://learn.microsoft.com/en-us/azure/well-architected/reliability/reliability-test) offers a starting point.

## Redundancy is not the objective

We cannot anticipate every combination of failures. We can, however, challenge the assumptions behind the mechanisms we rely on.

Choose one critical system. Examine where its workload goes when something fails, what resources remain available, and which other business operations could be affected.

Determine whether the existing safeguards are sufficient and what evidence supports that conclusion.

**The next time someone tells us a system has redundancy, ask what happens to the rest of the system when that redundancy is needed most.**

## Sources and References

- [Microsoft 365 Post-Incident Report — EX1550543 / MO1550821](https://www.365fanatic.com/wp-content/uploads/2026/11/postincidentreport-mo1550821.pdf), November 20, 2026, third-party hosted copy. Later report publication notices dated December 7 and 9 have been identified, but those versions have not been available for comparison.
- [Google SRE — Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/).
- [AWS Well-Architected — Static Stability](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_withstand_component_failures_static_stability.html).
- [AWS Fault Isolation Boundaries](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html).
- [Microsoft Azure Architecture Center — Bulkhead Pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead).
- [Microsoft Azure Well-Architected — Reliability Testing](https://learn.microsoft.com/en-us/azure/well-architected/reliability/reliability-test).
