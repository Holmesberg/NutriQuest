# User Stories Document

---

**Course:** CSE242 — Advanced Software Engineering  
**Project:** NutriQuest — AI-Powered Gamified Nutrition & Healthy Eating Platform  

**Team Members:**

| # | Name | ID |
|---|------|----|
| 1 | Ali Nasser Sabry | 24P0248 |
| 2 | Mohamed Shaaban | 25P0400 |

---

## 1. Roles Definition

| Role | Description |
|------|-------------|
| **User** | A registered individual using NutriQuest to track nutrition, follow meal plans, and complete gamified challenges. |
| **Guest** | An unregistered visitor exploring the app's features before creating an account. |
| **Admin** | A system administrator managing content, quizzes, user reports, and platform configuration. |

---

## 2. User Stories with Acceptance Criteria

---

### US-01: User Registration

**As a** guest,  
**I want to** create an account by providing my name, email, password, and basic health information,  
**So that** I can access personalized nutrition features.

**Priority:** Must Have  
**Estimated Effort:** 5 Story Points  
**Related Requirements:** FR-01, NFR-08, NFR-09

**Acceptance Criteria:**

1. **Given** a guest is on the registration screen, **when** they fill in all required fields (name, email, password, date of birth) and tap "Start Your Quest," **then** the system creates the account and navigates to the dashboard.
2. **Given** a guest enters an email already registered, **when** they submit the form, **then** the system displays an error: "This email is already registered."
3. **Given** a guest enters a password shorter than 8 characters, **when** they submit, **then** the system displays a validation error: "Password must be at least 8 characters."
4. **Given** a guest completes registration, **when** the account is created, **then** the password is stored as a bcrypt hash, never in plain text.

---

### US-02: User Login

**As a** registered user,  
**I want to** log in with my email and password,  
**So that** I can access my personalized dashboard and continue my nutrition journey.

**Priority:** Must Have  
**Estimated Effort:** 3 Story Points  
**Related Requirements:** FR-02, NFR-11

**Acceptance Criteria:**

1. **Given** a user enters valid credentials, **when** they tap "Sign In," **then** the system authenticates them and displays the dashboard within 2 seconds.
2. **Given** a user enters incorrect credentials, **when** they tap "Sign In," **then** the system displays "Invalid email or password" without specifying which field is wrong.
3. **Given** a user is authenticated, **when** 30 minutes pass without interaction, **then** the session expires and the user is redirected to the login screen.

---

### US-03: Set Dietary Preferences

**As a** user,  
**I want to** set my dietary goal, preferences (e.g., halal, vegetarian, keto), and allergies during onboarding,  
**So that** the AI generates meal plans that match my specific needs.

**Priority:** Must Have  
**Estimated Effort:** 5 Story Points  
**Related Requirements:** FR-03, FR-06

**Acceptance Criteria:**

1. **Given** a new user completes registration, **when** they reach the onboarding step, **then** the system displays selectable dietary preference tags and a goal selector.
2. **Given** a user selects "Halal" and "Nut-Free," **when** they proceed, **then** all future meal suggestions exclude non-halal items and nut-containing ingredients.
3. **Given** a user changes their goal from "Lose Weight" to "Gain Muscle," **when** they save, **then** the system recalculates their caloric target and macronutrient ratios.

---

### US-04: View AI-Generated Meal Plan

**As a** user,  
**I want to** view my AI-generated daily meal plan with breakfast, lunch, snack, and dinner suggestions,  
**So that** I know what to eat to meet my nutritional goals.

**Priority:** Must Have  
**Estimated Effort:** 8 Story Points  
**Related Requirements:** FR-06, FR-07, NFR-02

**Acceptance Criteria:**

1. **Given** a user opens the Meal Planner, **when** the screen loads, **then** the system displays today's meal plan with 4 meals, each showing the meal name, ingredients, calorie count, and macronutrient breakdown (protein, carbs, fats).
2. **Given** a user views the meal plan, **when** the daily total is calculated, **then** it falls within ±5% of the user's caloric target.
3. **Given** a user has set "Vegetarian" as a preference, **when** viewing the plan, **then** no meal contains meat or fish.
4. **Given** a user taps the regenerate button, **when** processing completes (within 5 seconds), **then** a new meal plan is generated and displayed.

---

### US-05: Log a Meal

**As a** user,  
**I want to** search for and log food items I've eaten,  
**So that** I can track my daily caloric and macronutrient intake accurately.

**Priority:** Must Have  
**Estimated Effort:** 5 Story Points  
**Related Requirements:** FR-11, FR-12, FR-13

**Acceptance Criteria:**

1. **Given** a user types a food name in the search bar, **when** results appear, **then** each result shows the food name, calorie count, and serving size.
2. **Given** a user taps a food item, **when** it is added, **then** the system updates the daily calorie total and displays a confirmation toast notification.
3. **Given** a user has logged meals, **when** they view the tracker, **then** a "Today's Log" section appears showing all logged items with a running calorie total.
4. **Given** a user wants to remove a logged item, **when** they tap the remove button, **then** the item is deleted and the calorie total is recalculated.

---

### US-06: View Daily Nutrition Summary

**As a** user,  
**I want to** see a visual summary of my daily calorie intake, macronutrient breakdown, and water consumption,  
**So that** I can quickly assess whether I'm on track with my goals.

**Priority:** Must Have  
**Estimated Effort:** 5 Story Points  
**Related Requirements:** FR-13, FR-30

**Acceptance Criteria:**

1. **Given** a user is on the dashboard, **when** the page loads, **then** four summary cards are displayed: Calories, Protein, Water, and Steps — each showing current value vs. target.
2. **Given** a user has consumed 1,450 of 2,100 kcal, **when** viewing the calorie card, **then** the progress bar shows 69% filled.
3. **Given** a user views the macros section, **when** the donut chart renders, **then** it displays protein, carbs, and fats as labeled segments with percentages.

---

### US-07: Complete a Daily Quest

**As a** user,  
**I want to** view active daily quests and track my progress toward completing them,  
**So that** I earn XP and stay motivated to maintain healthy eating habits.

**Priority:** Must Have  
**Estimated Effort:** 8 Story Points  
**Related Requirements:** FR-17, FR-18

**Acceptance Criteria:**

1. **Given** a user opens the Quests screen, **when** the "Daily" tab is selected, **then** the system displays all active daily quests with title, description, difficulty badge, XP reward, and progress bar.
2. **Given** a quest requires eating 3 fruits and the user has logged 2, **when** viewing the quest, **then** the progress bar shows 66% (2/3).
3. **Given** a user completes all requirements of a quest, **when** progress reaches 100%, **then** the system awards XP, displays a congratulatory animation, and moves the quest to "Done."
4. **Given** daily quests reset at midnight, **when** a new day starts, **then** fresh daily quests are generated.

---

### US-08: Earn and View Achievements

**As a** user,  
**I want to** earn badges for reaching milestones (e.g., 7-day streak, first quiz completed),  
**So that** I feel a sense of accomplishment and can showcase my progress.

**Priority:** Must Have  
**Estimated Effort:** 5 Story Points  
**Related Requirements:** FR-20, FR-21

**Acceptance Criteria:**

1. **Given** a user opens the Achievements screen, **when** the page loads, **then** badges are displayed in a grid organized by category (Nutrition, Learning, Social), with earned badges in color and locked badges grayed out.
2. **Given** a user logs meals for 7 consecutive days, **when** the streak milestone is reached, **then** the "7-Day Streak" badge is unlocked and a notification is shown.
3. **Given** a user has earned 8 out of 24 badges, **when** viewing the achievements screen, **then** the header displays "8/24."

---

### US-09: View Leaderboard

**As a** user,  
**I want to** see my ranking compared to other users on a weekly leaderboard,  
**So that** I am motivated through friendly competition.

**Priority:** Should Have  
**Estimated Effort:** 5 Story Points  
**Related Requirements:** FR-22

**Acceptance Criteria:**

1. **Given** a user opens the Leaderboard, **when** the page loads, **then** the top 3 users are displayed on a podium with avatars, names, and XP.
2. **Given** the user is ranked 5th, **when** viewing the list below the podium, **then** their entry is visually highlighted with a distinct border/background.
3. **Given** a user switches between "This Week," "This Month," and "All Time" tabs, **when** tapping a tab, **then** the rankings update accordingly.

---

### US-10: Take a Nutrition Quiz

**As a** user,  
**I want to** take interactive nutrition quizzes with immediate feedback,  
**So that** I can improve my nutrition knowledge while earning XP.

**Priority:** Must Have  
**Estimated Effort:** 5 Story Points  
**Related Requirements:** FR-23, FR-24

**Acceptance Criteria:**

1. **Given** a user starts a quiz, **when** a question is displayed, **then** 4 answer options are shown and only one can be selected.
2. **Given** a user selects the correct answer, **when** they tap it, **then** the option turns green, the score increments, and an explanation is shown.
3. **Given** a user selects an incorrect answer, **when** they tap it, **then** the selected option turns red, the correct answer is highlighted green, and a corrective explanation is displayed.
4. **Given** a user completes all 5 questions, **when** the quiz ends, **then** a summary screen shows the total score and XP earned (score × 30 XP).

---

### US-11: Receive AI Nutrition Insights

**As a** user,  
**I want to** receive AI-generated insights about nutritional gaps in my daily intake,  
**So that** I can adjust my meals to meet micronutrient requirements.

**Priority:** Must Have  
**Estimated Effort:** 5 Story Points  
**Related Requirements:** FR-16, FR-25

**Acceptance Criteria:**

1. **Given** a user has logged meals for the day, **when** the AI detects a deficiency (e.g., low Vitamin C), **then** an insight card appears on the dashboard stating the specific gap and recommending foods.
2. **Given** an AI insight recommends spinach or bell peppers, **when** the user taps "View Suggested Meals," **then** the app navigates to the Meal Planner with iron/vitamin-C-rich options highlighted.
3. **Given** no nutritional gaps are detected, **when** the user views the dashboard, **then** the AI card displays an encouraging message (e.g., "Great job! You're meeting all your nutritional targets today!").

---

### US-12: Track Daily Streak

**As a** user,  
**I want to** see my current daily logging streak displayed prominently,  
**So that** I am motivated to maintain consistency.

**Priority:** Must Have  
**Estimated Effort:** 3 Story Points  
**Related Requirements:** FR-21

**Acceptance Criteria:**

1. **Given** a user has logged meals for 12 consecutive days, **when** viewing the dashboard header, **then** a fire icon with "12" is displayed in the streak badge.
2. **Given** a user misses logging for an entire day, **when** they open the app the next day, **then** the streak resets to 0 and a motivational message encourages them to start again.

---

### US-13: View Weekly Progress

**As a** user,  
**I want to** see a bar chart of my weekly calorie goal completion,  
**So that** I can identify patterns and adjust my habits.

**Priority:** Should Have  
**Estimated Effort:** 3 Story Points  
**Related Requirements:** FR-29, FR-30

**Acceptance Criteria:**

1. **Given** a user opens their profile, **when** the weekly chart section loads, **then** a bar chart displays 7 bars (Mon–Sun) representing daily calorie goal completion as a percentage.
2. **Given** today is Saturday, **when** viewing the chart, **then** Saturday's bar is visually distinct (highlighted) and Sunday's bar is empty/grayed out.

---

### US-14: Quick-Add Common Foods

**As a** user,  
**I want to** quickly log common items (water, coffee, banana, egg) with a single tap,  
**So that** tracking doesn't feel tedious for frequently consumed items.

**Priority:** Must Have  
**Estimated Effort:** 3 Story Points  
**Related Requirements:** FR-12

**Acceptance Criteria:**

1. **Given** a user is on the tracker screen, **when** the quick-add section loads, **then** 6 common food items are displayed with emoji icons and names.
2. **Given** a user taps "Water," **when** the item is logged, **then** a toast notification confirms "Added Water (0 kcal)" and the daily water count increments by 1.

---

### US-15: Admin Manages Quiz Content

**As an** admin,  
**I want to** add, edit, and remove quiz questions from the question bank,  
**So that** the educational content remains accurate, relevant, and up-to-date.

**Priority:** Should Have  
**Estimated Effort:** 5 Story Points  
**Related Requirements:** FR-23

**Acceptance Criteria:**

1. **Given** an admin is on the quiz management panel, **when** they add a new question with 4 options and mark one correct, **then** the question is saved and available in the quiz pool.
2. **Given** an admin edits an existing question, **when** they save changes, **then** the updated question appears in subsequent quizzes.
3. **Given** an admin deletes a question, **when** confirmed, **then** the question is removed from the active pool and no longer appears in quizzes.

---

## 3. User Story Map

| Epic | User Stories | Priority |
|------|-------------|----------|
| Onboarding & Authentication | US-01, US-02, US-03 | Must Have |
| AI Meal Planning | US-04, US-11 | Must Have |
| Nutrition Tracking | US-05, US-06, US-14 | Must Have |
| Gamification | US-07, US-08, US-09, US-12 | Must Have / Should Have |
| Education | US-10, US-15 | Must Have / Should Have |
| Analytics | US-13 | Should Have |

---

## 4. Story Point Summary

| Priority | Stories | Total Story Points |
|----------|---------|-------------------|
| Must Have | US-01 to US-08, US-10 to US-12, US-14 | 60 |
| Should Have | US-09, US-13, US-15 | 13 |
| **Total** | **15 User Stories** | **73 Story Points** |

---
