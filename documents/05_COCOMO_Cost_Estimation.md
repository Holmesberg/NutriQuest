# Cost Estimation Document — Basic COCOMO Model

---

**Course:** CSE242 — Advanced Software Engineering  
**Project:** NutriQuest — AI-Powered Gamified Nutrition & Healthy Eating Platform  

**Team Members:**

| # | Name | ID |
|---|------|----|
| 1 | Ali Nasser Sabry | 24P0248 |
| 2 | Mohamed Shaaban | 25P0400 |

---

## 1. Introduction

This document presents the effort and cost estimation for the NutriQuest project using the **Basic COCOMO (Constructive Cost Model)** developed by Barry Boehm. The Basic COCOMO model estimates software development effort based on the estimated size of the software in thousands of delivered source lines of code (KLOC).

---

## 2. Basic COCOMO Model Overview

The Basic COCOMO model uses three formulas:

| Parameter | Formula |
|-----------|---------|
| **Effort** (person-months) | E = a × (KLOC)^b |
| **Development Time** (months) | T = c × (E)^d |
| **Average Staff Size** | S = E / T |

The coefficients (a, b, c, d) depend on the project type:

| Project Type | a | b | c | d | Description |
|-------------|---|---|---|---|-------------|
| **Organic** | 2.4 | 1.05 | 2.5 | 0.38 | Small teams, familiar environment, flexible requirements |
| Semi-Detached | 3.0 | 1.12 | 2.5 | 0.35 | Medium teams, mixed experience |
| Embedded | 3.6 | 1.20 | 2.5 | 0.32 | Large teams, strict constraints |

---

## 3. Project Classification

**NutriQuest is classified as an Organic project** because:
- Small development team (2 members)
- Team has prior experience with web/mobile development technologies
- Requirements are moderately flexible
- No strict regulatory constraints on the development process
- The project uses established frameworks and open-source libraries

---

## 4. Size Estimation (KLOC)

The estimated size of each module is derived from the functional requirements and typical code volumes for similar applications:

| Module | Description | Estimated LOC | Justification |
|--------|-------------|--------------|---------------|
| User Management | Registration, authentication, profile, session management | 1,200 | OAuth + JWT + profile CRUD + validation |
| AI Meal Planning Engine | Recommendation algorithm, plan generation, meal database | 2,500 | ML model integration, filtering, optimization logic |
| Nutrition Tracking | Food search, logging, daily summary, barcode scanning | 1,800 | Database queries, real-time aggregation, UI logic |
| Gamification System | Quests, XP, levels, achievements, streaks | 2,000 | Complex state machine, progress tracking, reward logic |
| Leaderboard & Social | Rankings, friend system, sharing | 800 | Sorted queries, caching, social API integration |
| Quiz Module | Question bank, quiz flow, scoring, feedback | 700 | CRUD operations, randomization, scoring logic |
| Analytics & Reporting | Charts, weekly reports, progress visualization | 600 | Data aggregation, chart rendering |
| Frontend UI | All screens, navigation, responsive design | 2,400 | 10+ screens, animations, responsive layout |
| API Layer & Infrastructure | REST API endpoints, middleware, error handling, deployment config | 1,000 | Express routes, middleware, configs |
| **Total** | | **13,000** | |

**Total Estimated Size: 13 KLOC**

---

## 5. COCOMO Calculations

### 5.1 Effort Estimation

Using the Organic model coefficients:

**E = a × (KLOC)^b**  
**E = 2.4 × (13)^1.05**  
**E = 2.4 × 14.56**  
**E = 34.94 person-months**

### 5.2 Development Time Estimation

**T = c × (E)^d**  
**T = 2.5 × (34.94)^0.38**  
**T = 2.5 × 3.88**  
**T = 9.70 months**

### 5.3 Average Staff Size

**S = E / T**  
**S = 34.94 / 9.70**  
**S ≈ 3.6 persons** (approximately 4 developers)

---

## 6. Cost Estimation

### 6.1 Labor Cost

Assuming an average fully-loaded developer salary in the region:

| Parameter | Value |
|-----------|-------|
| Average Monthly Developer Cost | $3,500 / month |
| Total Effort | 34.94 person-months |
| **Total Labor Cost** | **$122,290** |

### 6.2 Non-Labor Costs

| Cost Item | Monthly Cost | Duration | Total |
|-----------|-------------|----------|-------|
| Cloud Infrastructure (AWS) | $500 | 9.70 months | $4,850 |
| Third-Party APIs (Nutrition DB) | $100 | 9.70 months | $970 |
| Development Tools & Licenses | $200 | 9.70 months | $1,940 |
| Testing & QA Tools | $150 | 9.70 months | $1,455 |
| **Subtotal Non-Labor** | | | **$9,215** |

### 6.3 Total Project Cost

| Category | Cost |
|----------|------|
| Labor | $122,290 |
| Non-Labor | $9,215 |
| Contingency (15%) | $19,726 |
| **Total Estimated Project Cost** | **$151,231** |

---

## 7. Summary Table

| Metric | Value |
|--------|-------|
| Project Type | Organic |
| Estimated Size | 13 KLOC |
| Effort | 34.94 person-months |
| Development Time | 9.70 months |
| Average Team Size | ~4 persons |
| Total Labor Cost | $122,290 |
| Total Non-Labor Cost | $9,215 |
| Contingency (15%) | $19,726 |
| **Total Project Cost** | **$151,231** |

---

## 8. Sensitivity Analysis

To understand how size estimation uncertainty affects the project, we compute COCOMO estimates for ±20% KLOC variation:

| Scenario | KLOC | Effort (PM) | Time (Months) | Staff | Labor Cost | Total Cost |
|----------|------|------------|---------------|-------|------------|------------|
| Optimistic (-20%) | 10.4 | 27.27 | 8.88 | 3.1 | $95,445 | $120,259 |
| **Baseline** | **13.0** | **34.94** | **9.70** | **3.6** | **$122,290** | **$151,231** |
| Pessimistic (+20%) | 15.6 | 43.06 | 10.49 | 4.1 | $150,710 | $183,914 |

---

## 9. Assumptions & Limitations

### Assumptions
1. Developer productivity is average for the chosen technology stack (Node.js, React Native, Python).
2. Requirements are relatively stable with minimal scope creep.
3. Team members work full-time (40 hours/week).
4. Cost figures are based on average regional developer salaries.

### Limitations of Basic COCOMO
1. **Single variable model:** Only considers project size (KLOC), ignoring effort multipliers like team experience, tool maturity, and requirement volatility.
2. **LOC estimation uncertainty:** Line counts are approximate and may vary significantly during implementation.
3. **No adjustment factors:** Unlike Intermediate COCOMO, Basic COCOMO does not account for 15 cost driver attributes.

Despite these limitations, Basic COCOMO provides a reasonable order-of-magnitude estimate suitable for initial project planning and budgeting.

---

## 10. Conclusion

The Basic COCOMO analysis estimates NutriQuest as a moderately sized organic software project requiring approximately **35 person-months of effort** over a **10-month development period** with a total cost of approximately **$151,000**. These estimates provide a solid foundation for project planning, resource allocation, and stakeholder communication. The sensitivity analysis confirms that the project remains feasible even under pessimistic size assumptions.

---
