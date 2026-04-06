# Design Document — UML Models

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

This document presents the UML design models for NutriQuest, including Use Case Diagrams and Class Diagrams. These models represent the system's behavioral and structural architecture, ensuring clarity, accuracy, and logical consistency.

---

## 2. Use Case Diagram

### 2.1 Actors

| Actor | Description |
|-------|-------------|
| User | A registered individual interacting with the system to track nutrition, follow meal plans, and complete quests. |
| Guest | An unregistered visitor who can view the landing page and register. |
| Admin | A system administrator who manages quiz content, monitors users, and configures system settings. |
| AI Engine | An internal system actor that generates personalized meal plans, nutrition insights, and adaptive quests. |
| External Nutrition API | An external actor (USDA FoodData Central) providing food and nutrition data. |

### 2.2 Use Case Descriptions

#### UC-01: Register Account
- **Actor:** Guest
- **Precondition:** Guest has the app installed
- **Main Flow:** Guest enters name, email, password, DOB → System validates input → Creates account → Redirects to onboarding
- **Postcondition:** A new user account is created
- **Alternative Flow:** If email exists, display error

#### UC-02: Login
- **Actor:** User
- **Precondition:** User has a registered account
- **Main Flow:** User enters email/password → System authenticates → Displays dashboard
- **Alternative Flow:** Invalid credentials → Display error message

#### UC-03: Set Dietary Preferences
- **Actor:** User
- **Precondition:** User is authenticated
- **Main Flow:** User selects goal, dietary tags, allergies → System saves preferences → Updates AI profile

#### UC-04: View Meal Plan
- **Actor:** User, AI Engine
- **Precondition:** User has set dietary preferences
- **Main Flow:** User opens meal planner → AI Engine generates plan → System displays meals with nutritional info
- **Includes:** Generate Meal Plan (AI Engine)

#### UC-05: Log Food
- **Actor:** User, External Nutrition API
- **Precondition:** User is authenticated
- **Main Flow:** User searches food → System queries database → User selects item → System logs intake
- **Includes:** Search Food Database

#### UC-06: View Nutrition Summary
- **Actor:** User
- **Precondition:** User has logged at least one meal
- **Main Flow:** System aggregates daily intake → Displays calories, macros, water in summary cards and charts

#### UC-07: Complete Quest
- **Actor:** User, AI Engine
- **Precondition:** Active quests exist
- **Main Flow:** User performs quest action → System updates progress → On completion, awards XP
- **Includes:** Award XP, Update Level

#### UC-08: Take Quiz
- **Actor:** User
- **Precondition:** User is authenticated
- **Main Flow:** User selects quiz → System presents questions → User answers → System provides feedback and XP

#### UC-09: View Leaderboard
- **Actor:** User
- **Precondition:** User is authenticated
- **Main Flow:** User opens leaderboard → System fetches rankings → Displays podium and list

#### UC-10: View Achievements
- **Actor:** User
- **Precondition:** User is authenticated
- **Main Flow:** User opens achievements → System displays earned and locked badges

#### UC-11: Manage Quiz Content
- **Actor:** Admin
- **Precondition:** Admin is authenticated with admin role
- **Main Flow:** Admin creates/edits/deletes quiz questions via admin panel

#### UC-12: Generate AI Insights
- **Actor:** AI Engine
- **Precondition:** User has logged meals for the day
- **Main Flow:** AI analyzes intake → Identifies nutritional gaps → Generates insight card with recommendations

### 2.3 Use Case Diagram (PlantUML Notation)

```
@startuml NutriQuest_UseCaseDiagram

left to right direction
skinparam packageStyle rectangle
skinparam usecase {
    BackgroundColor #E8F5E9
    BorderColor #2E7D32
    ArrowColor #2E7D32
}

actor "Guest" as guest
actor "User" as user
actor "Admin" as admin
actor "AI Engine" as ai #LightBlue
actor "Nutrition API" as api #LightYellow

rectangle "NutriQuest System" {
    usecase "UC-01: Register Account" as UC01
    usecase "UC-02: Login" as UC02
    usecase "UC-03: Set Dietary Preferences" as UC03
    usecase "UC-04: View Meal Plan" as UC04
    usecase "UC-05: Log Food" as UC05
    usecase "UC-06: View Nutrition Summary" as UC06
    usecase "UC-07: Complete Quest" as UC07
    usecase "UC-08: Take Quiz" as UC08
    usecase "UC-09: View Leaderboard" as UC09
    usecase "UC-10: View Achievements" as UC10
    usecase "UC-11: Manage Quiz Content" as UC11
    usecase "UC-12: Generate AI Insights" as UC12
    usecase "Search Food Database" as search
    usecase "Generate Meal Plan" as genMeal
    usecase "Award XP" as awardXP
    usecase "Update Level" as updateLvl
}

guest --> UC01
guest --> UC02

user --> UC02
user --> UC03
user --> UC04
user --> UC05
user --> UC06
user --> UC07
user --> UC08
user --> UC09
user --> UC10

admin --> UC11

UC04 ..> genMeal : <<include>>
UC05 ..> search : <<include>>
UC07 ..> awardXP : <<include>>
awardXP ..> updateLvl : <<include>>

ai --> genMeal
ai --> UC12
api --> search

UC01 .> UC02 : <<extend>>

@enduml
```

---

## 3. Class Diagram

### 3.1 Class Descriptions

| Class | Description | Key Attributes |
|-------|-------------|---------------|
| User | Represents a registered user | userId, name, email, passwordHash, dateOfBirth, createdAt |
| UserProfile | Extended user health info | goal, caloricTarget, dietaryPreferences[], allergies[], weight, height |
| MealPlan | Daily AI-generated meal plan | planId, userId, date, totalCalories, meals[] |
| Meal | Individual meal within a plan | mealId, name, type (breakfast/lunch/dinner/snack), calories, protein, carbs, fats, ingredients[] |
| FoodItem | Food from the nutrition database | foodId, name, caloriesPer100g, protein, carbs, fats, servingSize |
| NutritionLog | User's daily food log | logId, userId, date, entries[] |
| LogEntry | Single logged food item | entryId, foodItem, servingQuantity, mealType, timestamp |
| Quest | A gamified challenge | questId, title, description, type (daily/weekly/special), difficulty, xpReward, targetValue |
| UserQuest | User's progress on a quest | userQuestId, userId, questId, currentProgress, isCompleted, completedAt |
| Achievement | Badge/milestone definition | achievementId, name, description, category, iconUrl, requirement |
| UserAchievement | User's earned achievements | userId, achievementId, earnedAt |
| LeaderboardEntry | Ranking record | userId, xpTotal, rank, period (weekly/monthly/allTime) |
| Quiz | A set of quiz questions | quizId, title, topic, questions[] |
| QuizQuestion | Individual question | questionId, questionText, options[], correctIndex, explanation |
| QuizAttempt | User's quiz attempt | attemptId, userId, quizId, score, xpEarned, completedAt |
| AIInsight | AI-generated nutrition insight | insightId, userId, date, message, suggestedFoods[], type |
| XPTransaction | XP award record | transactionId, userId, amount, source, timestamp |
| Streak | Daily streak record | userId, currentStreak, longestStreak, lastLogDate |

### 3.2 Class Diagram (PlantUML Notation)

```
@startuml NutriQuest_ClassDiagram

skinparam class {
    BackgroundColor #E8F5E9
    BorderColor #2E7D32
    ArrowColor #2E7D32
}

class User {
    - userId: String
    - name: String
    - email: String
    - passwordHash: String
    - dateOfBirth: Date
    - role: Role
    - createdAt: DateTime
    + register(): void
    + login(): Boolean
    + logout(): void
    + updateProfile(): void
}

class UserProfile {
    - profileId: String
    - goal: GoalType
    - caloricTarget: int
    - dietaryPreferences: List<String>
    - allergies: List<String>
    - weight: float
    - height: float
    + setGoal(goal: GoalType): void
    + calculateCaloricTarget(): int
    + updatePreferences(): void
}

class MealPlan {
    - planId: String
    - date: Date
    - totalCalories: int
    - totalProtein: float
    - totalCarbs: float
    - totalFats: float
    + generatePlan(): void
    + regenerate(): void
    + getDailyTotal(): NutritionSummary
}

class Meal {
    - mealId: String
    - name: String
    - type: MealType
    - calories: int
    - protein: float
    - carbs: float
    - fats: float
    - ingredients: List<String>
    - prepTime: int
    + getMacros(): MacroBreakdown
    + swap(newMeal: Meal): void
}

class FoodItem {
    - foodId: String
    - name: String
    - caloriesPer100g: int
    - protein: float
    - carbs: float
    - fats: float
    - servingSize: String
    - barcode: String
    + getNutritionInfo(): NutritionInfo
    + searchByName(query: String): List<FoodItem>
    + searchByBarcode(code: String): FoodItem
}

class NutritionLog {
    - logId: String
    - date: Date
    - totalCalories: int
    + addEntry(entry: LogEntry): void
    + removeEntry(entryId: String): void
    + getDailySummary(): NutritionSummary
}

class LogEntry {
    - entryId: String
    - servingQuantity: float
    - mealType: MealType
    - timestamp: DateTime
    + getCalories(): int
}

class Quest {
    - questId: String
    - title: String
    - description: String
    - type: QuestType
    - difficulty: Difficulty
    - xpReward: int
    - targetValue: int
    + isAvailable(): Boolean
    + getProgress(userId: String): float
}

class UserQuest {
    - userQuestId: String
    - currentProgress: int
    - isCompleted: Boolean
    - completedAt: DateTime
    + updateProgress(value: int): void
    + checkCompletion(): Boolean
    + claimReward(): int
}

class Achievement {
    - achievementId: String
    - name: String
    - description: String
    - category: AchievementCategory
    - iconUrl: String
    - requirement: String
    + checkEligibility(user: User): Boolean
}

class UserAchievement {
    - earnedAt: DateTime
    + display(): void
}

class LeaderboardEntry {
    - xpTotal: int
    - rank: int
    - period: LeaderboardPeriod
    + calculateRank(): int
}

class Quiz {
    - quizId: String
    - title: String
    - topic: String
    + startQuiz(): QuizAttempt
    + getQuestions(): List<QuizQuestion>
}

class QuizQuestion {
    - questionId: String
    - questionText: String
    - options: List<String>
    - correctIndex: int
    - explanation: String
    + checkAnswer(selectedIndex: int): Boolean
}

class QuizAttempt {
    - attemptId: String
    - score: int
    - xpEarned: int
    - completedAt: DateTime
    + submitAnswer(questionId: String, answer: int): Boolean
    + calculateScore(): int
    + awardXP(): void
}

class AIInsight {
    - insightId: String
    - date: Date
    - message: String
    - suggestedFoods: List<String>
    - type: InsightType
    + generateInsight(log: NutritionLog): void
    + getSuggestions(): List<FoodItem>
}

class XPTransaction {
    - transactionId: String
    - amount: int
    - source: String
    - timestamp: DateTime
    + record(): void
}

class Streak {
    - currentStreak: int
    - longestStreak: int
    - lastLogDate: Date
    + updateStreak(): void
    + resetStreak(): void
    + checkStreakMilestone(): Achievement
}

enum GoalType {
    LOSE_WEIGHT
    MAINTAIN_WEIGHT
    GAIN_MUSCLE
    IMPROVE_HEALTH
}

enum MealType {
    BREAKFAST
    LUNCH
    SNACK
    DINNER
}

enum QuestType {
    DAILY
    WEEKLY
    SPECIAL
}

enum Difficulty {
    EASY
    MEDIUM
    HARD
    LEGENDARY
}

' ===== RELATIONSHIPS =====

User "1" -- "1" UserProfile : has >
User "1" -- "*" MealPlan : receives >
User "1" -- "*" NutritionLog : maintains >
User "1" -- "*" UserQuest : participates >
User "1" -- "*" UserAchievement : earns >
User "1" -- "1" LeaderboardEntry : has >
User "1" -- "*" QuizAttempt : takes >
User "1" -- "*" XPTransaction : accumulates >
User "1" -- "1" Streak : tracks >
User "1" -- "*" AIInsight : receives >

MealPlan "1" *-- "4" Meal : contains >
NutritionLog "1" *-- "*" LogEntry : contains >
LogEntry "*" -- "1" FoodItem : references >

Quest "1" -- "*" UserQuest : tracked by >
Achievement "1" -- "*" UserAchievement : awarded as >

Quiz "1" *-- "*" QuizQuestion : contains >
Quiz "1" -- "*" QuizAttempt : generates >

@enduml
```

---

## 4. Design Rationale

### 4.1 Separation of Concerns
- **User vs. UserProfile:** Core authentication data is separated from health-specific profile data, enabling independent updates and improved security (sensitive health data is isolated).
- **Quest vs. UserQuest:** Quest definitions (templates) are decoupled from user-specific progress, supporting a many-to-many relationship where thousands of users can participate in the same quest independently.
- **Achievement vs. UserAchievement:** Same pattern — achievement definitions are reusable, with per-user tracking.

### 4.2 AI Integration
- The **AIInsight** class encapsulates AI-generated recommendations. It depends on **NutritionLog** data for input and references **FoodItem** for suggestions, maintaining a clean data flow from tracking to recommendation.
- **MealPlan.generatePlan()** delegates to the AI Engine, which uses **UserProfile** data (goals, preferences, allergies) to produce personalized plans.

### 4.3 Gamification Architecture
- The **XPTransaction** class provides an auditable log of all XP awards, supporting transparency and debugging.
- **Streak** is maintained as a separate entity for performance — streak checks happen frequently and benefit from isolation rather than querying the full NutritionLog.

---
