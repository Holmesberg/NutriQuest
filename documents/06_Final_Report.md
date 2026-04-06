# Final Report

---

**Course:** CSE242 — Advanced Software Engineering  
**Term:** Spring 2026  
**Project Title:** NutriQuest — AI-Powered Gamified Nutrition & Healthy Eating Platform  
**Focus Area:** Gamification of Nutrition & Healthy Eating  

**Team Members:**

| # | Name | ID |
|---|------|----|
| 1 | Ali Nasser Sabry | 24P0248 |
| 2 | Mohamed Shaaban | 25P0400 |

**Date:** April 6, 2026

---

## Table of Contents

1. Executive Summary
2. Project Overview
3. Problem Statement & Motivation
4. Proposed Solution
5. Requirements Engineering
6. User Stories
7. System Design (UML Models)
8. Prototype GUI
9. Cost Estimation (Basic COCOMO)
10. Feasibility Analysis
11. Individual Contributions
12. Conclusion & Future Work
13. References

---

## 1. Executive Summary

NutriQuest is an AI-driven, gamified nutrition and healthy eating platform designed to improve health outcomes by making dietary management engaging, personalized, and educational. The platform combines three key pillars: AI-powered personalization for meal planning and nutritional insights, gamification mechanics (quests, achievements, leaderboards, XP/leveling) for sustained engagement, and interactive nutrition education through quizzes and contextual tips.

This report documents the complete software engineering process applied to NutriQuest — from requirements elicitation and user story development through UML system design, prototype GUI development, and cost estimation using the Basic COCOMO model.

---

## 2. Project Overview

### 2.1 Focus Area
Gamification of Nutrition & Healthy Eating — providing AI-based meal planning and nutrition tracking with gamified rewards.

### 2.2 Objectives
1. Design an AI-driven solution that personalizes nutrition recommendations based on individual user profiles.
2. Apply gamification principles to sustain long-term user engagement with healthy eating habits.
3. Provide interactive nutrition education through quizzes and contextual insights.
4. Apply rigorous software engineering practices to define requirements, model the system, and estimate development effort.

### 2.3 Target Audience
- Health-conscious adults (18–45)
- Patients with diet-related chronic conditions (diabetes, obesity, hypertension)
- Fitness enthusiasts tracking macronutrients
- Students and young adults with limited nutrition knowledge

---

## 3. Problem Statement & Motivation

### 3.1 The Problem
Unhealthy diets are a leading risk factor for global disease burden (WHO, 2023). Specific challenges include:

- **Nutrition Illiteracy:** Many individuals lack understanding of macronutrients, micronutrients, and balanced diets.
- **High App Abandonment:** Over 70% of health app users abandon traditional calorie trackers within 30 days due to tedious interfaces.
- **Generic Advice:** One-size-fits-all dietary guidelines fail to account for individual needs, cultural preferences, and medical conditions.
- **Motivation Deficit:** Sustained behavioral change is difficult without external reinforcement and reward mechanisms.

### 3.2 Motivation
By integrating AI personalization with gamification psychology, NutriQuest creates a self-reinforcing engagement loop:
- AI tailors content → User finds it relevant → User engages more → AI learns from behavior → AI improves recommendations → User finds it even more relevant.

This loop, combined with game mechanics (XP, quests, streaks, social competition), addresses the core challenge of sustaining dietary behavior change.

---

## 4. Proposed Solution

### 4.1 Solution Architecture

NutriQuest is structured around three pillars:

**Pillar 1 — AI-Powered Personalization:**
- Adaptive meal plan generation based on user profile (goals, restrictions, allergies, caloric targets)
- Real-time nutritional gap analysis with specific food recommendations
- Progressive AI learning from user behavior patterns

**Pillar 2 — Gamification for Engagement:**
- Daily, weekly, and special quests with escalating difficulty and XP rewards
- Multi-tier leveling system (Food Apprentice → Nutrition Explorer → Health Champion)
- Achievement badges for milestone completion
- Streak tracking with visual reinforcement
- Social leaderboards for competitive motivation

**Pillar 3 — Interactive Education:**
- Multiple-choice nutrition quizzes with immediate feedback and explanations
- Contextual micro-learning (tips displayed at the moment of relevance)
- AI-curated educational content based on user knowledge gaps

### 4.2 Key Features

| Feature | Description |
|---------|-------------|
| Smart Meal Planner | AI-generated daily meal plans with macro breakdown |
| Nutrition Tracker | Search, log, and summarize daily food intake |
| Quest System | Gamified daily/weekly/special challenges with XP |
| Achievements | Badge collection for milestones |
| Leaderboard | Social ranking among peers |
| Nutrition Quizzes | Interactive knowledge tests with scoring |
| AI Insights | Real-time nutritional gap detection and suggestions |
| Progress Dashboard | Visual analytics with charts and weekly reports |

### 4.3 Technical Architecture

| Layer | Technology |
|-------|-----------|
| Frontend (Mobile) | React Native (iOS + Android) |
| Frontend (Web) | React.js |
| Backend API | Node.js + Express.js (REST) |
| AI/ML Engine | Python (TensorFlow, scikit-learn) |
| Database | PostgreSQL + Redis (caching) |
| Cloud | AWS (EC2, S3, Lambda) |
| Authentication | OAuth 2.0 + JWT |
| External Data | USDA FoodData Central API |

---

## 5. Requirements Engineering

### 5.1 Functional Requirements Summary

We identified **30 functional requirements** organized across 7 categories:

| Category | Count | Priority Distribution |
|----------|-------|----------------------|
| User Management | 5 | 3 Must, 1 Should, 1 Could |
| AI Meal Planning | 5 | 2 Must, 3 Should |
| Nutrition Tracking | 6 | 4 Must, 2 Should |
| Gamification | 6 | 5 Must, 1 Should |
| Education & Quizzes | 3 | 1 Must, 2 Should |
| Social & Engagement | 3 | 0 Must, 1 Should, 2 Could |
| Analytics & Reporting | 2 | 1 Must, 1 Should |

### 5.2 Non-Functional Requirements Summary

We defined **22 non-functional requirements** across 6 categories:

| Category | Key Requirements |
|----------|-----------------|
| Performance | <2s response time, <5s AI plan generation, 10K concurrent users |
| Reliability | 99.9% uptime, daily backups, fault tolerance |
| Security | AES-256 encryption, bcrypt hashing, GDPR compliance |
| Usability | WCAG 2.1 AA, responsive design, <3min onboarding |
| Scalability | Docker/K8s, microservices, API versioning |
| Compatibility | iOS 14+, Android 10+, modern browsers, offline mode |

*(Full details in the Requirements Document)*

---

## 6. User Stories

We developed **15 user stories** covering 3 roles (User, Guest, Admin) with a total of **73 story points**.

### 6.1 Story Highlights

Each user story follows the format: *"As a [role], I want to [action], so that [benefit]"* and includes **detailed acceptance criteria** using the Given-When-Then format.

**Sample — US-04: View AI-Generated Meal Plan**

*As a user, I want to view my AI-generated daily meal plan with breakfast, lunch, snack, and dinner suggestions, so that I know what to eat to meet my nutritional goals.*

Acceptance Criteria:
1. Given a user opens the Meal Planner, when the screen loads, then 4 meals are displayed with name, ingredients, calories, and macros.
2. Given a user views the plan, when the daily total is calculated, then it falls within ±5% of their caloric target.
3. Given a user has "Vegetarian" set, when viewing the plan, then no meal contains meat or fish.
4. Given a user taps regenerate, when processing completes (<5s), then a new plan is generated.

*(Full user stories with all acceptance criteria in the User Stories Document)*

---

## 7. System Design (UML Models)

### 7.1 Use Case Diagram

The Use Case Diagram identifies **5 actors** (Guest, User, Admin, AI Engine, External Nutrition API) and **12 use cases** with include and extend relationships.

**Key relationships:**
- UC-04 (View Meal Plan) **includes** Generate Meal Plan (AI Engine)
- UC-05 (Log Food) **includes** Search Food Database (External API)
- UC-07 (Complete Quest) **includes** Award XP → **includes** Update Level
- UC-01 (Register) **extends** UC-02 (Login)

### 7.2 Class Diagram

The Class Diagram models **18 classes** and **4 enumerations** representing the system's structural architecture:

**Core Classes:** User, UserProfile, MealPlan, Meal, FoodItem, NutritionLog, LogEntry

**Gamification Classes:** Quest, UserQuest, Achievement, UserAchievement, XPTransaction, Streak, LeaderboardEntry

**Education Classes:** Quiz, QuizQuestion, QuizAttempt

**AI Classes:** AIInsight

**Design Decisions:**
- Separation of User/UserProfile for security isolation
- Quest/UserQuest and Achievement/UserAchievement patterns for many-to-many tracking
- XPTransaction as an audit log for all experience point awards
- Streak as an isolated entity for high-frequency access performance

*(Full UML diagrams with PlantUML code in the Design Document)*

---

## 8. Prototype GUI

### 8.1 Overview

The prototype is implemented as a responsive web application (HTML5/CSS3/JavaScript) simulating a mobile app experience. It demonstrates all core user-facing features.

### 8.2 Screens Implemented

| Screen | Features Demonstrated |
|--------|----------------------|
| Login | Email/password authentication, brand identity |
| Registration | Multi-field form, dietary preference tags, goal selection |
| Dashboard | Level/XP bar, nutrition summary cards, active quests, AI insights, macro chart |
| AI Meal Planner | Daily meal plan with 4 meals, macro tags, check-off system, regenerate button |
| Nutrition Tracker | Food search, quick-add grid, food database, daily log with add/remove |
| Quests & Challenges | Tabbed interface (Daily/Weekly/Special/Done), difficulty badges, progress bars |
| Nutrition Quiz | 5-question quiz with immediate feedback, scoring, XP award |
| Leaderboard | Podium display, ranked list, user highlighting |
| Achievements | Badge grid by category (earned vs. locked) |
| Profile | User stats, health profile, weekly progress chart, settings menu |

### 8.3 Design Principles
- **Green color scheme** reflecting health and nature
- **Card-based layout** for clear information hierarchy
- **Smooth animations** for engaging transitions
- **Mobile-first design** at 430px max-width
- **Consistent iconography** using Font Awesome

### 8.4 How to Run
Open `prototype/index.html` in any modern web browser. No build step or server required.

---

## 9. Cost Estimation (Basic COCOMO)

### 9.1 Project Classification
NutriQuest is classified as an **Organic** project (small team, familiar technologies, flexible requirements).

### 9.2 Size Estimation

| Module | Estimated LOC |
|--------|--------------|
| User Management | 1,200 |
| AI Meal Planning Engine | 2,500 |
| Nutrition Tracking | 1,800 |
| Gamification System | 2,000 |
| Leaderboard & Social | 800 |
| Quiz Module | 700 |
| Analytics & Reporting | 600 |
| Frontend UI | 2,400 |
| API Layer & Infrastructure | 1,000 |
| **Total** | **13,000 (13 KLOC)** |

### 9.3 COCOMO Results

| Metric | Formula | Result |
|--------|---------|--------|
| Effort | E = 2.4 × (13)^1.05 | **34.94 person-months** |
| Development Time | T = 2.5 × (34.94)^0.38 | **9.70 months** |
| Average Staff | S = E / T | **~4 persons** |

### 9.4 Cost Breakdown

| Category | Amount |
|----------|--------|
| Labor (34.94 PM × $3,500/month) | $122,290 |
| Non-Labor (cloud, APIs, tools) | $9,215 |
| Contingency (15%) | $19,726 |
| **Total** | **$151,231** |

### 9.5 Sensitivity Analysis

| Scenario | KLOC | Effort | Time | Cost |
|----------|------|--------|------|------|
| Optimistic (-20%) | 10.4 | 27.27 PM | 8.88 mo | $120,259 |
| Baseline | 13.0 | 34.94 PM | 9.70 mo | $151,231 |
| Pessimistic (+20%) | 15.6 | 43.06 PM | 10.49 mo | $183,914 |

*(Full calculations and assumptions in the Cost Estimation Document)*

---

## 10. Feasibility Analysis

### 10.1 Technical Feasibility
- All technologies (React Native, Node.js, PostgreSQL, TensorFlow) are mature and well-supported.
- Open-source nutrition databases (USDA FoodData Central) provide reliable and free food data.
- Gamification patterns are well-established with proven engagement outcomes.
- **Verdict: Technically Feasible**

### 10.2 Economic Feasibility
- Estimated development cost of ~$151K is within range for a health-tech startup.
- Freemium monetization ($4.99/month premium) targets breakeven at ~5,000 premium subscribers.
- Health & wellness app market is valued at $7.8 billion (2025) with 15% annual growth.
- **Verdict: Economically Feasible**

### 10.3 Operational Feasibility
- Self-service application with minimal support overhead.
- AI automation reduces manual content curation needs.
- Cloud-native architecture enables scaling without operational burden.
- **Verdict: Operationally Feasible**

---

## 11. Individual Contributions

| Team Member | Contributions |
|-------------|--------------|
| **Ali Nasser Sabry (24P0248)** | Requirements document (functional & non-functional requirements), COCOMO cost estimation document (Basic COCOMO, organic mode), UML Use Case Diagram (draw.io), final report (assembling all deliverables) |
| **Mohamed Shaaban (25P0400)** | Project proposal document (objectives, target audience, innovation, value proposition), user stories document (all with acceptance criteria), UML Class Diagram (draw.io / PlantUML), prototype GUI (Lovable), PowerPoint presentation (10 slides, 10 min) |

---

## 12. Conclusion & Future Work

### 12.1 Conclusion

NutriQuest demonstrates the potential of combining AI personalization with gamification to address a critical public health challenge — poor nutrition and dietary habits. Through rigorous software engineering practices, we have:

1. Defined comprehensive requirements (30 functional, 22 non-functional) that align with real user needs.
2. Developed 15 user stories with detailed acceptance criteria ensuring usability and feasibility.
3. Created UML models (Use Case and Class Diagrams) that accurately represent the system's behavioral and structural architecture.
4. Built a functional prototype GUI demonstrating all core features across 10 interactive screens.
5. Estimated project effort at 34.94 person-months and total cost at $151,231 using the Basic COCOMO model.

### 12.2 Future Work

| Area | Description |
|------|-------------|
| Wearable Integration | Connect with Apple Watch and Fitbit for automated activity tracking |
| Image-Based Food Recognition | AI camera feature to log meals by photographing food |
| Grocery Delivery Integration | Link meal plans to online grocery ordering |
| Multi-Language Support | Arabic, French, Spanish localization |
| Telemedicine | In-app consultations with registered dietitians |
| Advanced AI | Reinforcement learning for dynamic quest difficulty optimization |

---

## 13. References

1. Boehm, B. W. (1981). *Software Engineering Economics*. Prentice-Hall.
2. World Health Organization. (2023). *Healthy Diet Fact Sheet*.
3. Hamari, J., Koivisto, J., & Sarsa, H. (2014). "Does Gamification Work? A Literature Review of Empirical Studies on Gamification." *47th Hawaii International Conference on System Sciences*.
4. U.S. Department of Agriculture. (2024). *FoodData Central API Documentation*.
5. Deterding, S., Dixon, D., Khaled, R., & Nacke, L. (2011). "From Game Design Elements to Gamefulness: Defining Gamification." *MindTrek '11*.
6. Pressman, R. S. & Maxim, B. R. (2020). *Software Engineering: A Practitioner's Approach* (9th ed.). McGraw-Hill.
7. Grand View Research. (2025). *Health and Wellness App Market Size Report*.

---
