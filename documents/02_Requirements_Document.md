# Requirements Document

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

This document defines the functional and non-functional requirements for the NutriQuest platform. Requirements are categorized, prioritized (Must Have / Should Have / Could Have), and mapped to system features to ensure traceability throughout the development lifecycle.

---

## 2. Functional Requirements

### 2.1 User Management

| ID | Requirement | Priority | Description |
|----|------------|----------|-------------|
| FR-01 | User Registration | Must Have | The system shall allow users to create an account using email and password, providing personal details (name, date of birth, weight, height). |
| FR-02 | User Authentication | Must Have | The system shall authenticate users via email/password login with JWT-based session management. |
| FR-03 | Profile Management | Must Have | The system shall allow users to view and edit their profile information, including dietary goals, preferences, and allergies. |
| FR-04 | Password Recovery | Should Have | The system shall allow users to reset their password via email verification. |
| FR-05 | Social Login | Could Have | The system shall support login via Google and Apple ID for streamlined onboarding. |

### 2.2 AI Meal Planning

| ID | Requirement | Priority | Description |
|----|------------|----------|-------------|
| FR-06 | Personalized Meal Plan Generation | Must Have | The system shall generate daily meal plans based on the user's caloric target, dietary goals, preferences, and restrictions using an AI recommendation engine. |
| FR-07 | Meal Plan Customization | Must Have | The system shall allow users to swap individual meals within a generated plan while maintaining nutritional balance. |
| FR-08 | Weekly Meal Plan View | Should Have | The system shall display a 7-day meal plan overview with aggregate nutritional summaries. |
| FR-09 | AI Meal Regeneration | Should Have | The system shall allow users to regenerate meal suggestions on demand with a single action. |
| FR-10 | Recipe Details | Should Have | The system shall display detailed recipes (ingredients, steps, prep time) for each suggested meal. |

### 2.3 Nutrition Tracking

| ID | Requirement | Priority | Description |
|----|------------|----------|-------------|
| FR-11 | Manual Food Logging | Must Have | The system shall allow users to search and log food items from a comprehensive database, recording calorie and macronutrient intake. |
| FR-12 | Quick-Add Foods | Must Have | The system shall provide one-tap logging for common food items (water, coffee, banana, egg, rice, chicken). |
| FR-13 | Daily Nutrition Summary | Must Have | The system shall display a real-time summary of daily calorie intake, macronutrient breakdown (protein, carbs, fats), and progress toward targets. |
| FR-14 | Barcode Scanning | Should Have | The system shall allow users to scan food product barcodes to auto-populate nutritional information. |
| FR-15 | Meal History | Should Have | The system shall maintain a chronological log of all tracked meals accessible for at least 90 days. |
| FR-16 | AI Nutritional Gap Analysis | Must Have | The system shall analyze daily intake and identify micronutrient deficiencies, providing specific food recommendations to address gaps. |

### 2.4 Gamification System

| ID | Requirement | Priority | Description |
|----|------------|----------|-------------|
| FR-17 | Quest System | Must Have | The system shall offer daily, weekly, and special quests with defined objectives, progress tracking, and XP rewards. |
| FR-18 | Experience Points (XP) | Must Have | The system shall award XP for completing quests, logging meals, and taking quizzes. XP accumulates to determine user level. |
| FR-19 | Leveling System | Must Have | The system shall implement a leveling system where users progress through named tiers (e.g., Food Apprentice → Nutrition Explorer → Health Champion) based on cumulative XP. |
| FR-20 | Achievement Badges | Must Have | The system shall award visual badges for milestone achievements (e.g., "First Meal Logged," "7-Day Streak," "Quiz Master"). |
| FR-21 | Streak Tracking | Must Have | The system shall track consecutive days of meal logging and display the current streak prominently. |
| FR-22 | Leaderboard | Should Have | The system shall display weekly, monthly, and all-time leaderboards ranking users by XP within their friend group and globally. |

### 2.5 Education & Quizzes

| ID | Requirement | Priority | Description |
|----|------------|----------|-------------|
| FR-23 | Nutrition Quizzes | Must Have | The system shall offer interactive multiple-choice quizzes on nutrition topics (vitamins, minerals, macros, food groups) with immediate feedback and explanations. |
| FR-24 | Quiz Progress Tracking | Should Have | The system shall track quiz scores and display cumulative learning progress. |
| FR-25 | AI-Curated Tips | Should Have | The system shall display contextual nutrition tips based on the user's recent intake patterns. |

### 2.6 Social & Engagement

| ID | Requirement | Priority | Description |
|----|------------|----------|-------------|
| FR-26 | Friend System | Could Have | The system shall allow users to add friends via email or username to compete on leaderboards. |
| FR-27 | Achievement Sharing | Could Have | The system shall allow users to share achievements and badges to social media platforms. |
| FR-28 | Push Notifications | Should Have | The system shall send timely reminders for meal logging, quest deadlines, and streak maintenance. |

### 2.7 Analytics & Reporting

| ID | Requirement | Priority | Description |
|----|------------|----------|-------------|
| FR-29 | Weekly Progress Report | Should Have | The system shall generate a weekly summary showing calorie trends, macro adherence, quests completed, and XP earned. |
| FR-30 | Visual Progress Charts | Must Have | The system shall display visual charts (bar charts, donut charts) representing daily and weekly nutritional data. |

---

## 3. Non-Functional Requirements

### 3.1 Performance

| ID | Requirement | Description |
|----|------------|-------------|
| NFR-01 | Response Time | The system shall respond to all user interactions within 2 seconds under normal load conditions. |
| NFR-02 | AI Processing Time | The AI meal plan generation shall complete within 5 seconds for a daily plan. |
| NFR-03 | Concurrent Users | The system shall support at least 10,000 concurrent users without performance degradation. |
| NFR-04 | Database Query Time | Database queries shall execute within 500 milliseconds for 95% of requests. |

### 3.2 Reliability & Availability

| ID | Requirement | Description |
|----|------------|-------------|
| NFR-05 | Uptime | The system shall maintain 99.9% uptime availability (maximum 8.76 hours downtime per year). |
| NFR-06 | Data Backup | The system shall perform automated daily backups with point-in-time recovery capability for up to 30 days. |
| NFR-07 | Fault Tolerance | The system shall gracefully handle component failures, displaying user-friendly error messages and preserving unsaved user data. |

### 3.3 Security

| ID | Requirement | Description |
|----|------------|-------------|
| NFR-08 | Data Encryption | All user data shall be encrypted at rest (AES-256) and in transit (TLS 1.3). |
| NFR-09 | Authentication Security | Passwords shall be hashed using bcrypt with a minimum cost factor of 12. |
| NFR-10 | GDPR Compliance | The system shall comply with GDPR regulations, providing data export and deletion capabilities upon user request. |
| NFR-11 | Session Management | User sessions shall expire after 30 minutes of inactivity and support secure logout. |
| NFR-12 | Input Validation | All user inputs shall be validated and sanitized to prevent SQL injection, XSS, and other injection attacks. |

### 3.4 Usability

| ID | Requirement | Description |
|----|------------|-------------|
| NFR-13 | Accessibility | The UI shall comply with WCAG 2.1 Level AA accessibility standards, supporting screen readers and keyboard navigation. |
| NFR-14 | Responsive Design | The application shall render correctly on screens ranging from 320px to 2560px width. |
| NFR-15 | Onboarding | New users shall be able to complete registration and profile setup in under 3 minutes. |
| NFR-16 | Learnability | First-time users shall be able to log a meal without external guidance within 60 seconds. |

### 3.5 Scalability & Maintainability

| ID | Requirement | Description |
|----|------------|-------------|
| NFR-17 | Horizontal Scalability | The system architecture shall support horizontal scaling via containerization (Docker) and orchestration (Kubernetes). |
| NFR-18 | Modular Architecture | The system shall follow a microservices architecture, allowing independent deployment of the AI engine, gamification service, and user management modules. |
| NFR-19 | API Versioning | The REST API shall support versioning (e.g., /api/v1/) to maintain backward compatibility during updates. |
| NFR-20 | Code Quality | The codebase shall maintain a minimum of 80% unit test coverage for all core business logic modules. |

### 3.6 Compatibility

| ID | Requirement | Description |
|----|------------|-------------|
| NFR-21 | Cross-Platform | The application shall be available on iOS (14+), Android (10+), and modern web browsers (Chrome, Firefox, Safari, Edge). |
| NFR-22 | Offline Mode | The system shall cache the current day's meal plan and allow offline food logging, syncing when connectivity is restored. |

---

## 4. Requirements Traceability Matrix

| Feature | Functional Requirements | Non-Functional Requirements |
|---------|------------------------|---------------------------|
| User Management | FR-01 to FR-05 | NFR-08, NFR-09, NFR-10, NFR-11 |
| AI Meal Planning | FR-06 to FR-10 | NFR-01, NFR-02, NFR-17, NFR-18 |
| Nutrition Tracking | FR-11 to FR-16 | NFR-01, NFR-04, NFR-12, NFR-22 |
| Gamification | FR-17 to FR-22 | NFR-01, NFR-03, NFR-05 |
| Education | FR-23 to FR-25 | NFR-13, NFR-16 |
| Social | FR-26 to FR-28 | NFR-03, NFR-05, NFR-08 |
| Analytics | FR-29 to FR-30 | NFR-01, NFR-04, NFR-14 |

---
