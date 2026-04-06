# Project Proposal Document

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

---

## 1. Executive Summary

NutriQuest is an AI-driven, gamified mobile/web application designed to transform healthy eating from a chore into an engaging, rewarding experience. By combining artificial intelligence with game mechanics, NutriQuest addresses the growing challenge of poor dietary habits and nutrition illiteracy that contribute to chronic diseases such as obesity, diabetes, and cardiovascular conditions.

The platform leverages AI to deliver personalized meal plans, real-time nutrition tracking, and adaptive educational content, while gamification elements — including quests, achievements, leaderboards, and experience points — sustain long-term user engagement and behavioral change.

---

## 2. Problem Statement

According to the World Health Organization (WHO), unhealthy diets are a leading risk factor for global disease burden. Key challenges include:

- **Lack of Nutrition Knowledge:** Many individuals do not understand macronutrient and micronutrient requirements, leading to imbalanced diets.
- **Low Engagement with Health Apps:** Traditional calorie-tracking apps suffer from high abandonment rates (over 70% within the first month) due to monotonous interfaces.
- **One-Size-Fits-All Advice:** Generic dietary guidelines fail to account for individual health goals, allergies, cultural preferences, and medical conditions.
- **Behavioral Change Difficulty:** Changing eating habits requires sustained motivation, which is difficult without external reinforcement mechanisms.

---

## 3. Proposed Solution

NutriQuest addresses these challenges through a three-pillar approach:

### Pillar 1: AI-Powered Personalization
- **Adaptive Meal Planning:** An AI engine generates daily and weekly meal plans tailored to the user's health goals (weight loss, muscle gain, general wellness), dietary restrictions (halal, vegetarian, gluten-free), allergies, and caloric targets.
- **Smart Nutrition Insights:** Real-time AI analysis identifies nutritional gaps (e.g., "You're low on Vitamin C and Iron today") and suggests corrective foods.
- **Progressive Learning:** The AI adapts recommendations based on user behavior over time, improving accuracy.

### Pillar 2: Gamification for Sustained Engagement
- **Quest System:** Daily, weekly, and special challenges (e.g., "Eat 3 different fruits today," "Stay under 25g of added sugar") reward users with Experience Points (XP).
- **Leveling & Achievements:** Users progress through levels (Food Apprentice → Nutrition Explorer → Health Champion) and unlock badges for milestones.
- **Leaderboards:** Social competition among friends and global rankings motivate consistent engagement.
- **Streak Rewards:** Consecutive-day logging streaks multiply XP gains, incentivizing daily use.

### Pillar 3: Interactive Education
- **Nutrition Quizzes:** AI-curated quizzes on vitamins, macronutrients, food groups, and dietary science, integrated into the quest system.
- **Educational Tips & Facts:** Contextual micro-learning delivered at relevant moments (e.g., displaying iron-rich food info when the user logs a low-iron meal).

---

## 4. Target Audience

| Segment | Description |
|---------|-------------|
| Health-Conscious Adults | Individuals aged 18–45 seeking to improve eating habits |
| Chronic Condition Patients | People with diabetes, hypertension, or obesity who need dietary management |
| Fitness Enthusiasts | Athletes and gym-goers tracking macros for performance goals |
| Students & Young Adults | University students with limited nutrition knowledge and budget constraints |
| Healthcare Providers | Dietitians and nutritionists who can recommend the app to patients |

---

## 5. Innovation & Value Proposition

### Innovation
1. **AI + Gamification Synergy:** Unlike standalone calorie counters or fitness games, NutriQuest uniquely merges AI-driven personalization with proven gamification psychology to create a compounding engagement loop.
2. **Adaptive Quest Difficulty:** The AI calibrates quest difficulty based on user progress — beginners receive achievable goals, while advanced users face harder challenges, maintaining the "flow state."
3. **Contextual Education:** Rather than static articles, NutriQuest delivers nutrition education at the exact moment of relevance, increasing knowledge retention.

### Value Proposition
- **For Users:** A fun, personalized, and rewarding path to healthier eating — no expensive dietitian required.
- **For Healthcare Systems:** Reduced chronic disease burden through preventive nutrition education at scale.
- **For Society:** Improved public health literacy and reduced healthcare costs associated with diet-related diseases.

---

## 6. Key Features Summary

| Feature | Description | AI Component |
|---------|-------------|-------------|
| Smart Meal Planner | Personalized daily/weekly meal suggestions | ML-based recommendation engine |
| Nutrition Tracker | Log meals, track calories/macros/micros | NLP for food recognition |
| Quest System | Daily/weekly/special challenges | Adaptive difficulty algorithm |
| Achievement Badges | Unlock rewards for milestones | Milestone detection engine |
| Leaderboard | Social ranking among peers | Score aggregation system |
| Nutrition Quizzes | Interactive knowledge tests | AI-curated question bank |
| Progress Dashboard | Visual analytics of nutrition journey | Trend analysis engine |
| Food Database | Comprehensive searchable food catalog | Barcode scanning + AI lookup |

---

## 7. Technical Architecture Overview

- **Frontend:** React Native (cross-platform iOS/Android) + React (Web)
- **Backend:** Node.js with Express.js, RESTful API architecture
- **AI/ML Engine:** Python (TensorFlow/scikit-learn) for meal recommendation and nutrition analysis
- **Database:** PostgreSQL (structured data) + Redis (caching/sessions)
- **Cloud Infrastructure:** AWS (EC2, S3, Lambda)
- **Authentication:** OAuth 2.0 + JWT tokens
- **Third-Party APIs:** USDA FoodData Central (nutrition database), Edamam API (recipe data)

---

## 8. Project Scope & Feasibility

### In Scope
- User registration, profiling, and authentication
- AI-powered meal plan generation and nutrition tracking
- Gamification system (quests, XP, levels, badges, leaderboard)
- Interactive nutrition quizzes
- Prototype GUI demonstrating all core features

### Out of Scope (Future Work)
- Wearable device integration (Apple Watch, Fitbit)
- Grocery delivery integration
- Telemedicine features with registered dietitians
- Multi-language support beyond English

### Feasibility Assessment
- **Technical Feasibility:** All proposed technologies are mature, well-documented, and widely adopted. Open-source nutrition databases (USDA) provide reliable food data.
- **Economic Feasibility:** Freemium model with premium subscriptions ($4.99/month) for advanced AI features and unlimited quests. Estimated breakeven at 5,000 premium subscribers.
- **Operational Feasibility:** The application is designed for self-service use with minimal support overhead. AI automation reduces the need for manual content curation.

---

## 9. Expected Impact

- **Short-term:** Improved daily nutrition awareness and healthier food choices among users.
- **Medium-term:** Measurable reduction in caloric overconsumption and nutritional deficiencies among active users.
- **Long-term:** Contribution to reduced prevalence of diet-related chronic diseases and lower healthcare costs at a population level.

---

## 10. Individual Participation

| Team Member | Responsibilities |
|-------------|-----------------|
| Ali Nasser Sabry (24P0248) | Requirements document (functional & non-functional), COCOMO cost estimation (Basic COCOMO, organic mode), UML Use Case Diagram (draw.io), final report (assembling all deliverables) |
| Mohamed Shaaban (25P0400) | Project proposal document (objectives, target audience, innovation, value proposition), user stories document (all with acceptance criteria), UML Class Diagram (draw.io / PlantUML), prototype GUI (Lovable), PowerPoint presentation (10 slides, 10 min) |

---
