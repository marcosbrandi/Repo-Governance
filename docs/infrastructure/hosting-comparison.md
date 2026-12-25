# Shared infrastructure hosting comparison

> **Status: research — no final provider or purchase decision.**  
> **Scope:** shared infrastructure for the active Rockpedia ecosystem: Rockpedia, Auth-Gateway, AI-Gateway, MusicHub and Sentinel.  
> **Last research update:** 2026-12-25.

## Current executive summary — 2026-12-25

This section is the current decision-oriented view. The dated material below remains historical evidence and must not be read as a current quote or a final provider selection.

### Main findings

- **Do not compare all hosting products in one ranking.** A root VPS/cloud VM, shared ASP.NET hosting, managed application platform, CI runner and interactive cloud IDE solve different problems.
- **The previous Contabo price is stale.** Its current public pricing page advertises Cloud VPS 4 at €5.76/month on a 24-month term, not the October 2026 R$34.37 one-month checkout previously recorded. These are different billing bases and must not be conflated.
- **Best current low-cost international leads:** Contabo Cloud VPS 4 for the 8-GB floor; Contabo Cloud VPS 8 and OVHcloud VPS-4 are stronger 24-GB candidates. Hetzner Cloud Cost-Optimized remains a relevant cloud-only comparison, but current availability is unresolved. Do not include Hetzner shared/web hosting.
- **Best current Brazil-located leads:** FTX VPS Pro (8 vCPU/24 GB), Nuvem Virtual BR-05 (6 vCPU/16 GB, hourly cap) and Nuvits São Paulo (6 vCPU/16 GB). For an 8-GB budget test, keep Nuvem BR-04 and FTX VPS Start.
- **SmarterASP.NET has two distinct candidates.** Its Linux VPS V61A is advertised at US$49.95/month (4 cores/8 GB), with storage details still conflicting. Its shared Windows ASP.NET Premium plan is much cheaper at US$7.95/month renewal-equivalent and advertises .NET 11, PostgreSQL 18, unlimited sites, WebSockets and a 3-GB application-pool allocation. The shared plan is promising for an individual low-traffic application, but it is not yet validated for long-lived SSE, always-on workers, or the combined ecosystem workload.
- **SmarterASP.NET semi-dedicated hosting is a higher-resource IIS option, not a VPS.** Its current page shows 3–12 GB isolated application-pool tiers and scheduled tasks on all plans, with 5–10 customers per server. The public semi-dedicated database matrix lists MSSQL/MySQL but not PostgreSQL, while its general PostgreSQL page claims support across hosting plans. That inconsistency, scheduler limits and materially higher pricing need confirmation before it can be considered for our PostgreSQL stack.
- **GitHub Actions and Codespaces are complementary, not VPS substitutes.** Actions is the default for repeatable automated CI; Codespaces is useful for interactive, temporary homologation. Neither provides an always-on shared staging endpoint.
- **Managed PaaS is operationally simpler but substantially more expensive at the resource level needed for this ecosystem.** Render and Fly.io are useful reference points, especially if managed PostgreSQL and reduced server administration become priorities.
- **No production winner can be named yet.** There is no measured combined workload profile, repeatable performance benchmark, complete checkout/renewal quote, or recovery test for the current finalists.

### Current shortlist by role

| Role | Candidates to keep | Why they remain relevant | Main unresolved gate |
|---|---|---|---|
| Low-cost shared Linux VPS | Contabo Cloud VPS 4; OVHcloud VPS-2; netcup VPS 1000 G12.5 | Published 4-vCore/8-GB class configurations at competitive international prices | Checkout term, tax, region, CPU contention, storage and backup details |
| Higher-capacity international VPS | Contabo Cloud VPS 8; OVHcloud VPS-4; Hetzner Cloud CX43 (availability unconfirmed) | 8 vCPU / 16–24 GB RAM class; more headroom for combined services | Current checkout price, region availability, CPU allocation and taxes |
| Brazil-located VPS | FTX VPS Pro; Nuvem Virtual BR-05; Nuvits VPS 16 GB São Paulo | 6–8 vCPU and 16–24 GB RAM class in São Paulo | Total monthly cost, disk capacity, backup, performance and managed scope |
| Higher-cost Linux VPS | SmarterASP.NET V61A | Root access, Docker advertised, multiple regions and 4-core/8-GB baseline | Conflicting storage details; US$49.95 price; renewal and CPU policy |
| Shared ASP.NET application hosting | SmarterASP.NET .NET Premium (W1050) | .NET 11, PostgreSQL 18, unlimited site entries, 3-GB app-pool allocation, WebSockets; US$7.95/month renewal-equivalent | SSE lifetime/idle timeout, worker lifecycle, CPU policy, PostgreSQL database count and aggregate resource limits |
| Semi-dedicated Windows ASP.NET hosting | SmarterASP.NET Semi Basic–Ultimate | 3–12 GB isolated app-pool tiers, multiple pools, scheduled tasks, 5–10 customers/server | PostgreSQL availability/quota conflicts with published database matrix; scheduler semantics, resource guarantees and current checkout price |
| Managed application platform | Render; Fly.io; Railway | Less host administration; managed app/database building blocks | Full-stack monthly bill, regional latency, persistent storage and lock-in |
| Homologation / CI | GitHub Actions; GitHub Codespaces; Oracle Cloud Always Free | Can reduce or eliminate an always-on test VM for intermittent work | Runtime quotas, ARM64 compatibility, reclaim/availability and repeatability |

### Pricing normalization

For foreign-currency illustrations in the current update, use Banco Central do Brasil PTAX selling rates from 2026-12-24: **US$1 = R$5.6779** and **€1 = R$6.0765**. These conversions are reference arithmetic only, not the amount charged by a card or payment processor; they exclude FX spread, IOF, taxes not already included by the provider, and any regional surcharge. Native currency and billing term remain the contractual facts.

### Proposed lowest-complexity deployment topology — benchmark candidate

The most economical architecture to validate first is **one Linux VPS for the entire ecosystem**, rather than one PaaS/database/storage product per application. This is a topology proposal, not a provider selection or production authorization.

Proposed request and service flow:

1. Internet traffic reaches one Caddy reverse proxy, which terminates HTTPS and routes by application hostname.
2. Caddy forwards traffic to independent application Web/API entry points:
   - Rockpedia Web, API and its required worker.
   - Auth-Gateway issuer and administration portal.
   - AI-Gateway Admin, API and its required workers.
   - MusicHub Web and API.
   - Sentinel Web, API and Worker.
3. All application containers connect to one PostgreSQL server through private Docker networking.
4. PostgreSQL contains a separate database and least-privilege role for each application: Rockpedia, Auth-Gateway, AI-Gateway, MusicHub and Sentinel.

#### Operating model

- One Linux VPS runs Docker Engine/Compose, Caddy, PostgreSQL and the application containers. Each repository keeps its own source, image, release lifecycle and Compose deployment; this does not create a monorepo or merge service ownership.
- Each application keeps its own database and least-privilege database role on the shared PostgreSQL server. No application may read or write another application's schema.
- Blazor WebAssembly assets remain static files served by the corresponding Web container. The per-application reverse-proxy path keeps browser API/SSE traffic same-origin; Caddy routes the public hostname to that application's Web/API entry point.
- Background workers run as separate containers only where the project already requires them. Keep each API to one replica initially; this matches the current in-process SSE prototype and avoids introducing distributed coordination before it is needed.
- Persist PostgreSQL data, uploaded files, and ASP.NET Core Data Protection key rings on named host volumes. Back them up off-host and perform a restore test before production.
- Use GitHub Actions hosted runners for build, test and image validation. Publish versioned images to a registry and deploy with Compose only after the relevant project release/approval. Codespaces remains an occasional interactive development/runtime-validation tool, not an always-on environment.
- Aspire remains the developer orchestration experience. Production does not need Aspire, Kubernetes, a service mesh, Redis, a message broker or a separate managed database unless measured requirements justify them.
- Keep image files on a durable volume for the first deployment. An object-storage adapter such as R2 can be evaluated later if off-host storage, CDN delivery or host migration makes it worthwhile; it is not a prerequisite for the first topology.

#### Why this is the first option to benchmark

This topology minimizes the number of paid services, network boundaries, credentials, billing meters and deployment systems. It also avoids splitting an application across a static frontend host, serverless API, managed PostgreSQL and object storage before there is measured demand. SSE still uses long-lived HTTP requests, so a single VPS avoids per-request serverless billing uncertainty and keeps the reverse-proxy behavior under our control.

The trade-off is a single failure domain: host failure takes all applications and the database offline until recovery. Off-host backups, tested restoration, host monitoring, firewalling, resource limits and a documented recovery procedure are mandatory. The architecture must preserve logical database isolation and independent application deployment despite the shared machine.

#### Capacity and provider gate

Do not assume the smallest published VPS can host the combined workload. Benchmark at least:
- a 4-vCPU / 8-GB budget floor;
- a 4–6-vCPU / 16-GB combined-stack target hypothesis; and
- the Contabo Cloud VPS 8 Core candidate (8 shared vCPU / 24 GB) as a price/capacity comparison.

Measure idle and peak memory per container, PostgreSQL memory and I/O, CPU contention/steal, disk latency, network latency from Brazil, concurrent SSE connections, worker load and restore duration. Start with the cheapest tested size that preserves agreed headroom. Contabo remains a strong published-price lead in this study, not a selected or production-approved provider. SmarterASP.NET shared Windows hosting and its separate Linux VPS must not be conflated; the shared plan is not a substitute for this containerized multi-service topology.

No account, server, DNS, image registry, paid resource or production deployment is created by this proposal.

---

### What would change the recommendation

A provider should only become the production preference after all of the following are known: a combined service/database resource profile; a dated checkout quote with renewal and taxes; actual data-center region; CPU allocation/virtualization policy; sustained CPU, memory, disk and network measurements; backup retention and a successful restore; operational access and firewall controls; and a tested GitHub Actions deployment/rollback. A low advertised price alone is not sufficient.

---

## Purpose and ownership

This is the common reference for comparing hosting options for the ecosystem's shared infrastructure. It is a research artifact, not a normative governance rule, a mandated technology stack, or authorization to purchase. Each project retains its own architecture and acceptance criteria. A shared deployment decision requires explicit owner approval and validation of the combined workloads.

The study was consolidated from [AI-Gateway research](https://github.com/marcosbrandi/AI-Gateway/blob/docs/vps-additional-candidates-20261225/docs/decisions/vps-hosting-comparison-2026-10-01.md). The historical sections retain their original dates and project-specific wording as evidence; references to AI-Gateway do not limit the scope of this shared study. This copy is the shared reference going forward; avoid maintaining divergent copies in individual repositories.

## Scope and comparison method

Compare VPS, cloud VMs and alternative hosting models separately. SmarterASP.NET shared Windows hosting is not a VPS; its Linux VPS is a distinct offering. Shared hosting may be attractive for .NET and PostgreSQL, but must be assessed against container, process, database, networking and deployment requirements rather than assumed equivalent to a root-controlled VM. Confirm compatibility for each project before adoption.

Evaluate the combined resource requirements, total cost, billing term and renewal, taxes, resource guarantees, backup and restore, operational access, portability, availability and measured performance. Prices below are historical research observations, not current quotes. Revalidate checkout and terms before purchase. No provider is finally selected.

## Research evidence and historical comparisons

The following preserves the original study, including dated comparisons and sources.


### Deep-dive update — 2026-12-25

The provider-by-provider review strengthens **Contabo Cloud VPS 8 (Core)** as the current price/capacity leader: 8 shared vCPU, 24 GB fixed RAM and 300 GB SSD (or 150 GB NVMe option), with a published one-month net price of €15.50. The 24-month price is discounted, but official Contabo pages currently disagree (€13.18 in its pricing help versus €12.70 on the product page); the checkout is authoritative. The higher-performance **Cloud VPS Plus 8** offers AMD EPYC, 450 GB PCIe Gen 4 NVMe and a 1 Gbit/s port, but costs €35 monthly or €28/month on the 24-month offer. Do not pay the premium without comparative benchmarks.

The strongest Brazil-located alternatives are FTX VPS Pro (8 vCPU/24 GB/300 GB NVMe, R$199.90/month), Nuvits São Paulo (6 vCPU/16 GB/200 GB NVMe, R$189.90/month; 8 vCPU/24 GB/260 GB NVMe at R$279.90), and Nuvem Virtual BR-05 (6 vCPU/16 GB/100 GB NVMe, R$184.99 monthly cap). Their advantages are domestic location and BRL billing; they do not match Contabo's advertised resource-per-real ratio. FTX still needs contractual and operational due diligence; Nuvem Virtual's prepaid suspension policy is a material operational risk; Nuvits does not include off-server backups.

Contabo is **not yet a production winner**. Its vCPUs are shared, CPU generations vary across Core hosts, its 99.9% contractual commitment concerns physical connectivity rather than end-to-end application availability, and it has no Brazil region. The selection must be based on measured CPU steal/throughput, PostgreSQL I/O, latency from the target users, and a tested off-server restore.

---

# VPS Hosting Comparison — 2026-10-01

> **Preserved from PR #27 on 2026-12-13** (owner-authorized preservation;
> PR #27 closed unmerged, branch `research/vps-market-review-2026-12-02`
> preserved at `2aa58cea`). This document is **research**, updated
> 2026-12-02: the Oracle Cloud Always Free preference for
> development/homologation and the Contabo provisional production
> preference are recorded research positions, **not a final production
> purchase decision** — the document itself requires a fresh quote and
> live checkout/terms/performance validation before any purchase.
> Hosting/HML/PRD remains a deferred final-phase decision. October 2026
> pricing below is historical evidence, not current pricing.

> Decision record for future infrastructure choices for AI-Gateway and other personal projects.
>
> **Scope:** VPS suitable for Docker/Compose workloads, AI-Gateway API, PostgreSQL, Blazor/Admin UI, reverse proxy, monitoring, CI/CD, and multiple future applications.
>
> **Pricing rule:** compare the real month-to-month price whenever available. Long-term discounted monthly equivalents are shown separately and are never treated as standalone monthly pricing.
>
> **Currency:** all comparison prices are presented in **BRL/month**. USD/EUR provider prices are converted for comparison using the PTAX rates recorded for 2026-10-01. The provider's native currency remains the contractual price and may differ from the card/processor exchange rate.
>
>
> **Decision status (updated 2026-12-02):** Oracle Cloud Always Free is the preferred zero-cost environment for development/homologation, subject to its limits. Contabo remains the provisional production preference from the previous review, but its October price is historical and must be re-quoted. The broader market review below adds credible alternatives; no final production purchase decision should be made until live checkout, contract terms and performance are validated.

## Executive decision

### 🏆 Selected VPS — Contabo Cloud VPS 4

**R$34,37/month**

- 4 vCPU
- 8 GB RAM
- 100 GB SSD
- 200 Mbps
- Unlimited inbound traffic*
- KVM
- Monthly billing available
- No setup fee

The checkout reviewed on 2026-10-01 explicitly offers the **1 Month** option at R$34,37/month.

The same checkout offers discounted long-term terms:

| Term | Monthly equivalent | Payment |
|---|---:|---:|
| **1 month** | **R$34,37** | Monthly |
| 12 months | R$29,23 | R$350,76/year equivalent |
| 24 months | R$27,50 | **R$659,98 prepaid** |

For our requirements, the monthly option is the reference price. The 12- and 24-month values are optional discounts, not month-to-month prices.

### Primary alternative — ServerCheap NVMe-KVM-10GB

**R$35,41/month**

- 4 vCPU
- 10 GB RAM
- 80 GB NVMe
- 4 TB transfer
- Dallas
- KVM
- 1 IPv4 + IPv6
- Monthly billing
- DDoS protection

ServerCheap provides 2 GB more RAM and NVMe storage, while Contabo provides 20 GB more storage and a lower monthly price.

### Other relevant alternatives

**Database Mart Basic Linux — R$50,72/month**

- 4 CPU cores
- 8 GB RAM
- 140 GB SSD
- 200 Mbps unmetered
- Dedicated IPv4
- USA

Its main advantage is storage capacity.

**Locacloud Expert — R$49,90/month**

- 8 vCPU
- 8 GB RAM
- 40 GB SSD
- 4 TB transfer
- 1 dedicated IPv4
- Brazil
- Monthly billing confirmed

Its main advantage is CPU capacity and Brazilian infrastructure; its main limitation is the 40 GB disk.

**Integrator ICP Core — R$44,90/month**

- 4 vCPU AMD EPYC
- 6 GB RAM
- 100 GB NVMe
- 1 Gbps
- Root
- ICP management ecosystem
- Monthly billing confirmed

Its main advantage is operational tooling rather than raw price/resource ratio.

---

## Historical shortlist comparison — reviewed 2026-10-02

> This table records the earlier comparison only. It is not the current global ranking; see the 2026-12-02 market review at the end of this document.

| Historical rank | Provider | Plan | CPU | RAM | Storage | Network / transfer | **Historical monthly quote** | Billing | Main strength | Main limitation |
|---:|---|---|---:|---:|---:|---|---:|---|---|---|
| **1** | **Contabo** | **Cloud VPS 4** | **4 vCPU** | **8 GB** | **100 GB SSD** | 200 Mbps / unlimited inbound* | **R$34,37** | **Monthly** | **Best current fit for our target** | SSD rather than NVMe |
| **2** | **ServerCheap** | NVMe-KVM-10GB | 4 vCPU | **10 GB** | 80 GB NVMe | 4 TB | **R$35,41** | **Monthly** | NVMe + 10 GB RAM | 20 GB less storage |
| 3 | **Integrator** | ICP Core | 4 vCPU | 6 GB | 100 GB NVMe | 1 Gbps | **R$44,90** | **Monthly** | Management/CI-CD ecosystem | 6 GB RAM |
| 4 | **Locacloud** | Expert | 8 vCPU | 8 GB | 40 GB SSD | 4 TB | **R$49,90** | **Monthly** | 8 vCPU + Brazil | Only 40 GB storage |
| 5 | **Database Mart** | Basic Linux | 4 cores | 8 GB | **140 GB SSD** | 200 Mbps unmetered | **R$50,72** | **Monthly** | Storage capacity | Higher price |

> **Ranking meaning:** the ordering above applies only to the VPS shortlist. 
---

### Traffic qualification

For Contabo Core VPS, the provider currently advertises **unlimited traffic***, but the detailed product documentation qualifies this by location and fair-use terms. For EU locations, Contabo documents unlimited inbound traffic and an outbound allowance of up to 32 TB/month before additional conditions may apply. The exact traffic terms should therefore be confirmed for the selected datacenter before purchase.


## Decision matrix

| Requirement | Contabo | ServerCheap | Database Mart | Locacloud Expert | Integrator |
|---|---:|---:|---:|---:|---:|
| 4+ CPU | ✅ | ✅ | ✅ | ✅ | ✅ |
| 8+ GB RAM as a user-controlled VPS resource | ✅ | ✅ | ✅ | ✅ | ❌ |
| 80+ GB storage | ✅ | ✅ | ✅ | ❌ | ✅ |
| Monthly billing | **✅** | **✅** | **✅** | **✅** | **✅** |
| Low monthly cost | **Excellent** | **Excellent** | Good | Good | Good |
| Measured location advantage | Not measured | Not measured | Not measured | Not measured | Not measured |
| Root access | ✅ | ✅ | ✅ | ✅ | ✅ |
| Docker / Compose | ✅ | ✅ | ✅ | ✅ | ✅ |
| PostgreSQL | ✅ | ✅ | ✅ | ✅ | **Excellent tooling** |
| Redis | ✅ | ✅ | ✅ | ✅ | ✅ |
| SSH | ✅ | ✅ | ✅ | ✅ | ✅ |
| Node.js | ✅ | ✅ | ✅ | ✅ | ✅ |
| Nginx control | ✅ | ✅ | ✅ | ✅ | ✅ |
| Multiple containers | **✅** | **✅** | **✅** | ✅ | **✅** |
| GitHub Actions → Docker deployment | **✅** | **✅** | **✅** | ✅ | **✅** |
| Managed nightly backup | ❌ | ❌ | Provider-dependent | Provider-dependent | Provider-dependent |
| **Current role** | **Selected VPS** | Primary alternative | Alternative | Alternative | Alternative |

---

## Why Contabo is currently selected

Our target is not simply the cheapest VPS. The server should comfortably support:

1. Reverse proxy / TLS
2. AI-Gateway API
3. Blazor Admin
4. PostgreSQL
5. Optional Redis
6. Health/monitoring components
7. Docker image cache
8. GitHub Actions deployment
9. Multiple future personal applications

The preferred target is:

- 4+ vCPU
- 8+ GB RAM
- 80+ GB SSD/NVMe
- Root access
- Docker/KVM
- Monthly billing
- Backup strategy
- Upgrade path

Contabo Cloud VPS 4 meets the preferred CPU, RAM and storage targets at the lowest confirmed monthly price among the leading VPS candidates reviewed.

The difference versus ServerCheap is only **R$1,04/month**, so ServerCheap remains a credible alternative if NVMe and an additional 2 GB RAM become more important than the additional 20 GB of Contabo storage.

---

## Provider details

### Contabo

**Site:** https://contabo.com/en/vps/

Contabo's current public documentation confirms the Cloud VPS 4 specification as 4 vCPU, 8 GB RAM, 100 GB SSD, 200 Mbit/s and one snapshot. The provider also documents Core VPS as a cost-oriented tier for lighter workloads.

Current Cloud VPS 4 checkout reviewed on 2026-10-01:

- 4 vCPU
- 8 GB RAM
- 100 GB SSD
- 200 Mbps
- Unlimited inbound traffic*
- KVM
- No setup fee
- **R$34,37/month — 1 month**
- R$29,23/month equivalent — 12 months
- R$27,50/month equivalent — 24 months

**Pros**
- Best current monthly cost/resource balance for our target.
- 8 GB RAM.
- 100 GB storage.
- Monthly billing explicitly available.
- Long-term discounts available if we later want them.
- Suitable for Docker/Compose and multiple applications.

**Cons**
- SSD rather than NVMe.
- Shared VPS environment.
- 24-month option requires substantial upfront payment.
- Location is not Brazil.

**Pricing note:** the previous version of this document incorrectly used R$27,50 as the relevant monthly price. The checkout confirms that **R$34,37 is the actual 1-month price**. R$27,50 is only the 24-month prepaid equivalent.

### ServerCheap

**Site:** https://servercheap.com/

NVMe-KVM-10GB:

- 4 vCPU
- 10 GB RAM
- 80 GB NVMe
- 4 TB transfer
- Dallas
- KVM
- 1 IPv4 + IPv6
- 10 Gbps port
- DDoS protection
- 99.9% uptime
- **R$35,41/month**
- Monthly billing

**Pros**
- Excellent monthly price/resource ratio.
- NVMe.
- 10 GB RAM.
- Monthly billing.
- Strong alternative to Contabo.

**Cons**
- 80 GB storage.
- Dallas location.
- Shared VPS resources.

### Database Mart

**Site:** https://www.databasemart.com/

Basic Linux VPS:

- 4 CPU cores
- 8 GB RAM
- 140 GB SSD
- 200 Mbps unmetered
- 1 dedicated IPv4
- USA
- Backup every 4 weeks
- **R$50,72/month**

**Pros**
- Largest storage among the leading low-cost candidates.
- 8 GB RAM.
- Dedicated IPv4.
- KVM.
- 99.9% network/platform SLA.
- 24-hour free trial.

**Cons**
- Higher monthly cost than Contabo/ServerCheap.
- Backup frequency is not sufficient as the only database backup strategy.
- US location.

A previous promotional offer was approximately R$30,47/month. That is historical/promotional information and is not used as the current baseline.

### Locacloud

**Site:** https://locacloud.com.br/virtual-machines/

#### Medium

- 4 vCPU
- 4 GB RAM
- 40 GB SSD
- 1 TB transfer
- Windows/Linux
- Brazil
- R$19,99/month advertised

The exact checkout billing period for Medium should be confirmed before purchase.

#### Expert

- 8 vCPU
- 8 GB RAM
- 40 GB SSD
- 4 TB transfer
- 1 dedicated IPv4
- Windows/Linux
- Brazil
- **R$49,90/month**

The checkout confirms:

- Monthly: R$49,90
- Quarterly: R$149,70
- Semiannual: R$299,40
- Annual: R$598,80

**Pros**
- Brazilian infrastructure.
- Expert provides 8 vCPU and 8 GB RAM.
- Monthly billing confirmed for Expert.

**Cons**
- Only 40 GB storage on both relevant plans.
- Medium does not meet our preferred RAM/storage target.
- Expert is more expensive than Contabo while offering less storage.

### Integrator

**Site:** https://www.integrator.com.br/plano-vps-icp

ICP Core:

- 4 vCPU AMD EPYC
- 6 GB RAM
- 100 GB NVMe
- 1 Gbps
- Root
- **R$44,90/month**
- R$40,41/month semestral
- R$33,68/month annual
- R$29,90/month equivalent for 24 months

**Pros**
- ICP management ecosystem.
- Docker and multiple applications.
- GitHub/CI/CD integration.
- PostgreSQL/database tooling.
- SSL/domain tooling.
- Root.
- 1 Gbps network.

**Cons**
- Only 6 GB RAM.
- More expensive monthly than Contabo/ServerCheap.
- Infrastructure outside Brazil.

### Hetzner Cloud — Cost-Optimized VPS

**Site:** https://www.hetzner.com/cloud/cost-optimized/

This is a **true cloud/VPS offering** and is therefore directly relevant to the AI-Gateway infrastructure comparison.

The Cost-Optimized family uses shared resources and is intended for low-to-medium CPU usage and medium traffic. Hetzner positions it for test/development environments, smaller projects, and workloads that can tolerate variable CPU performance.

### CX33 reference configuration

The CX33 is the most relevant reference configuration for our target, but it is currently unavailable:

- 4 vCPU
- 8 GB RAM
- 80 GB NVMe
- KVM virtualization
- Root/server-level control
- Docker/Compose compatible
- Hetzner Cloud API
- Cloud firewall/private networking capabilities
- European cloud locations

Hetzner confirms that Cloud servers use KVM and local NVMe SSD storage.

**Availability:** the Cost-Optimized category is currently marked as **not available** on the public Hetzner Cloud page. Hetzner explains that limited offerings depend on the availability of the underlying hardware and may take weeks to return.

**Pricing:** do not use an old CX33 price as the current baseline. Hetzner changed Cloud pricing in June 2026, and Cost-Optimized prices were also affected. The exact current price should be read from the checkout/API when the product is available.

### Comparison with our selected Contabo VPS

| | Contabo Cloud VPS 4 | Hetzner CX33 |
|---|---:|---:|
| CPU | 4 vCPU | 4 vCPU |
| RAM | 8 GB | 8 GB |
| Storage | 100 GB SSD | **80 GB NVMe** |
| Root | ✅ | ✅ |
| Docker/Compose | ✅ | ✅ |
| KVM/cloud VM | ✅ | ✅ |
| API automation | Available | **Hetzner Cloud API** |
| Current availability | ✅ | **❌ Cost-Optimized currently unavailable** |
| Current reference price | **R$34,37/month** | **Not safely comparable while unavailable** |

The CX33 is technically a very close match to our preferred infrastructure target. Its principal differences are the smaller 80 GB NVMe disk and the shared-resource Cost-Optimized CPU model. Hetzner states that dedicated-resource Cloud servers are intended for sustained high CPU workloads, while shared tiers target variable/lower CPU utilization.

### Operational advantages

Hetzner Cloud has several characteristics that are particularly useful for our planned GitHub Actions deployment model:

- REST API for infrastructure automation;
- project-scoped API tokens;
- Cloud firewall;
- private networks;
- server rescaling;
- infrastructure automation integrations;
- 99.9% monthly availability SLA for Cloud Servers.

### Decision impact

**Hetzner Cloud should now be considered a first-class VPS alternative in this document.**

However, it **does not replace the current Contabo decision yet**, because:

1. the Cost-Optimized tier is currently unavailable;
2. there is currently no purchasable CX33 instance against which to compare a live checkout price;
3. our Contabo monthly price of R$34,37 is confirmed from the reviewed checkout;
4. the CX33 has 20 GB less storage.

If a CX33 becomes available again at a competitive price, it should be re-evaluated before the production VPS is purchased.

---

### Minimum target

- 4 vCPU
- 4 GB RAM
- 40 GB storage

### Preferred target

- 4+ vCPU
- **8+ GB RAM**
- **80–140 GB SSD/NVMe**
- Root access
- Docker/KVM
- Monthly billing
- Backup strategy

### Ideal multi-project target

- 4–8 vCPU
- 8–16 GB RAM
- 100+ GB SSD/NVMe
- Good network
- Snapshots/backups
- Easy upgrade path

---

## Operational considerations before purchase

The VPS decision is only one part of the infrastructure.

Before production deployment we should verify:

1. Exact VPS location and latency from Brazil.
2. Docker and Docker Compose support.
3. Root access.
4. PostgreSQL persistence and disk performance.
5. Backup mechanism.
6. Snapshot availability and cost.
7. Reverse proxy and TLS setup.
8. GitHub Actions deployment.
9. Monitoring and alerting.
10. Upgrade path for CPU/RAM/storage.
11. Provider cancellation and refund terms.
12. Actual network performance after provisioning.

### Backup strategy

Provider backups should **not** be considered the only PostgreSQL backup.

The production architecture should eventually have:

- PostgreSQL backups;
- off-server backup storage;
- retention policy;
- periodic restore test.

---

## Review status

**Original review:** 2026-10-02  
**Latest market and architecture review:** 2026-12-02

This document was reviewed against the current provider information available on 2026-10-02. The following rules apply:

- Provider specifications and availability should be revalidated at purchase time.
- Historical checkout prices are retained as historical decision evidence and are not presented as permanently current prices.
- Hetzner CX33 is currently unavailable; its specifications remain useful only as a reference configuration.
- The Contabo R$34,37/month figure remains the project's **confirmed 1-month checkout price from 2026-10-01**, not a claim about every current Contabo checkout or every location.
- The document compares infrastructure models relevant to AI-Gateway; it does not attempt to rank providers universally.

## Sources

Primary provider sources used for this review:

- Contabo current pricing: https://contabo.com/en-us/pricing/
- Contabo VPS portfolio documentation: https://docs.contabo.com/docs/servers-hosting/vps/
- Contabo Cloud VPS overview: https://contabo.com/en-us/vps/
- Hetzner Cost-Optimized Cloud: https://www.hetzner.com/cloud/cost-optimized/
- Hetzner Cloud server overview: https://docs.hetzner.com/cloud/servers/overview/
- Hetzner Cloud pricing adjustment (June 2026): https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/
- Hetzner Cloud SLA: https://docs.hetzner.com/general/company-and-policy/slas-cloud/

Third-party provider specifications and prices previously recorded in this document should be revalidated against their current checkout before purchase.

## Final decision

### Current production preference (provisional)

**Contabo Cloud VPS 4** remains the provisional production preference from the 2026-10-01 checkout comparison. The recorded R$34,37/month is historical evidence, not a verified 2026-12-02 offer. Reconfirm the current one-month checkout, renewal price, traffic terms and snapshot/backup costs before purchase. The new candidates in the 2026-12-02 review must be evaluated against it.

### Previous primary alternative

**ServerCheap NVMe-KVM-10GB — R$35,41/month (historical quote)**

This remains a relevant alternative if the plan is still available at a comparable price. Revalidate the live checkout before comparing it with the new candidates.

### Reconsideration triggers

Re-evaluate the VPS decision if:

- Contabo's monthly price changes materially;
- ServerCheap becomes significantly cheaper;
- NVMe becomes important for PostgreSQL workload performance;
- we need more than 8 GB RAM;
- measured latency, throughput or service requirements show a material advantage for a particular location;
- we need managed database services;
- we need stronger backup/SLA guarantees;
- the VPS must host substantially more personal applications.

**Decision date:** 2026-10-02  
**Repository:** marcosbrandi/AI-Gateway  
**Document:** `docs/decisions/vps-hosting-comparison-2026-10-01.md`


---

# Market and architecture review — 2026-12-02

> This review supersedes older statements in this document whenever they conflict with the current market status below. Historical prices and earlier decisions are retained as evidence, not as current quotations.

## Updated decision framework

The comparison is global. **Brazilian versus international location is not a preference or scoring criterion by itself.** Location matters only when it has a measurable effect on latency, network quality, availability, performance, price, taxes, legal/operational requirements or another concrete project constraint.

Use this priority order:

1. Total cost over the intended ownership period: regular monthly price, renewal price, prepaid commitment, taxes, currency conversion, payment fees, setup and optional services.
2. Effective resources: CPU generation/model and contention, RAM, storage type/capacity and measured I/O.
3. Infrastructure quality: stability, network performance, bandwidth/transfer policy, availability and SLA.
4. Flexibility: hourly/monthly billing, contract term, cancellation, upgrade/downgrade and migration.
5. Backup and recovery: included frequency, retention, restore process, off-server copies and price.
6. Location only as a measurable performance or commercial variable.

Do not rank providers solely by vCPU counts. A vCPU/core is not a comparable performance unit across providers without CPU model, allocation policy and workload benchmarks. Likewise, distinguish advertised NVMe from verified sustained disk performance.

## Current architecture decision: development versus production

### Development and homologation — Oracle Cloud Always Free

**Preferred zero-cost environment**, provided the project stays within the documented free limits and its ARM64 dependencies are compatible.

Official Always Free A1 limits:

- Ampere A1 ARM compute: first 1,500 OCPU-hours and 9,000 GB-hours/month free, equivalent to **2 OCPUs and 12 GB RAM** for an Always Free tenancy.
- **200 GB total Block Volume storage**, shared by boot and block volumes.
- The resources must be created in the tenancy's home region.
- A1 capacity is not guaranteed at provisioning time; an "Out of host capacity" error may require retrying another availability domain or waiting.
- Always Free instances can be reclaimed if, over a 7-day period, CPU p95 is below 20%, network utilization is below 20%, and (for A1) memory utilization is below 20%.
- Always Free does not include an SLA or Oracle Support for customers using only free resources.
- Oracle's Free Tier also includes a US$300 / 30-day trial credit, separate from the ongoing Always Free allocation.

**Important distinctions and safeguards**

- The 2 OCPU / 12 GB figure is the documented Always Free tenancy allowance; do not treat the larger Ampere allowance advertised for paid tenancies as a universal Always Free entitlement.
- Upgrading to Pay As You Go does not automatically make Always Free resources billable, but resources above free limits can incur charges.
- Oracle documents a temporary card authorization of US$1 at sign-up and US$100 when upgrading; the authorization is reversed by Oracle, while the bank controls when the available limit is restored.
- A budget/usage alert is a warning, not a hard spending cap. Use compartment quotas and avoid creating paid resources unintentionally.
- Validate the complete Docker image stack on ARM64, including PostgreSQL, API, reverse proxy, monitoring and any native dependencies.

**Role:** development, CI smoke tests and homologation. Do not make this the only production environment for a service requiring predictable availability, SLA or support.

### Production — Contabo remains provisional, not reconfirmed

Contabo remains the previous production preference because its reviewed 2026-10-01 one-month checkout was R$34,37 for 4 vCPU, 8 GB RAM and 100 GB SSD. That price is historical. It has not been reconfirmed in this review.

Before purchase, compare a fresh Contabo checkout against the new alternatives below. Do not assume the October price, availability, traffic conditions or snapshot terms remain unchanged.

## New candidates — verified public offers on 2026-12-02

Prices below are the values displayed by provider pages during this review. USD/EUR prices remain in their native currency; no synthetic BRL conversion is used here. Tax treatment, checkout location, renewal and payment fees must be checked before a final comparison.

| Provider / plan | CPU | RAM | Storage | Network / backup | Displayed price | Assessment |
|---|---:|---:|---:|---|---:|---|
| **netcup VPS 1000 G12** | 4 vCore x86 | 8 GB DDR5 ECC | **256 GB NVMe** | Traffic included; snapshots; hourly billing possible | **€10.37/month incl. 19% VAT** | Strongest apparent specification/price candidate; verify checkout eligibility, tax treatment, CPU allocation and exact traffic terms |
| **OVHcloud VPS-2** | 4 vCores | 8 GB | 75 GB NVMe | 1 Gbps; unlimited traffic; daily backup (previous 24h) | **US$8.50/month before taxes** | Very strong candidate; confirm final taxes, region, renewal and current checkout configuration |
| **Nuvits VPS 8 GB** | 4 vCPU | 8 GB | 100 GB SSD | 3,000 GB; IPv4; DDoS; no native backup | **R$49.90 / 30 days** | Available, monthly/no lock-in; Germany; KVM/CPU model and disk performance still require confirmation |
| **Nuvem Virtual BR-04** | 4 vCPU | 8 GB | 60 GB NVMe | Up to 500 Mbps; dedicated IPv4; São Paulo | **R$0.175/hour, capped at R$104.99/month** | Flexible hourly/prepaid billing; KVM; smaller disk and higher full-month ceiling; balance exhaustion suspends service |
| **FTX VPS Start** | 4 vCPU | 8 GB | 100 GB NVMe | Dedicated IP; root + panel; backup optional; managed setup/support | **R$79.90/month** or R$799/year | Interesting managed-support option; clarify what "managed" includes and CPU/storage performance |
| **Servla Pro (campaign offer)** | 4 vCPU | 8 GB | 50 GB NVMe | São Paulo; root; IPv4/IPv6; DDoS; weekly backup optional | **R$69.90/month** | Candidate only; campaign and regular plan specifications conflict; backup extra and SLA/refund terms need written confirmation |

### Candidate notes

#### netcup VPS 1000 G12

Official offer lists 4 x86 vCores, 8 GB DDR5 ECC, 256 GB NVMe, included traffic, snapshots, remote console/API, hourly billing and no minimum contract term. Displayed monthly starting price is €10.37 including 19% VAT.

This is the strongest apparent resource-per-price offer found in the current review. It should receive priority in the next evaluation, but the advertised price must be checked for the user's billing country, applicable VAT, payment method and exact contract configuration. Verify whether the selected G12 plan is still available at checkout and clarify CPU contention/guarantees and traffic fair-use terms.

Official page: https://www.netcup.com/en/server/vps

#### OVHcloud VPS-2

The current public VPS page displays the 2027 range: 4 vCores, 8 GB RAM, 75 GB NVMe, daily backup of the previous 24 hours, unlimited traffic and 1 Gbps public bandwidth, from US$8.50/month before taxes.

This is a strong price/specification candidate with a useful included backup. The displayed page is already presenting a 2027 product range; verify the actual order flow, selected region, taxes, renewal and whether the advertised backup retention meets our recovery requirements.

Official page: https://www.ovhcloud.com/en/vps/

#### Nuvits VPS 8 GB

Current listing: 4 vCPU, 8 GB RAM, 100 GB SSD, 3,000 GB traffic, one public IPv4, DDoS protection and Germany location, at R$49.90 per 30 days. The offer is available with no long-term commitment; native backup is not included.

The page describes this as SSD, not NVMe. Confirm virtualization, CPU model/limits, storage performance, network policy and backup approach before promotion.

Official pages:
- https://nuvits.net/vps/vps-8-gb
- https://nuvits.net/vps-barata

#### Nuvem Virtual BR-04

Current listing: KVM, São Paulo, NVMe, 4 vCPU, 8 GB RAM, 60 GB NVMe, dedicated IPv4 and up to 500 Mbps. Billing is R$0.175/hour with a monthly ceiling of R$104.99. The service is prepaid from a balance (minimum top-up R$30); if the balance runs out, the VPS is suspended and, without a top-up, is terminated after 5 days according to the provider's terms.

Its hourly billing can be useful for temporary environments, but the full-time ceiling is materially higher than the leading low-cost monthly offers and the 60 GB disk is below our preferred target.

Official page: https://nuvemvirtual.com.br/planos

#### FTX VPS Start

Current listing: 4 vCPU, 8 GB RAM, 100 GB NVMe, dedicated IP, root access and panel, at R$79.90/month or R$799/year. FTX describes setup as managed and support as available in Portuguese; backup is optional.

Potentially useful if support and infrastructure assistance have real value. Before comparing it with unmanaged providers, obtain a written definition of the managed scope, backup cost/retention, CPU model/allocation, virtualization and disk performance.

Official page: https://cloud.ftxbrasil.com/

#### Servla Pro

The campaign reviewed advertises 4 vCPU, 8 GB RAM and 50 GB NVMe for R$69.90/month. Earlier review found a weekly backup add-on at R$25/month, VPS unmanaged, and a stated 99.9% SLA described in best-effort terms. The campaign's Pro configuration conflicts with the regular product page, which displayed different CPU/RAM/storage combinations.

Do not use the campaign specification as a confirmed contract until Servla confirms the exact plan, renewal price, backup details, SLA and refund eligibility in writing.

Campaign: https://black2026.servla.com.br/  
Regular VPS page: https://servla.com.br/

## Additional candidates retained for evaluation

These offers are not promoted to the leading shortlist until their current checkout, terms and performance are validated:

| Provider / plan | Previously observed configuration | Previously observed price | Open questions |
|---|---|---:|---|
| **Gradsky Plus** | 4 vCPU, 8 GB RAM, 160 GB NVMe, São Paulo, weekly backup | R$44.90/month equivalent on 24-month prepaid term (R$1,077.60 upfront); renewal previously indicated at R$109.90/month | Company operating history/reputation, CPU and IOPS guarantees, backup retention, renewal and cancellation terms |
| **MagnoHost Ryzen 9 9950X** | 4 vCPU, 8 GB, 80 GB NVMe, São Paulo; daily backup advertised | R$118.90/month | Shared/guaranteed CPU, backup restore and performance |
| **Online Hosting VPS 8 GB** | 4 vCPU, 8 GB, 160 GB NVMe, 8 TB, snapshots daily and external weekly backup | R$129.90/month | Current checkout, snapshot retention and actual backup restore process |
| **ServerSP Cloud VPS** | Previously listed 4 vCPU, 8 GB ECC, 100 GB NVMe; SP/Miami | Approximately R$87/month in prior comparison | Exact official price and CPU/network guarantees |
| **HostUs BR-8G** | 4 vCPU, 8 GB, 110 GB NVMe, daily backup, 30 TB and 99.9% SLA advertised | R$139.90/month | Current availability, SLA exclusions and checkout |
| **Hospedagem Segura** | 4 shared vCPU, 8 GB, 100 GB NVMe | R$119.90/month | CPU limits, backup and current offer |
| **WFree** | 4 vCPU, 8 GB, 80 GB NVMe; snapshots and weekly backup advertised | R$139.90/month or R$1,399/year | Current availability and exact snapshot/backup terms |
| **QNAX VPS Plus** | 4 vCPU, 8 GB, 60 GB NVMe, up to 1 Gbps | R$109.90/month | CPU and disk performance |
| **HospedaC** | 4 vCPU, 8 GB, 150 GB NVMe | R$169.90/month | Current checkout and backup |
| **Cloudero Business** | 8 vCPU, 8 GB, 160 GB SSD | R$199.90/month | CPU model and whether additional CPU is useful with only 8 GB RAM |
| **HypeHost Terra** | 4 vCPU, 8 GB, 100 GB SSD | R$199/month | Current checkout and resource guarantees |
| **Rivervo** | 4 vCPU, 8 GB, 160 GB NVMe | R$378.02/month | Not price-competitive on observed quote |

Historical values in this table are leads for further verification, not current guaranteed prices.

## Updated shortlist and next evaluation priority

Do not publish a definitive global rank yet: the native currencies, tax treatment, renewal terms, CPU allocation and performance evidence are not sufficiently normalized. The next detailed comparison should prioritize:

1. **netcup VPS 1000 G12** — best apparent storage/specification per euro.
2. **OVHcloud VPS-2** — strong specification, daily backup and low displayed USD entry price.
3. **Contabo Cloud VPS 4** — retain as production incumbent until a fresh quote is obtained.
4. **ServerCheap NVMe-KVM-10GB** — retain as historical primary alternative; refresh quote.
5. **Nuvits VPS 8 GB** — clear Brazilian-real monthly price and no long commitment.
6. **Nuvem Virtual BR-04** — useful hourly model, but evaluate full-month cost and 60 GB disk.
7. **FTX VPS Start** — evaluate only if managed support is a meaningful benefit.
8. **Gradsky Plus / Servla Pro** — keep as conditional offers until contract discrepancies and business/operational risks are cleared.

The next comparison should collect, for each finalist, a dated checkout capture, renewal price, VAT/taxes, CPU model and allocation policy, storage type and benchmark, network transfer/port policy, backup retention and restore cost, SLA exclusions, cancellation/refund terms, and latency/throughput tests from our actual deployment region.

## Updated operational plan

- **Development/homologation:** Oracle Cloud Always Free A1, after ARM64 compatibility checks.
- **Production:** keep Contabo as provisional preference, but do not treat the October price as current and do not purchase until the new finalists are compared.
- **Portability:** keep Docker Compose and GitHub Actions provider-neutral; deployment should be switched by configuration/secrets and image tags, not by provider-specific application assumptions.
- **Database:** keep PostgreSQL backups independent of provider snapshots; maintain off-server copies, retention and restore tests.
- **Validation:** postpone tests requiring account creation, payment, API credentials or live provisioning to the final real-validation phase, as previously agreed.

## Sources for the 2026-12-02 update

Official provider and Oracle sources checked for this update:

- Oracle Always Free resources and limits: https://docs.oracle.com/pt-br/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- Oracle Free Tier FAQ (support, account, capacity and upgrade): https://www.oracle.com/br/cloud/free/faq/
- Oracle account upgrade and temporary card authorization: https://docs.oracle.com/pt-br/iaas/Content/Billing/Tasks/changingpaymentmethod.htm
- Oracle Ampere A1 pricing note for paid tenancies: https://www.oracle.com/br/cloud/price-list/
- netcup VPS offers: https://www.netcup.com/en/server/vps
- OVHcloud VPS offers: https://www.ovhcloud.com/en/vps/
- Nuvits VPS 8 GB: https://nuvits.net/vps/vps-8-gb
- Nuvits monthly pricing and terms: https://nuvits.net/vps-barata
- Nuvem Virtual plans and hourly billing: https://nuvemvirtual.com.br/planos
- FTX VPS plans: https://cloud.ftxbrasil.com/
- Servla campaign: https://black2026.servla.com.br/
- Servla regular VPS page: https://servla.com.br/

**Review date:** 2026-12-02  
**Repository:** marcosbrandi/AI-Gateway  
**Document:** `docs/decisions/vps-hosting-comparison-2026-10-01.md`


---

## Additional candidates — 2026-12-25

Research only; no change to the provisional production preference or purchase authorization. Prices are provider-displayed, not verified checkout or renewal quotes. Revalidate taxes, term, renewal, location and performance before purchase.

### SSD Nodes

Source: https://www.ssdnodes.com/

| Plan | vCPU | RAM | Storage | Outbound | Advertised price |
|---|---:|---:|---:|---:|---:|
| KVM Small | 2 | 8 GB | 160 GB SSD | 4 TB/month | US$66/year equivalent (US$5.50/month) |
| KVM Medium | 4 | 16 GB | 320 GB SSD | 8 TB/month | US$113/year equivalent (US$9.42/month) |
| KVM 2X-Large | 8 | 32 GB | 480 GB SSD | 16 TB/month | US$133/year equivalent (US$11.08/month) |

The provider labels these prices as three-year billing cycles; the annual figures are displayed annual amounts, not month-to-month prices. Confirm total upfront cost, renewal, monthly option and location surcharge in checkout. Larger plans advertise NVMe; storage choice may affect price. Brazil (João Pessoa) is listed among locations; confirm plan availability there. The Medium is a candidate for the preferred resource target; verify CPU allocation, Docker compatibility, backups, SLA and traffic policy. Provider describes proprietary Vippy virtualization; do not assume all plans use the same hypervisor.

### SmarterASP.NET

Sources: https://www.smarterasp.net/hosting_plans ; https://www.smarterasp.net/vps_linux ; https://www.smarterasp.net/vps

The supplied link is shared Windows ASP.NET hosting, not a like-for-like VPS. The separate Linux VPS page is more relevant to Docker Compose and PostgreSQL.

| Linux plan | Cores | RAM | Disk | Displayed monthly fee |
|---|---:|---:|---:|---:|
| V61A | 4 | 8 GB | 200 GB | US$49.95 |
| V61B | 6 | 12 GB | 400 GB | US$69.95 |
| V61C | 8 | 24 GB | 600 GB | US$89.95 |
| V61D | 12 | 48 GB | 800 GB | US$129.95 |

Linux page advertises root, snapshots, static IP and selectable SSD/NVMe; verify NVMe surcharge, billing term, renewal, region, CPU allocation, backup retention and actual checkout. Windows VPS is also offered, but is not the preferred Linux container baseline. Shared hosting advertises .NET and PostgreSQL with application-pool and database limits; assess separately only if the deployment architecture changes. The Linux VPS is materially more expensive at displayed prices than the low-cost shortlist; no final ranking until normalized checkout and performance evidence.


---

## GitHub Codespaces — ephemeral development and homologation

**Assessment date:** 2026-12-25  
**Category:** cloud development environment / temporary test host — **not a VPS or persistent hosting service**.  
**Official documentation:** [What are Codespaces?](https://docs.github.com/en/codespaces/about-codespaces/what-are-codespaces), [billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces), [lifecycle](https://docs.github.com/en/codespaces/about-codespaces/understanding-the-codespace-lifecycle), [port forwarding](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace).

### What it can provide

A Codespace is a cloud-hosted Linux development environment running in a container on a GitHub-managed VM. Machine types range from 2 cores / 8 GB RAM / 32 GB storage upwards. A repository can define a repeatable environment through `.devcontainer/devcontainer.json` and related configuration.

For our stack, this makes it a plausible on-demand environment to:
- build and run .NET services and Blazor applications;
- start a temporary PostgreSQL instance and other dependencies using Docker Compose, subject to validating the selected dev-container configuration;
- run migrations, integration tests, smoke tests and manual acceptance checks;
- expose selected HTTP ports through Codespaces port forwarding for browser-based verification;
- reproduce a known development/test environment without requiring the operator's Windows machine to have the full local toolchain installed.

A shared orchestration repository or a designated project workspace could clone the required repositories and launch an integrated test stack. That would be a separately engineered setup: repository checkout, branch/SHA pinning, secrets, Docker Compose, service discovery, data seeding and test orchestration must be explicit. Codespaces does not automatically combine multiple repositories into one deployment.

### Important constraints

- **Not persistent hosting:** stopping a Codespace stops its running processes. It is not a continuously available staging server, and it has a maximum lifetime of 12 hours for a running session.
- **Storage continues to cost:** stopped Codespaces still incur storage charges while retained. By default, stopped inactive Codespaces are deleted after 30 days; retention can be shortened.
- **Port forwarding is for testing:** forwarded ports can be private, organization-visible or public depending on settings and policy. Public exposure must be deliberate; this is not equivalent to a stable production ingress, custom-domain deployment or managed TLS endpoint.
- **Network boundaries:** Codespaces have public-internet access by default, but do not automatically have access to private networks. Reaching a separately hosted database or private service requires a deliberate network path such as VPN.
- **Secrets and data:** use disposable test credentials and synthetic data. Do not place production secrets, production databases, signing keys or customer data in a temporary Codespace.
- **Resource and runtime limits:** machine size, session lifetime, available disk and billing quota constrain long-running or resource-heavy integrated tests. Benchmark the complete stack rather than assuming a VPS-equivalent performance profile.
- **Billing ownership matters:** usage is charged to the account that owns the Codespace or to the configured organization payer. Personal-account allowances do not automatically apply to organization-owned Codespaces.

### Published usage allowance and rates

GitHub's current published personal-account allowance lists:
- GitHub Free: **120 core hours and 15 GB-month storage per month**.
- GitHub Pro: **180 core hours and 20 GB-month storage per month**.

These allowances apply to personal accounts, not organization/enterprise billing. GitHub's pricing page currently lists compute at **US$0.18/hour for 2-core**, **US$0.36/hour for 4-core**, **US$0.72/hour for 8-core**, and storage at **US$0.07 per GB-month**. The included allowance and billing multipliers are applied according to GitHub's billing rules; do not interpret the headline hours as unlimited free runtime. Confirm the account's actual allowance, billing owner and current rates in GitHub billing before use.

For a rough illustration, a 4-core Codespace used for 20 active hours in a month has a published list compute value of US$7.20 before any included allowance; a 40-hour month has a list compute value of US$14.40. Storage is additional and continues while the Codespace is stopped. These are list-price illustrations, not a quote or prediction of the amount billed to a particular account.

Set a spending limit / budget controls before enabling paid usage. Configure a short idle timeout, stop sessions after each test, and delete Codespaces and persistent volumes that are no longer required.

### Fit for the shared Rockpedia ecosystem

| Use case | Assessment | Reason |
|---|---|---|
| Developer workstation / cloud IDE | **Good fit** | Reproducible Linux toolchain without local SDK/database installation |
| Short-lived integration and acceptance testing | **Good fit, subject to validation** | Can run a composed test stack and expose test UI/API endpoints |
| Pull-request smoke tests | **Possible, but Actions is usually better** | CI is repeatable and event-driven; Codespaces is interactive and manually operated |
| Temporary manual homologation | **Good fit** | Start on demand, validate a candidate SHA, then stop/delete |
| Always-on shared homologation URL | **Poor fit** | Session lifetime, stop behavior, changing forwarded URLs and no persistent ingress |
| Production hosting / shared database | **Not suitable** | Not designed as a persistent production service or database host |

### Recommended operating model

Treat Codespaces as an **optional, on-demand homologation workstation**, not as the shared infrastructure provider:

1. Keep the canonical test environment in version-controlled Dev Container and Docker Compose configuration, with pinned toolchain and service versions.
2. Use a dedicated integration workspace to check out the exact candidate branch/commit for each participating repository. Record every repository SHA in the test report.
3. Start PostgreSQL and supporting dependencies with disposable test volumes and synthetic/seeded data. Do not rely on Codespaces storage as a durable database or backup.
4. Run build, migration, integration and smoke tests; expose only the UI/API ports needed for the manual test and keep them private unless public access is explicitly required.
5. Capture test results and logs as durable CI artifacts or repository evidence, not only in the Codespace filesystem.
6. Stop the Codespace after the session and delete it when no longer needed. Monitor both compute and retained storage.
7. Keep continuous integration and deployment validation in GitHub Actions; use a VPS or another persistent service if the team later needs a stable, always-available homologation endpoint.

### Recommendation

**Include GitHub Codespaces as a conditional option for temporary homologation and cloud-based engineering. Do not rank it against VPS plans as a direct replacement, and do not make it the permanent shared homologation environment.**

A small pilot should validate the complete .NET 11 / Docker Compose / PostgreSQL / Blazor stack, multi-repository orchestration, port access from the intended devices, session duration, and actual account billing. The pilot should use a 2- or 4-core machine, synthetic data and no production secrets. If interactive homologation is occasional, this may avoid paying for an always-on VPS solely for that purpose; if tests need to remain accessible continuously, a low-cost VPS or another persistent test host is the better architecture.

### Sources

- [Codespaces overview and machine types](https://docs.github.com/en/codespaces/about-codespaces/what-are-codespaces)
- [Codespaces billing, personal allowances and rates](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)
- [Included usage by GitHub plan](https://docs.github.com/en/billing/reference/product-usage-included)
- [Codespace lifecycle and 12-hour maximum lifetime](https://docs.github.com/en/codespaces/about-codespaces/understanding-the-codespace-lifecycle)
- [Stopping and starting a Codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace)
- [Automatic deletion and retention](https://docs.github.com/en/codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces)
- [Port forwarding and visibility](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)
- [Private network connectivity](https://docs.github.com/en/codespaces/developing-in-a-codespace/connecting-to-a-private-network)


---

# Current market and architecture review — 2026-12-25

**Research type:** public-source review; no provider account creation, paid provisioning, API-key creation, benchmark execution or purchase.  
**Currency reference:** BCB PTAX selling rates on 2026-12-24 (USD/BRL 5.6779; EUR/BRL 6.0765).  
**Important:** provider marketing pages can change without notice. The values below are published observations, not binding quotes. Tax treatment, renewal, billing minimums and location selection must be confirmed in the order flow.

## 1. Updated VPS comparison

The following table compares products that are closest to a self-managed Linux host for Docker Compose, .NET services and PostgreSQL. It deliberately keeps location and storage caveats visible rather than producing a misleading universal rank.

| Provider / plan | Published resources | Published price | Approx. BRL reference | Billing / location | Key qualification |
|---|---|---:|---:|---|---|
| **Contabo Cloud VPS 4** | 4 vCPU, 8 GB RAM, 100 GB SSD, 200 Mbit/s | €5.76/month (displayed incl. VAT) | R$35.00 | 24-month term (€138.24 total at displayed rate); region selected at checkout | Attractive headline price, but not a month-to-month quote. Confirm renewal, setup, VAT and outbound traffic conditions. |
| **OVHcloud VPS-2 (2027 range)** | 4 vCore, 8 GB RAM, 75 GB NVMe, 1 Gbit/s, weekly backup | US$8.50/month before tax | R$48.26 before tax | 2027 offer; currently listed locations vary by availability | Strong feature bundle; current listing does not establish a São Paulo location for this tier. Confirm exact region and tax-inclusive checkout. |
| **netcup VPS 1000 G12.5** | 4 vCore x86, 8 GB RAM, 128 GB SSD, traffic flat rate, snapshots | €16.68/month incl. 19% VAT | R$101.37 | 12-month contract shown | More expensive than the low-cost leaders, but a substantial disk allocation and snapshots. Confirm data-center region, renewal and snapshot limits. |
| **Nuvits VPS 8 GB — Germany** | 4 vCPU, 8 GB RAM, 100 GB SSD, 3 TB traffic, IPv4, DDoS | R$49.90/month | R$49.90 | 30-day billing, no commitment | No native backup; provider states Germany. The lowest displayed Nuvits price is not the São Paulo configuration. |
| **Nuvits VPS 8 GB — São Paulo** | 4 vCPU, 8 GB RAM, 100 GB SSD, 4 TB traffic, IPv4, DDoS | R$99.90/month | R$99.90 | Monthly, no commitment | Brazil location and lower expected latency; no native backup is listed for the plan. The provider overview advertises snapshots, so confirm whether they apply to this exact plan, their retention/restore terms, and keep independent backups. |
| **Nuvem Virtual BR-04** | KVM, 4 vCPU, 8 GB RAM, 60 GB NVMe, IPv4, up to 500 Mbps | R$0.175/hour, capped at R$104.99/month | R$104.99 maximum | São Paulo; hourly prepaid balance | Useful for temporary environments. Disk is smaller; previous research noted that balance depletion can suspend service, so reconfirm the current policy and termination grace period. Confirm snapshot/backup cost. |
| **FTX VPS Start** | 4 vCPU, 8 GB RAM, 100 GB NVMe, dedicated IP, root and panel | R$79.90/month; R$799/year | R$79.90 monthly | Brazil support; annual option gives two months free | Provider advertises managed setup and Portuguese support; backup is optional. Define exactly what “managed” includes and price backup separately. |
| **SmarterASP.NET Linux V61A** | 4 cores, 8 GB RAM; storage advertised inconsistently as 200 GB SSD on product page vs 150 GB NVMe / 300 GB SSD in support article | US$49.95/month | R$283.61 | Multiple regions; free setup advertised | Linux VPS has root and Docker advertised. Do not compare storage until SmarterASP confirms the exact disk type/capacity on the selected order. |
| **Amazon Lightsail Large** | 2 vCPU, 8 GB RAM, 160 GB SSD, 5 TB transfer | US$44/month | R$249.83 | São Paulo region available | Predictable bundled pricing and AWS API/ecosystem; only 2 vCPU at this memory tier, so weaker CPU/$ than 4-vCPU VPS candidates. Snapshots and managed database are additional cost items. |

### Interpretation

1. **Contabo remains a price leader only when accepting the 24-month term.** The current €5.76 headline price converts to about R$35.00 at the stated reference rate; over 24 months, the displayed amount totals €138.24 (about R$840.00). It is not a fair comparison against monthly BRL plans without showing the full prepaid commitment, renewal and cancellation terms.
2. **OVHcloud VPS-2 deserves promotion into the leading shortlist.** The current 4-vCore/8-GB/75-GB-NVMe bundle and weekly backup at US$8.50 before tax is compelling. Its location availability is the key limitation; do not assume the Brazil region is available for this plan.
3. **Nuvits offers a useful location premium comparison.** Its 8-GB plan is R$49.90 in Germany and R$99.90 in São Paulo. This creates a clear testable question: is the local latency benefit worth roughly R$50/month for our actual users and service-to-service traffic? Measure from Brazil rather than infer from the country label.
4. **Nuvem Virtual is attractive for ephemeral environments, not automatically for a permanent host.** Hourly billing is useful when stopped/deleted after tests, but at continuous use the monthly cap is R$104.99 and the 60-GB disk is relatively small for multiple containers plus PostgreSQL and image caches.
5. **FTX is a service/support alternative, not the cheapest raw compute.** Its value proposition depends on the actual managed scope, response time, backup add-on and ability to assist with Docker/PostgreSQL incidents.
6. **SmarterASP's Linux VPS is a distinct candidate from its shared Windows ASP.NET plans.** Its advertised V61A price is much higher than the low-cost VPS shortlist at the current PTAX reference. The apparent storage conflict (product page vs support article) is material and must be resolved. The shared Windows hosting product should not be treated as a root VM or Docker host.
7. **Lightsail is the predictable-cloud option, not the price winner.** Its São Paulo region is useful, but the 8-GB bundle has 2 vCPUs and costs around R$250/month before exchange/payment costs. It may be justified by AWS operational integration, not by raw resource cost.

## 2. Managed platforms: compare the complete bill, not the entry price

A managed application platform can reduce server administration, but the ecosystem requires more than one small web process: .NET services, PostgreSQL, background tasks, persistent storage, networking and deployment. Compare the application and database resources together.

| Platform | Published reference configuration | Published monthly compute/database cost | Practical conclusion |
|---|---|---:|---|
| **Render** | Web service 4 CPU / 8 GB + managed PostgreSQL 2 CPU / 8 GB | US$175 + US$100 = **US$275** (about R$1,561), before storage/egress and any applicable workspace plan | Good managed Postgres, TLS, private services and deployment workflow; much more expensive than a self-managed 4-vCPU/8-GB VPS. |
| **Fly.io** | Performance Machine 4x / 8 GB + Managed Postgres Launch / 8 GB | US$132 + US$282 = **US$414** (about R$2,350), before database storage and regional egress | Flexible container platform with managed database and high-availability claims; cost is not competitive for a small shared ecosystem at this resource level. |
| **Railway** | Usage-based CPU, RAM, volume and egress; Hobby subscription starts at US$5 and counts toward usage | No single safe total without measuring service uptime and memory | Easy deploy experience, but persistent always-on services and PostgreSQL require a workload-based estimate. Do not compare its US$5 subscription to a VPS price. |

### Managed-platform findings

- Render's free web services are limited and free Postgres expires after 30 days; they are for testing, not a permanent database. A paid service plus a suitably sized paid database rapidly exceeds the current VPS budget.
- Render supports custom Docker containers, private services, workers, persistent disks and managed PostgreSQL. This is operationally attractive if the project values managed operations over cost.
- Fly.io bills machines by the second, storage by provisioned volume, egress by region and Managed Postgres separately. Its low-cost Developer Postgres tier is only 256 MB; a production-like 8-GB database tier is substantially more expensive.
- Railway's usage model is transparent but must be estimated from actual CPU, memory, volume and egress. The subscription fee is a minimum/credit, not the cost of a 4-vCPU/8-GB always-on workload.

**Conclusion:** keep Render, Fly.io and Railway in a separate managed-PaaS category. They are not direct replacements for a single Docker Compose VPS in a price ranking. Revisit them if reducing database administration, adding managed HA, or scaling individual services becomes more valuable than minimizing the monthly bill.

## 3. Shared ASP.NET hosting versus Linux VPS

SmarterASP.NET must be evaluated as two different products:

### Shared Windows ASP.NET hosting

Potentially interesting if the deployment is redesigned around provider-managed ASP.NET hosting and a separately supported database. It is not equivalent to a Linux VM with root access. The published shared-hosting plan limits, application-pool behavior, background-process policy, database version/size/connections, deployment model, outbound networking and custom-service restrictions must be obtained for the exact plan.

Until these limits are documented and tested, do not assume it can host:
- Docker or Docker Compose;
- multiple independent long-running .NET services;
- PostgreSQL as a self-managed container;
- Aspire orchestration or arbitrary background workers;
- custom reverse proxy, firewall or host-level monitoring.

A shared hosting plan may still be suitable for a conventional web application, but it is not the default architecture being compared in the VPS shortlist.

### Linux VPS

The separate V61A Linux VPS is advertised with root access and Docker support, making it structurally comparable to other self-managed VPS products. However, the public product page reports 200 GB SSD for V61A, while a support article reports 150 GB NVMe / 300 GB SSD. Record the discrepancy and request written confirmation of the exact selected storage before treating the offer as comparable.

## 4. Homologation and CI: avoid paying for an always-on server unnecessarily

### GitHub Actions — default automated validation path

For repeatable builds, migrations, integration tests and smoke tests, GitHub Actions should remain the first choice. Standard GitHub-hosted runners are free for public repositories; private-repository usage draws from the plan's included compute allowance. GitHub Free currently lists US$12/month of included compute usage, shared between eligible hosted-runner and cloud-sandbox usage. The included allowance is monetary, not a fixed number of minutes.

A workflow can provision PostgreSQL as a service container, build each repository on a hosted runner, run migration/integration suites, and publish logs/test reports as artifacts. This is more reproducible than an interactive cloud IDE and does not require a persistent VM. For a multi-repository end-to-end environment, pin every repository to an explicit SHA and keep the orchestration workflow/configuration version-controlled.

### GitHub Codespaces — interactive, temporary homologation

For a personal GitHub Free account, the published allowance is 120 core-hours and 15 GB-month of storage. A 4-core Codespace consumes four core-hours per wall-clock hour, so the full compute allowance would represent about 30 hours on a 4-core machine before considering any other Codespaces use. A stopped Codespace still consumes storage while retained; the maximum running lifetime is 12 hours.

Use Codespaces when a human needs to inspect a candidate build, exercise a browser UI, or debug a multi-repository integration. Do not use it as a persistent shared staging URL or production database host. A dedicated integration workspace must pin each repo SHA, use synthetic data, keep forwarded ports private, and export durable evidence to CI artifacts.

### Oracle Cloud Always Free — possible test VM, with important caveats

The current Always Free allowance for Ampere A1 is 1,500 OCPU-hours and 9,000 GB-hours per month, equivalent to 2 OCPUs and 12 GB RAM for a full month, plus 200 GB total block-volume storage and five volume backups. This is an ARM64 environment, not an x86 VPS.

Oracle may reclaim idle Always Free compute instances when, over a seven-day period, CPU utilization at the 95th percentile and network utilization are both below 20%; for A1, memory utilization below 20% is also part of the idle test. Capacity availability can vary by home region. Therefore:
- validate every .NET container image and native dependency for ARM64;
- do not depend on an Always Free VM as the only production host;
- keep independent PostgreSQL backups and a tested restore path;
- treat it as a useful zero-cost development/homologation candidate, not guaranteed permanent capacity.

## 5. Workload sizing and deployment architecture

The current 4-vCPU/8-GB/80–140-GB target is a **shortlist filter**, not a proven capacity requirement. No consolidated load test or production telemetry has yet established how much CPU, memory, storage or network the five projects will consume when deployed together.

Before sizing, build an inventory per project and per environment:

| Workload dimension | Evidence to collect |
|---|---|
| .NET services | Number of simultaneously running processes, idle/peak RSS, CPU during startup and steady-state requests |
| PostgreSQL | Database size, peak connections, shared buffers, cache hit ratio, write rate, backup size and restore time |
| Background work | Concurrent jobs, CPU/memory peaks, retry behavior and queue depth |
| Blazor / reverse proxy | Concurrent users, request rate, response size, TLS and static asset traffic |
| Docker | Image sizes, build cache, log growth, container restart policy and disk usage |
| Observability | Metrics/log retention, scrape interval, alerting and disk consumption |
| Recovery | RPO/RTO targets, off-server backup capacity, restore throughput and rollback time |

### Recommended logical layout for a first shared VPS pilot

- Reverse proxy and TLS ingress at the edge.
- Separate containers and resource limits for each independently deployable service.
- PostgreSQL isolated on a private Docker network, with a separate database and least-privilege role per project.
- No public database port; administrative access through a restricted tunnel or equivalent.
- Secrets injected at runtime from the deployment environment, not committed to Compose files or images.
- Off-server encrypted PostgreSQL backups, independent of provider snapshots.
- Centralized health checks, disk/CPU/memory alerts and bounded log retention.
- Immutable image tags tied to repository commit SHAs; deployment rollback to the previous known-good image set.
- A documented restore drill before production use.

One VPS remains a single failure domain. Container separation and per-project database roles improve isolation but do not provide host-level high availability. If the combined system becomes business-critical, split database and application compute or add a second failure domain rather than assuming that more containers create resilience.


### 5.1 Repository-derived workload inventory — 2026-12-25

This inventory was checked against the live implementation branches on 2026-12-25. It describes the current repository topology, not a production deployment plan. The exact branch heads below are the evidence anchors; where a project's own status document records an older implementation-validated SHA, that distinction is intentional.

| Project | Authoritative implementation reference | Current application workloads in its development topology | Database topology | Maturity / production gate |
|---|---|---|---|---|
| Rockpedia | `master` at [`4ae2a340`](https://github.com/marcosbrandi/Rockpedia/commit/4ae2a3403ceac3bc20a8997f87971069914ebd0b) | API + static Blazor Web (Nginx); Aspire builds both from Dockerfiles | One PostgreSQL server, two logical databases (`rockpedia`, `rockpedia-db`) | Product scope is substantial, but AppHost explicitly forces Development and documents unauthenticated mutation access in that mode. HML/PRD topology and browser/runtime validation remain separate gates. The old `dev/docker-compose.yml` only defines Adminer and is not a full deployment topology. |
| Auth-Gateway | `master` at [`979ea8ac`](https://github.com/marcosbrandi/Auth-Gateway/commit/979ea8ace769198ea5ef0eb4dd43a1aa72824cd7) | OIDC Issuer; BFF is a reusable library embedded by consumers, not a separate always-on service | One PostgreSQL database in its Development AppHost; a separate sample Compose database is for BFF sample/tests | Issuer and BFF are integrated, but the AppHost is explicitly localhost/Development-only. Package publication, consumer adoption, production key management, retention/telemetry, restore drills and issuer-side durable Back-Channel Logout delivery remain gates. |
| AI-Gateway | `integration/consolidated` at [`710d2d2e`](https://github.com/marcosbrandi/AI-Gateway/commit/710d2d2ed60320cc00cc3b0974ba1252c0e67c12); do not substitute `master` | API + static Admin UI (Nginx); a one-shot catalog-bootstrap container runs during deployment | One PostgreSQL database; production Compose topology exists for API, Admin, PostgreSQL and bootstrap | The implementation branch is distinct from `master`. Real credentialed upstream inference, Auth-Gateway browser-session cutover, integrated shared topology, migrations, backups/restore, HTTPS/DNS and production deployment remain open. |
| MusicHub | `master` at [`3782b643`](https://github.com/marcosbrandi/MusicHub/commit/3782b643de0628f1326ef2e9d52c25244577ca42) | API + Web under Aspire | One PostgreSQL server/database in Development AppHost | Roadmap is 4/27 criteria (14.8%); discovery contracts, provider adapters and runtime acceptance are not yet delivered. No production Docker image/topology was found in the current tree. |
| Sentinel | `master` at [`a71460b4`](https://github.com/marcosbrandi/Sentinel/commit/a71460b4b57eedcbce89c3f3dd05332fc9dbf0c7) | API + static Web (Nginx); separate Worker is planned but not yet in the current solution tree | One PostgreSQL server/database in Development AppHost | Roadmap estimates 10%; product use cases, marketplace scanning, Worker, adapters and production operations remain future work. AppHost forces Development and bypasses Auth-Gateway for scaffold validation; do not deploy it as-is. |

#### What the inventory means

- The current individual development topologies describe **nine application containers/processes** across the five projects: Rockpedia API/Web (2), Auth-Gateway Issuer (1), AI-Gateway API/Admin (2), MusicHub API/Web (2), and Sentinel API/Web (2). AI-Gateway's catalog bootstrap is a one-shot deployment task, not a permanently running service. Sentinel's Worker is planned and must be added to the future capacity model when implemented.
- Running each project's development database independently would create **five PostgreSQL server processes**. Rockpedia currently has two logical databases on its one server. A shared production PostgreSQL instance could instead host separate databases and least-privilege roles for each project (six logical databases if both Rockpedia databases are retained), but this consolidation has not yet been designed or validated. It also creates a shared database failure domain.
- The nine-application count is a topology count, not a resource measurement. Static Nginx-served Blazor assets are not equivalent to a continuously running server-side Blazor process. Likewise, Auth-Gateway's BFF library must not be counted as an independent service.
- Do not start all five AppHosts concurrently as if that were the production design. The current Rockpedia Codespaces guide explicitly says to stop one project's stack before starting another unless a documented integration test requires the dependency. A unified multi-project AppHost is still an integration deliverable, not an existing capability.
- Only AI-Gateway currently has a production-oriented Compose file in the inspected branches. Other AppHosts are development scaffolds and several explicitly force Development mode. Production capacity estimates must therefore be revisited when each project supplies its accepted deployment artifacts and runtime requirements.

### 5.2 Preliminary capacity envelope — hypothesis, not benchmark

The repository inventory supports a more cautious initial comparison than the earlier blanket 4-vCPU/8-GB filter:

| Resource | Budget-constrained pilot hypothesis | Safer combined-service starting hypothesis | Why this is not yet a sizing decision |
|---|---:|---:|---|
| CPU | 4 vCPU | 4–6 vCPU | Five APIs may be mostly idle, but concurrent catalog ingestion, AI requests and future marketplace scans can create bursts. VPS vCPU labels do not establish sustained CPU entitlement. |
| RAM | 8 GB | 16 GB | Five .NET APIs, PostgreSQL, OS, proxy, monitoring and future Worker compete for memory. The 8-GB option is a test floor, not an approved capacity. |
| Storage | 100 GB SSD/NVMe | 160–200 GB NVMe | Need actual PostgreSQL growth, container image sizes, logs and WAL measurements. Keep backups off-host; do not count provider snapshots as the only backup. |
| Network | 1 public IPv4, TLS ingress, private service network | Same, with documented egress allowance | Provider integrations require outbound HTTPS; verify bandwidth, transfer limits, DDoS scope and actual latency from Brazil. |

**Working hypothesis:** 4 vCPU / 8 GB RAM may support a low-traffic pilot after consolidating PostgreSQL and applying explicit per-container memory/CPU limits, but it is likely to leave little operational headroom. A 4–6 vCPU / 16 GB RAM class is a safer first combined-stack benchmark target. This is an engineering hypothesis derived from the number and type of services, not measured utilization and not a recommendation to buy a plan.

A 4-vCPU/8-GB provider should not be rejected solely on this estimate; it should be tested under the same load as a 16-GB candidate. Conversely, do not assume that 16 GB guarantees production readiness: CPU contention, disk latency, database growth, backups and recovery can be the actual bottlenecks.

### 5.3 Repeatable benchmark protocol

When a disposable test host is explicitly authorized, run the same test package on each finalist:

1. Pin each project to the exact repository SHA in the inventory (or a newer, recorded SHA after revalidation); build immutable images once and record their digests.
2. Use the same PostgreSQL major version, logical database layout, schema migrations, synthetic seed data and container resource limits on every host. Keep build workloads on GitHub-hosted runners; do not compile SDK images on the production candidate.
3. Start with health/readiness and migration checks, then execute isolated API smoke tests before the combined scenario.
4. Exercise representative workloads: Rockpedia catalog reads/search/pagination; Auth-Gateway issuer discovery/token/session paths using test clients; AI-Gateway catalog reads and mocked upstream inference before any credentialed provider test; MusicHub discovery against deterministic mock adapters until real adapters exist; Sentinel scheduled scans against mock marketplace responses until the Worker/adapters exist.
5. Run a 5-minute warm-up, 30-minute steady load and 10-minute burst; repeat each profile three times. Use the same external load generator and synthetic data for every provider. Initial concurrency levels: 5, 20 and 50 virtual users, stopping at the first sustained error or resource-saturation threshold.
6. Record p50/p95/p99 latency, throughput, HTTP error/timeout rate, CPU utilization and steal time, per-container RSS, PostgreSQL active connections/cache hit ratio, disk latency/IOPS/throughput, network transfer and restart/OOM events.
7. Run a separate database backup/restore and application rollback drill. Record backup duration/size, restore duration, data integrity and achieved RPO/RTO.
8. Publish raw logs, metrics, load scripts, seed version, image digests, provider/plan/region and exact start/end times with the results. A result without these controls is not comparable.

**Readiness exclusions:** real AI provider calls, OAuth callbacks, MusicHub live provider quotas and Sentinel marketplace access require their own approved credentials and provider-specific validation. Use mocks for the infrastructure benchmark; never expose production credentials or production data.

### 5.4 Current execution boundary

The next benchmark cannot honestly be completed by comparing GitHub Actions runner metrics with VPS metrics: the hosted runner is a build/test environment, not a substitute for the target server. GitHub Actions can build the pinned images, execute repeatable tests and act as an external load generator. Codespaces can provide interactive inspection, but it is not an always-on or provider-comparable benchmark host.

The user has not authorized a purchase or infrastructure change. Therefore this research step can establish the inventory, benchmark scripts and acceptance protocol, but must not create a paid VPS, alter DNS, migrate data, or change a running environment. The first provider-side benchmark must wait for explicit authorization of a disposable test environment and its cost ceiling.



### 5.5 Provider comparison aligned to the 16-GB sizing hypothesis

The repository-derived inventory makes the original 8-GB comparison incomplete. These plans are closer to the safer 16-GB benchmark envelope. Values are the provider's current published observations on 2026-12-25; they are not checkout quotes.

| Provider / plan | CPU / RAM | Storage | Published price | Billing / location | Main qualification |
|---|---:|---:|---:|---|---|
| **Contabo Cloud VPS 8** | 8 vCPU / 24 GB | 300 GB SSD or 150 GB NVMe | €15.50/month on monthly term (net) or €13.18/month on 24-month term (net) in Contabo's pricing help; product page currently displays €12.70/month for the 24-month offer | 24-month offer shown; region at checkout | 3 snapshots and 600 Mbit/s port. Official product and help pages currently show different price bases; confirm the final country/tax/term quote. |
| **OVHcloud VPS-4 (2027 range)** | 8 vCore / 24 GB | 200 GB NVMe | US$23.37/month before tax | Commitment options; current configurator reported no location available at lookup | Weekly backup included, 3 Gbit/s public bandwidth, DDoS protection and 1-click scaling. Region availability is an immediate blocker until confirmed. |
| **Hetzner Cloud CX43 — Cost-Optimized** | 8 vCPU shared / 16 GB | 160 GB NVMe | Official page did not expose a current price in the retrieved view and marked the plan unavailable | EU regions shown; availability currently unresolved | Keep only Hetzner Cloud (not Hetzner Web Hosting). The official page identifies 20 TB included traffic and hourly/monthly capped billing. Do not rely on third-party price aggregators as a confirmed quote. |
| **Nuvem Virtual BR-05** | 6 vCPU / 16 GB | 100 GB NVMe | R$0.308/hour, capped at R$184.99/month | São Paulo; hourly prepaid balance | Flexible for short benchmark windows; confirm current balance depletion/suspension policy and off-server backup options. |
| **Nuvits VPS 16 GB São Paulo** | 6 vCPU / 16 GB | 200 GB SSD/NVMe (product page describes 200 GB storage; catalog labels NVMe) | R$189.90/month | São Paulo; monthly, no commitment | 8 TB traffic and public IPv4; no native backup slots included. Confirm disk type on the final order and arrange independent backup. |
| **FTX VPS Pro** | 8 vCPU / 24 GB | 300 GB NVMe | R$199.90/month or R$1,999/year | Brazil support; annual option advertises two months free | Root access, managed setup and Portuguese support; backup optional. Obtain exact managed-support SLA and backup add-on price. |
| **Contabo Cloud VPS Plus 8** | 8 vCPU AMD EPYC / 24 GB | 450 GB NVMe | €28.00/month on 24-month term (net) | 24-month term; region at checkout | Higher-performance tier and larger NVMe, but nearly double the standard Cloud VPS 8 price. Evaluate only if the standard VPS CPU/disk benchmark is insufficient. |

#### What this changes

- The 16-GB hypothesis does **not** force a high-cost Brazil plan. Contabo Cloud VPS 8 is an inexpensive 24-GB international candidate on a long commitment, but its 24-month cash commitment and regional latency must be considered. Its monthly contract price is materially higher than the 24-month effective price.
- FTX VPS Pro is unusually close in price to Nuvits 16 GB São Paulo while advertising 8 vCPU, 24 GB RAM and 300 GB NVMe. Its value depends on whether the “managed” scope and optional backup are meaningful and contractually clear.
- Nuvem Virtual BR-05 is slightly cheaper than Nuvits 16 GB and bills hourly, but offers 100 GB NVMe rather than 200 GB and has prepaid-balance operational caveats. It may be useful for a short-lived test host.
- OVHcloud VPS-4 has an attractive feature set, but the current configurator's lack of available location means it is not a usable finalist until a region can actually be selected.
- Hetzner Cloud remains in the study because it was previously requested as a cloud VPS alternative. Its Cost-Optimized CX43 page currently marks the product unavailable; no current official checkout price was verified. Hetzner Web Hosting remains excluded.
- Contabo Cloud VPS Plus 8 is a distinct performance tier. Do not merge it with the standard shared-resource Cloud VPS line in rankings.

### 5.6 Current shortlist after sizing review

For the next identical-load benchmark, compare at least one lower-cost 8-GB host against two 16–24-GB candidates:

1. **Budget floor:** Contabo Cloud VPS 4 or Nuvem Virtual BR-04.
2. **Brazil 16–24 GB:** FTX VPS Pro, Nuvem Virtual BR-05 and/or Nuvits VPS 16 GB São Paulo.
3. **International 16–24 GB:** Contabo Cloud VPS 8 and OVHcloud VPS-4 if a suitable region is available.
4. **Cloud reference:** Hetzner Cloud CX43 only after official availability and checkout pricing are confirmed.

This is a test matrix, not a provider ranking or purchase recommendation. Keep the same benchmark image digests, database seed, load generator, test duration and measurement set across every host.


## 6. Updated evaluation gates

No provider should be promoted to “selected” until the following evidence exists:

1. **Commercial:** live checkout screenshot/record, native currency, taxes, setup fee, initial term, upfront total, renewal price, cancellation/refund and payment methods.
2. **Location:** exact data center and measured latency from Brazil to the server and between the server and any managed database.
3. **Compute:** virtualization type, CPU model, vCPU sharing/steal policy, sustained benchmark and throttling policy.
4. **Storage:** SSD/NVMe type, usable capacity, IOPS/throughput evidence, snapshot schedule and restore cost.
5. **Network:** included outbound transfer, port speed, fair-use rules, DDoS scope, IPv4 cost and firewall capabilities.
6. **Operations:** root access, rescue console, API/automation, support hours, incident response and upgrade/downgrade process.
7. **Security:** patch responsibility, access controls, private networking, backup encryption and provider data-processing terms.
8. **Recovery:** independent backup, restore test, documented RPO/RTO and a successful rollback rehearsal.
9. **Workload fit:** run the same containerized benchmark and application test suite on every finalist using the same image SHAs, database seed, load profile and duration.
10. **Portability:** demonstrate that the deployment can move to another provider using Docker images, Compose/configuration, secrets re-provisioning and database backup/restore without application-code changes.

## 7. Revised research shortlist and next priorities

Do not publish a single winner yet. Prioritize evidence collection in this order:

1. **OVHcloud VPS-2** — obtain a live tax-inclusive quote and confirm whether a suitable region is available; its published 4-vCore/8-GB/NVMe/weekly-backup bundle is compelling.
2. **Contabo Cloud VPS 4** — obtain a fresh monthly and 24-month checkout quote, distinguish VAT and setup, and confirm traffic terms for the chosen location.
3. **Nuvem Virtual BR-04** — verify hourly charging, monthly cap, balance suspension/termination, snapshots and disk performance; useful Brazil-based option.
4. **FTX VPS Start** — obtain written scope for managed setup/support and quote optional backups; compare total cost with unmanaged alternatives.
5. **Nuvits VPS 8 GB São Paulo versus Germany** — benchmark latency and price premium from Brazil; verify backup/snapshot availability on the exact plan.
6. **netcup VPS 1000 G12.5** — compare its 12-month commitment and renewal with the more flexible options.
7. **SmarterASP.NET V61A Linux VPS** — resolve the 150-GB NVMe versus 200-GB SSD discrepancy and verify renewal/CPU allocation; do not confuse it with shared hosting.
8. **Oracle Cloud Always Free A1** — test ARM64 container compatibility and availability for non-production homologation.
9. **GitHub Actions + Codespaces** — implement a minimal multi-repo homologation workflow and compare the real monthly usage against a temporary VPS.
10. **Render / Fly.io / Railway** — keep as managed alternatives only if the operational value justifies their higher full-stack bill.

### Provisional architectural direction

- **Automated CI:** GitHub Actions with hosted runners and disposable PostgreSQL service containers.
- **Interactive homologation:** Codespaces on demand; Oracle A1 as an optional longer-lived ARM64 test VM after compatibility checks.
- **Persistent shared hosting:** self-managed Linux VPS remains the cost-oriented baseline for comparison; no final provider selected.
- **Database recovery:** independent off-server PostgreSQL backups and restore tests regardless of provider.
- **Production decision:** deferred until the combined workload is measured and the finalist providers pass the commercial, performance, security and recovery gates.

## 8. Sources for the 2026-12-25 market update

### Provider pricing and specifications
- [Contabo pricing](https://contabo.com/pt/pricing/)
- [Contabo contract terms and net prices](https://help.contabo.com/en/support/solutions/articles/103000428079-contabo-cloud-server-pricing-overview)
- [Hetzner Cloud Cost-Optimized](https://www.hetzner.com/cloud/cost-optimized/) — cloud VPS only; current CX43 availability must be reconfirmed
- [OVHcloud VPS configurator](https://www.ovhcloud.com/en/vps/configurator/)
- [netcup VPS pricing](https://www.netcup.com/en/server/vps)
- [Nuvits VPS 8 GB — Germany](https://nuvits.net/vps/vps-8-gb)
- [Nuvits VPS 8 GB — São Paulo](https://nuvits.net/vps/vps-8-gb-sao-paulo)
- [Nuvits VPS 16 GB — São Paulo](https://nuvits.net/vps/vps-16-gb-sao-paulo)
- [Nuvits Brazil VPS overview](https://nuvits.net/vps-brasil)
- [Nuvem Virtual plans](https://nuvemvirtual.com.br/planos) — includes BR-05 16-GB option
- [FTX Cloud VPS](https://cloud.ftxbrasil.com/) — includes VPS Pro 24-GB option
- [SmarterASP.NET Linux VPS product page](https://www.smarterasp.net/vps_linux)
- [SmarterASP.NET Linux VPS storage and feature article](https://www.smarterasp.net/support/kb/a2323/why-choose-linux-vps-over-nextcloud-hosting.aspx)
- [Amazon Lightsail bundles](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-bundles.html)
- [Amazon Lightsail regions](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-regions-and-availability-zones-in-amazon-lightsail.html)

### Managed platforms and test infrastructure
- [Render pricing](https://render.com/pricing)
- [Render free service limitations](https://render.com/docs/free)
- [Fly.io pricing](https://fly.io/pricing/)
- [Railway pricing](https://docs.railway.com/pricing)
- [GitHub product usage included by plan](https://docs.github.com/en/billing/reference/product-usage-included)
- [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [GitHub Codespaces billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)
- [GitHub Codespaces lifecycle](https://docs.github.com/en/codespaces/about-codespaces/understanding-the-codespace-lifecycle)
- [Oracle Always Free resources](https://docs.oracle.com/pt-br/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm)

### Currency reference
- [Banco Central do Brasil — PTAX and currency conversion](https://www.bcb.gov.br/estabilidadefinanceira/cotacoesmoedas) — selling rates for 2026-12-24.

**Review date:** 2026-12-25  
**Status:** research only; no provider selected, no account created, no infrastructure provisioned and no purchase authorized.


---

# Provider due diligence — 2026-12-25

> This section is the current detailed comparison. Provider prices are public observations, not binding checkout quotes. Currency conversions use BCB PTAX selling rates on 2026-12-24: EUR/BRL 6.0765 and USD/BRL 5.6779. Converted BRL values are arithmetic reference only and exclude card FX spread, IOF, taxes not already included, and payment fees. For Contabo, net prices exclude VAT and final tax treatment depends on the billing country/customer type. The checkout amount is binding.

## 1. Contabo — strongest price/capacity proposition, with a benchmark gate

Contabo's current portfolio separates low-cost **Core VPS** from **Performance VPS**. Both use KVM and shared vCPU resources; the Core line spans multiple CPU generations, while Performance uses newer AMD EPYC CPUs and PCIe Gen 4 NVMe. RAM is a fixed allocation. The advertised vCPU count must not be interpreted as dedicated physical cores.

| Plan | CPU / RAM | Storage | Port | Published price basis | BRL illustration |
|---|---:|---:|---:|---:|---:|
| Cloud VPS 6 (Core) | 6 vCPU / 12 GB | 200 GB SSD or 100 GB NVMe | 300 Mbit/s | €8.30 monthly; €7.06 on 24 months (net pricing help) | R$50.43 monthly |
| **Cloud VPS 8 (Core)** | **8 vCPU / 24 GB** | **300 GB SSD or 150 GB NVMe** | **600 Mbit/s** | **€15.50 monthly; €13.18 on 24 months (net pricing help)** | **R$94.19 monthly; R$80.08 24-month equivalent** |
| Cloud VPS Plus 8 (Performance) | 8 vCPU / 24 GB AMD EPYC | 450 GB PCIe Gen 4 NVMe | 1 Gbit/s | €35 monthly; €28 on 24 months | R$212.68 monthly; R$170.14 24-month equivalent |

**Pricing discrepancy:** the public product page currently shows Cloud VPS 8 at €12.70/month for the 24-month offer, while the official pricing help lists €13.18 net for that term. Do not silently reconcile these values. Confirm the exact billing currency, tax basis, term, renewal price and amount due at checkout. The €12.70 page figure converts to about R$77.17 before any unlisted payment costs; the €13.18 help-center net figure converts to about R$80.08.

**Snapshots and backups**
- Core VPS 8 includes three snapshot slots; Performance VPS includes five. Contabo says snapshots are disk images retained for 30 days.
- Optional Auto Backup is separate from snapshots: one daily off-server backup, up to 10 retained backups, each no older than 10 days. Its price must be captured at checkout.
- A snapshot or provider backup is not a substitute for PostgreSQL-native backups copied to an independently controlled storage account.

**Network and locations**
- The published port speed is a port ceiling, not guaranteed sustained throughput. Contabo's terms promise 99.9% annual average physical connectivity, subject to exclusions; they do not promise application uptime or a specific throughput for each VPS.
- There is no Brazil region in the current documented footprint. The US East site is Carlstadt, New Jersey; US Central is St. Louis; US West is Seattle/Tukwila. The control panel shows expected latency per region. Test each available US/EU option from the actual user networks before selecting.
- Contabo's traffic is subject to its fair-use/location terms. Do not interpret “unlimited” as an unconditional bandwidth guarantee.

**Operational evidence and risk**
- The official product documentation exposes API, CLI, cloud-init, SSH-key injection, firewall, rescue console, snapshots and region migration. These are useful for infrastructure-as-code and GitHub Actions deployment.
- The official terms' 99.9% figure is for physical connectivity. Network throughput can be limited by shared network components.
- Trustpilot currently shows a large review sample and a high aggregate score, but also a visible minority of one-star reviews. Recent complaints include CPU steal, network instability and delayed support. These are anecdotal/self-selected reports, not a benchmark; they justify measuring CPU steal and network stability rather than assuming either poor or excellent performance.

**Assessment:** Cloud VPS 8 Core is the best current cost/capacity candidate for our consolidated low-to-medium traffic stack. Its 24 GB RAM gives useful headroom at a low price. The 150 GB NVMe option is materially smaller than the 300 GB SSD option, so confirm the exact storage selection. Cloud VPS Plus 8 is a possible performance upgrade, not the default choice: compare it against Core with the same PostgreSQL and .NET workload before paying over twice as much.

Primary sources: [Contabo pricing help](https://help.contabo.com/en/support/solutions/articles/103000428079-contabo-cloud-server-pricing-overview), [Contabo public pricing](https://contabo.com/pt/pricing/), [VPS technical documentation](https://docs.contabo.com/docs/servers-hosting/vps/), [Auto Backup documentation](https://docs.contabo.com/docs/servers-hosting/vps-auto-backup/), [terms](https://contabo.com/pt/legal/terms-and-conditions), [US locations](https://contabo.com/pt/locations/united-states), [Trustpilot review profile](https://www.trustpilot.com/review/contabo.com).

## 2. Brazil-located VPS candidates

| Provider / plan | Resources | Price | Backup / support | Main qualification |
|---|---|---:|---|---|
| **FTX VPS Pro** | 8 vCPU, 24 GB, 300 GB NVMe, dedicated IP | **R$199.90/month**; R$1,999/year | Backup optional; Portuguese support; managed setup; Pro advertises priority support | Exact datacenter, SLA, backup price/retention and meaning of “managed” need written confirmation |
| **Nuvits VPS 16 GB São Paulo** | 6 vCPU, 16 GB, 200 GB NVMe, 8 TB traffic | **R$189.90/month** | Snapshots/firewall/alerts advertised for SP hardware; no automatic off-server backup | Good local-latency candidate; run independent backup and restore |
| **Nuvits VPS 24 GB São Paulo** | 8 vCPU, 24 GB, 260 GB NVMe | **R$279.90/month** | Same local VPS product family; verify exact included snapshot/alert policy at checkout | More expensive than FTX Pro; useful only if measured local performance/support justifies premium |
| **Nuvem Virtual BR-05** | 6 vCPU, 16 GB, 100 GB NVMe, up to 500 Mbps | **R$0.308/hour, capped at R$184.99/month** | Optional daily off-server backup: seven latest copies, 20% of monthly plan price (about R$37/month at cap; minimum R$5); unmanaged | Prepaid balance model: zero balance suspends VPS; after five days suspended, VPS may be permanently terminated and data deleted |

### FTX — attractive specification, incomplete due diligence

FTX's public plan page advertises VPS Start (4/8/100 NVMe) at R$79.90, Plus (6/12/200 NVMe) at R$119.90 and Pro (8/24/300 NVMe) at R$199.90. The site advertises root access, a panel, setup assistance, support in Portuguese and optional backup. The service description also markets a separate managed IT offering; do not assume that “managed setup” means continuous OS patching, monitoring, incident response or database administration.

The brand's public VPS material does not yet establish a detailed VPS SLA, exact datacenter operator/location, backup retention/restore terms, CPU model/virtualization policy, traffic allowance, or scope/response time for managed support. The corporate entity found in public business records was registered in November 2025; this is a due-diligence signal to request references and service history, not proof of poor service.

**Assessment:** FTX Pro is the closest domestic 24-GB alternative to Contabo's Core VPS 8. It costs more in BRL but may win on latency, local support and operational assistance. Keep it on the shortlist pending written answers and a short benchmark.

Sources: [FTX VPS plans](https://cloud.ftxbrasil.com/), [FTX services](https://ftxbrasil.com/servicos.html), [public company registration data](https://casadosdados.com.br/solucao/cnpj/ftx-solucoes-brasil-ltda-63627168000141).

### Nuvits — improved São Paulo offer

The current São Paulo catalogue now lists hardware located in São Paulo, monthly BRL billing without a minimum commitment, IPv4, firewall, snapshots and alerts. The 16-GB plan is listed as 6 vCPU / 16 GB / 200 GB NVMe for R$189.90; the 24-GB plan is 8 vCPU / 24 GB / 260 GB NVMe for R$279.90. This supersedes the older product description that called the 16-GB disk SSD. Nuvits' separate backup policy says current plans do not include automatic backups; snapshots should not be mistaken for independent backups. It offers a seven-day consumer withdrawal period.

**Assessment:** the 16-GB plan is a credible domestic comparison to the earlier 16-GB benchmark hypothesis. The 24-GB plan is a domestic capacity alternative but is materially more expensive than FTX Pro. Its São Paulo region may materially reduce round-trip latency for Brazilian users; measure it rather than assume.

Sources: [Nuvits São Paulo VPS catalogue](https://nuvits.net/vps), [Nuvits backup policy](https://nuvits.net/backups), [terms](https://nuvits.net/termos).

### Nuvem Virtual — good hourly control, prepaid-account risk

BR-05 offers 6 vCPU / 16 GB / 100 GB NVMe in São Paulo at R$0.308/hour, capped at R$184.99 per month. Optional daily backup retains the seven latest copies and costs 20% of the plan's monthly price (approximately R$37/month at the cap). The provider's FAQ states a 99.9% network-availability target, up to 500 Mbps per VPS, and a shared 1-Gbps physical-node link. It is unmanaged: the customer owns OS, software and application operations.

Nuvem Virtual is a brand of Vitt Host. Its terms identify the infrastructure used for new Brazil VPS orders since 2026-09-27 as Ascenty/SERVLA. The terms also state that if prepaid balance reaches zero, VPSs are suspended; if not recharged, the VPS may be permanently terminated five days after suspension. Backup also stops when the account has no balance.

**Assessment:** useful for temporary benchmark runs because of hourly billing and a monthly cap. For production, automatic balance monitoring/recharge and independent backups would be mandatory. The low storage capacity (100 GB) is another constraint.

Sources: [plans](https://nuvemvirtual.com.br/planos), [FAQ](https://nuvemvirtual.com.br/faq), [terms](https://nuvemvirtual.com.br/termos), [privacy/company identity](https://nuvemvirtual.com.br/privacidade).

## 3. International alternatives

| Provider / plan | Resources | Published price | Backup / location | Assessment |
|---|---|---:|---|---|
| **netcup VPS 2000 G12.5** | 8 vCore, 16 GB ECC RAM, 256 GB SSD | €22.89/month on 24-month term (about R$139.07); €30.96/month for one-month special configuration | Daily backup optional €7/month; seven backups; Europe default, US location may cost extra; 2.5-Gbit/s port | Strong 16-GB alternative, but long commitment and backup increase total cost |
| **OVHcloud VPS-4 2027** | 8 vCore, 24 GB, 200 GB NVMe, 3 Gbit/s | €19.96/month excluding tax (about R$121.28 before tax) | Weekly backup included; current configurator location availability varies and may show none | Excellent specification on paper; do not shortlist as purchasable until target region is selectable at checkout |
| **Hetzner Cloud CX43 Cost-Optimized** | 8 vCPU, 16 GB, 160 GB NVMe, 20 TB traffic in EU | Current price not exposed while unavailable | EU locations; currently marked unavailable | Keep as a watchlist option only; not a current purchasable comparison |
| **SmarterASP.NET Linux VPS V61C** | 8 cores, 24 GB; storage descriptions conflict (600 GB SSD on plan page vs 400 GB NVMe / 800 GB SSD in KB) | US$89.95/month (about R$510.73) | Root, snapshots, multiple regions and support advertised; exact VPS SLA requires confirmation | Poor price/capacity versus Contabo; resolve storage contradiction and SLA scope before considering |
| **Amazon Lightsail 16 GB** | 4 vCPU, 16 GB, 320 GB SSD, 6 TB transfer | US$84/month (about R$477) | AWS regions, hourly billing capped monthly; snapshots US$0.05/GB-month | Predictable AWS product but far more expensive for equivalent capacity |

### netcup

The 24-month VPS 2000 G12.5 configuration lists 8 vCore, 16 GB ECC RAM, 256 GB SSD and traffic flat rate at €22.89/month including the selected German VAT display. The one-month special configuration is €30.96/month. A daily backup add-on costs €7/month and retains the last seven backups. The provider states that if average traffic over the last 24 hours exceeds 2 TB, temporary throttling to 200 Mbps applies. VPS plans do not include the dedicated CPU cores and satisfaction/availability guarantees offered on some root-server products.

**Assessment:** technically credible and more storage-efficient than Contabo Core's NVMe option, but it costs more while providing 8 GB less RAM and requires a 24-month term for the lower price. Add backup and optional US-region surcharge before comparison.

Sources: [VPS catalogue](https://www.netcup.com/en/server/vps), [VPS 2000 G12.5 24-month configuration](https://www.netcup.com/en/server/vps/vps-2000-g12.5-iv-24m-eu), [automatic backup](https://www.netcup.com/en/helpcenter/documentation/server/automatic-backup).

### OVHcloud

The VPS-4 2027 product lists 8 vCore, 24 GB RAM, 200 GB NVMe, unlimited traffic at 3 Gbit/s and weekly backup. The displayed starting price is €19.96/month excluding tax in the Portuguese configurator (another locale displays US$23.37). However, the region selector is inconsistent across public sessions and has shown no location available for the selected configuration; another session exposed only limited locations.

**Assessment:** do not treat the headline price as an available offer for Brazil until a real target region and checkout are confirmed. If a suitable North American or European location becomes available, it is a serious alternative to Contabo Core 8.

Sources: [OVHcloud Portuguese configurator](https://www.ovhcloud.com/pt/vps/configurator/?planCode=vps-2025-model4), [worldwide configurator](https://www.ovhcloud.com/en/vps/configurator/?planCode=vps-2025-model4).

### Hetzner

The CX43 Cost-Optimized configuration is listed as 8 vCPU / 16 GB / 160 GB NVMe, with 20 TB included EU traffic, but the product page currently marks it unavailable. The current page does not expose a reliable purchasable price. Keep it on a watchlist and re-check availability; do not reuse old aggregator prices or old CX33/CX43 quotes.

Source: [Hetzner Cost-Optimized Cloud](https://www.hetzner.com/cloud/cost-optimized/).

### SmarterASP.NET Linux VPS

The current Linux VPS page lists V61A (4 cores/8 GB) at US$49.95, V61B (6/12) at US$69.95, V61C (8/24) at US$89.95 and V61D (12/48) at US$129.95 per month. It advertises root, NVMe/SSD choices, snapshots, unlimited bandwidth, DDoS protection and multiple global regions. However, its own VPS page and knowledge-base article disagree about the disk capacity/type for some plans. The general SmarterASP SLA states that its 99.9% credit arrangement applies to Shared/Semi Hosting only; it must not be assumed to cover VPS. Its terms also say VPS/Cloud/Dedicated data may be destroyed five days after account expiration.

**Assessment:** the Linux VPS is a separate product from the attractive shared Windows ASP.NET hosting. At the listed price, V61C is roughly R$511/month, so it does not compete with Contabo on price/capacity. The shared Windows hosting remains a separate non-VPS candidate and must be evaluated against IIS/process/database constraints.

Sources: [Linux VPS plans](https://www.smarterasp.net/vps_linux/), [VPS support article](https://www.smarterasp.net/support/kb/a2323/why-choose-linux-vps-over-nextcloud-hosting.aspx), [SLA](https://www.smarterasp.net/sla/), [terms](https://www.smarterasp.net/tos).

### Amazon Lightsail

The public bundle for 16 GB is US$84/month with 4 vCPU, 320 GB SSD and 6 TB transfer; 32 GB is US$164/month with 8 vCPU, 640 GB SSD and 7 TB transfer. Plans bill hourly up to the monthly cap, but instances continue to accrue charges while stopped until deleted. Snapshots cost US$0.05/GB-month; seven automatic snapshots are retained.

**Assessment:** a simple, predictable AWS VPS with mature tooling, but the 16-GB configuration is approximately R$477/month before payment costs. It is not price-competitive with Contabo, FTX or local providers for this workload. It may still make sense if AWS integration, region choice or managed surrounding services become more important than raw VPS cost.

Sources: [Lightsail pricing](https://aws.amazon.com/pt/lightsail/pricing/), [bundles](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-bundles.html), [billing](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-frequently-asked-questions-faq-billing-and-account-management.html), [snapshots](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-faq-snapshots.html).

## 4. Managed platforms are not VPS price comparators

### SmarterASP.NET shared ASP.NET hosting — promising app-host candidate, not a VPS

This is a separate product from SmarterASP.NET's Linux VPS and must be evaluated on its own merits. The current Windows shared-hosting catalogue advertises .NET 11 and PostgreSQL 18, with remote database connectivity and provider-managed backup/restore features. The published renewal-equivalent prices and resource allocations are:

| Shared plan | Renewal-equivalent price | Dedicated application-pool allocation | PostgreSQL storage | Site/IIS entries | Scheduled tasks |
|---|---:|---:|---:|---:|---|
| .NET Basic (W500) | US$2.95/month | 256 MB | 1 GB | 1 | Not included |
| .NET Advance (W1000) | US$4.95/month | 512 MB | 3 GB | 6 | Not included |
| .NET Premium (W1050) | US$7.95/month | 3 GB | 10 GB | Unlimited | Included |

The page also lists multiple application pools only on Premium, WebSockets on all three paid tiers, GitHub deployment, free Let's Encrypt SSL and 200 concurrent connections on Basic/Advance versus "unlimited" on Premium. The provider's FAQ says shared hosting is paid quarterly or annually, even though the comparison table expresses a monthly equivalent. Promotional prices are lower but should not be used as the renewal baseline. The official site currently advertises a 60-day trial; a trial is an evaluation opportunity, not proof of production suitability.

**Why it is attractive:** at roughly US$7.95/month before foreign-exchange costs and applicable taxes, Premium could be materially cheaper than a VPS for a single low-traffic .NET application. It includes managed PostgreSQL and Windows/IIS operations, so the customer does not administer an operating system, Docker host, database server or reverse proxy. The plan advertises unlimited site entries and multiple app pools, making it worth testing whether more than one ecosystem application can be hosted under one account.

**Constraints that matter to this ecosystem:**

- The published Premium limits are 3 GB for the application-pool allocation and 10 GB of PostgreSQL storage. It is not a published 3-GB-per-service guarantee; obtain written clarification on whether memory is shared across pools/account, how many PostgreSQL databases and users are allowed, and whether the storage quota is aggregate.
- The provider lists WebSockets, but that does not prove that the Rockpedia SSE endpoint can hold connections open indefinitely. The published material reviewed here does not state SSE/HTTP streaming maximum duration, idle timeout, concurrent-stream limits, or whether intermediaries buffer streamed responses. Those must be tested with the actual Blazor/API application and confirmed by support.
- Scheduled tasks are available only on Premium and higher. The documented basic scheduler has a default quota of three tasks, a minimum 15-minute interval, and invokes a URL using HTTP GET. The provider's dedicated-task add-on also calls a URL; neither is equivalent to a continuously running .NET Worker Service. The lifecycle and restart behavior of an always-on `BackgroundService` hosted inside the web process are not documented sufficiently for our ingestion/worker workloads.
- The Terms of Service prohibit excessive CPU use and allow resource restrictions when usage regularly reaches stated capacity limits. "Unlimited" disk/bandwidth must not be interpreted as unrestricted use. The provider's policy specifically excludes using shared hosting as general file storage/backups and may restrict large numbers of uploaded media files. Rockpedia's cover/artwork storage therefore needs written acceptance and a tested storage/backup plan.
- Daily backups are advertised for shared hosting, but the Terms say shared/semi-dedicated daily backups are not guaranteed and the customer remains responsible for backups. Maintain independent database exports and a tested restore path.
- The published regions are US, Europe, Asia, UK and Australia; no Brazil region is listed. Measure latency from Brazilian users, especially for database-backed APIs and persistent live-update connections.
- The shared plan is not advertised as a root-controlled Docker host. It cannot be assumed to run the proposed Docker Compose + Caddy + PostgreSQL + separate worker topology. That topology remains a VPS design.

**Assessment:** keep SmarterASP.NET Premium on the shortlist as a low-cost managed-hosting experiment, particularly for a standalone Rockpedia Web/API deployment if it passes the live-stream, image-storage and background-processing gates. Do not yet treat it as a proven host for the whole ecosystem or as a direct replacement for the one-VPS topology. A realistic trial should deploy the real .NET 11 API and Blazor Web assets, connect to PostgreSQL, hold several SSE clients open through the provider's front end, exercise reconnect after app-pool recycle, test any required worker pattern, upload representative catalog images, and export/restore the database. No paid plan or trial account has been created.

### SmarterASP.NET semi-dedicated ASP.NET hosting — higher resources, unresolved PostgreSQL fit

Semi-dedicated is a third product category between shared hosting and a root-controlled VPS. SmarterASP.NET says each server has only 5–10 customers. Its current page lists four Windows/IIS plans with isolated application-pool allocations of 3, 6, 9 and 12 GB, multiple application pools, scheduled tasks, unlimited concurrent connections, static IP and automatic backup. The site/IIS-entry counts are 3, 6, 12 and unlimited respectively. Current holiday-discount display prices are US$17.97, US$29.97, US$47.97 and US$77.97 per month; an earlier official plan capture listed standard prices of US$29.95, US$49.95, US$79.95 and US$129.95. Treat the current promotion as temporary and verify the exact term and renewal amount at checkout.

**Critical PostgreSQL uncertainty:** the semi-dedicated plan matrix lists MSSQL and MySQL storage, but does not show a PostgreSQL row. The separate PostgreSQL hosting page says PostgreSQL is available on all hosting plans. This is a direct documentation inconsistency, not proof that PostgreSQL is unavailable. Before considering semi-dedicated, obtain written confirmation of PostgreSQL 18 support, included database count, aggregate storage, connection limits, remote access, backup/restore and whether the service is on the same plan or separately billed.

The plan is materially more capable than shared Premium on paper, especially the 6–12 GB application-pool tiers and scheduler inclusion. However, the public scheduler description does not specify semi-dedicated interval/quota or establish support for a continuously running .NET Worker Service. Scheduled URL invocations must not be treated as a durable queue worker. The offering is still managed IIS hosting, not an advertised Docker/root environment, so it cannot run the proposed Compose/Caddy/PostgreSQL topology as-is.

**Assessment:** keep semi-dedicated as a conditional managed-IIS alternative if shared Premium fails resource tests and the provider confirms PostgreSQL. It is not currently the cost leader: even the promotional Semi Basic is about US$18/month, and higher tiers exceed the published Contabo VPS 8 monthly net price by a wide margin. Semi Ultimate's unlimited site entries and 12-GB application-pool allocation could fit multiple web apps, but its price and PostgreSQL uncertainty make it a secondary option rather than the baseline.

Sources: [semi-dedicated plan matrix](https://www.smarterasp.net/semi_dedi/), [PostgreSQL hosting](https://www.smarterasp.net/postgresql_hosting), [shared-hosting FAQ and payment terms](https://www.smarterasp.net/faq), [semi-dedicated plan checkout](https://www.smarterasp.net/signup?plantype=480).


**Questions for SmarterASP support before relying on the plan:**

1. Is the 3-GB Premium memory allocation per application pool, per site, or shared by the account? What CPU quota, sustained CPU policy, process count and request/connection limits apply?
2. How many PostgreSQL 18 databases and scoped users are included, and is the 10-GB quota aggregate across them? What are connection limits, backup retention and restore guarantees?
3. Are ASP.NET Core SSE responses supported end-to-end through IIS/proxies without buffering? What are maximum response duration, idle timeout, concurrent long-lived HTTP streams and disconnect policies?
4. Can a .NET 11 `BackgroundService` remain continuously active, or is the web process subject to idle shutdown/recycling? What supported mechanism is available for a persistent queue worker?
5. Are Rockpedia-style user-uploaded cover images and other catalog artwork permitted under the shared-hosting acceptable-use policy? What are file-count and per-file limits?
6. Which region would host the account, and can the trial be provisioned in that same region so latency and stream behavior are representative?

Sources: [ASP.NET hosting plans and resource table](https://www.smarterasp.net/hosting_plans), [.NET 11 hosting](https://www.smarterasp.net/asp.net_core_hosting), [PostgreSQL hosting](https://www.smarterasp.net/postgresql_hosting), [scheduled-task limits](https://www.smarterasp.net/support/kb/a2385/how-to-schedule-a-task.aspx), [FAQ/payment terms](https://www.smarterasp.net/faq), [Terms of Service](https://www.smarterasp.net/tos), [unlimited-use policy](https://www.smarterasp.net/unlimited_policy).

Render, Fly.io and Railway should remain separate from VPS rankings. For example, Fly.io currently lists a 24-GB performance machine at about US$396/month before persistent volumes and South America egress; Render's managed PostgreSQL alone lists 16 GB at US$160/month (2 CPU) or US$200/month (4 CPU), before the application services. These services may reduce operations work, but their resource-level bill is far above a single Contabo VPS. Compare them only as a full managed-stack cost, including each app, database, storage, egress, backups and environments.

Sources: [Fly.io pricing](https://fly.io/pricing/), [Render pricing](https://render.com/pricing).

## 5. Updated shortlist and decision

1. **Price/capacity leader — Contabo Cloud VPS 8 Core:** 8 shared vCPU / 24 GB RAM / 300 GB SSD (or 150 GB NVMe), at €15.50 monthly net according to the pricing help. It is the strongest initial candidate for a consolidated low-to-medium traffic workload. Verify final checkout price, exact storage variant and available region.
2. **Brazil 24-GB alternative — FTX VPS Pro:** 8 vCPU / 24 GB / 300 GB NVMe at R$199.90. Keep conditional on written SLA, location, backup and managed-support answers.
3. **Brazil 16-GB alternative — Nuvits São Paulo:** 6 vCPU / 16 GB / 200 GB NVMe at R$189.90, with local region and snapshots; provide independent backups.
4. **Hourly domestic benchmark option — Nuvem Virtual BR-05:** 6 vCPU / 16 GB / 100 GB NVMe up to R$184.99/month, plus optional backup. Its prepaid suspension/termination rules make balance automation and off-provider backups essential.
5. **International 16-GB alternative — netcup VPS 2000 G12.5:** €22.89/month on 24 months, plus optional backup and possible location surcharge.
6. **Conditional watchlist — OVH VPS-4 and Hetzner CX43:** excellent paper specifications, but availability/region or current price is not sufficiently confirmed.
7. **Not price-competitive as VPS — SmarterASP Linux VPS and Lightsail:** keep only if support, region or ecosystem integration provides a measured benefit.

### Core vs Performance decision

Do not confuse the cheapest plan with the fastest plan. The first benchmark should compare:
- Contabo Cloud VPS 8 Core, using the exact SSD/NVMe variant available at checkout;
- Contabo Cloud VPS Plus 8 Performance, using AMD EPYC and NVMe;
- one Brazil-located 16–24 GB alternative (FTX Pro or Nuvits 16 GB).

Run identical pinned container images, PostgreSQL version and seeded dataset. Record CPU model, steal time, sustained CPU throughput, disk read/write latency and IOPS, PostgreSQL query latency, p95/p99 API latency, memory pressure, network RTT/jitter/loss, restart/OOM behavior and backup restore time. Repeat at different times of day. A short synthetic benchmark is not sufficient; use the repository's combined-workload protocol.

### Questions to close before any purchase

**Contabo**
- Exact checkout amount and tax treatment for Brazil; monthly versus 24-month prepayment and post-term renewal price.
- Exact region available and measured RTT from Aguaí/São Paulo user networks.
- Whether Cloud VPS 8 storage selection is 300 GB SSD or 150 GB NVMe for the exact offer.
- Auto Backup add-on price, backup location, retention and restore process.
- CPU model/family for the allocated host and whether a test period/refund applies to this VPS product.

**FTX**
- Contracting legal entity and exact datacenter operator/address/region.
- Written SLA and service credits, incident response channel and support hours.
- CPU model/virtualization and resource allocation; bandwidth/traffic allowance.
- Backup price, retention, restore objectives and whether PostgreSQL-consistent backups are supported.
- What is included in managed setup versus ongoing management, patching, monitoring and recovery.
- Company references and operating history for VPS hosting.

**Nuvits / Nuvem Virtual**
- Confirm CPU model, storage performance, snapshot retention and actual backup restoration process.
- Nuvem: configure prepaid-balance alerts/automatic recharge and confirm recovery window before any production use.
- Nuvits: confirm the São Paulo 16-GB disk is NVMe on the actual order summary and keep an off-provider backup.

## 6. Research status

This is a provider research update only. No provider has been selected, no account created, no paid resource provisioned, no production configuration changed, no DNS changed, and no data migrated. The next evidence-gathering step is an authorized, time-bounded benchmark; any paid test still requires explicit user approval and a cost ceiling.
