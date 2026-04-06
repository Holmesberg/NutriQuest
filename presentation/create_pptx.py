#!/usr/bin/env python3
"""Generate NutriQuest presentation as PPTX with screenshot placeholders."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Colors
GREEN_DARK = RGBColor(0x1B, 0x5E, 0x20)
GREEN = RGBColor(0x2E, 0x7D, 0x32)
GREEN_LIGHT = RGBColor(0x43, 0xA0, 0x47)
GREEN_BG = RGBColor(0xE8, 0xF5, 0xE9)
ORANGE = RGBColor(0xFF, 0x98, 0x00)
ORANGE_DARK = RGBColor(0xE6, 0x51, 0x00)
BLUE = RGBColor(0x42, 0xA5, 0xF5)
BLUE_DARK = RGBColor(0x15, 0x65, 0xC0)
PURPLE = RGBColor(0x5E, 0x35, 0xB1)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x1A, 0x1A, 0x1A)
DARK_BG = RGBColor(0x11, 0x11, 0x11)
GOLD = RGBColor(0xFF, 0xD7, 0x00)
GRAY = RGBColor(0x66, 0x66, 0x66)
LIGHT_GRAY = RGBColor(0xF8, 0xF9, 0xFA)
ACCENT_ORANGE = RGBColor(0xFF, 0x6B, 0x35)


def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_slide_gradient(slide, c1, c2):
    bg = slide.background
    fill = bg.fill
    fill.gradient()
    fill.gradient_stops[0].color.rgb = c1
    fill.gradient_stops[0].position = 0.0
    fill.gradient_stops[1].color.rgb = c2
    fill.gradient_stops[1].position = 1.0


def add_textbox(slide, left, top, width, height, text, font_size=18,
                bold=False, color=WHITE, alignment=PP_ALIGN.LEFT, font_name='Calibri'):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_bullet_list(slide, left, top, width, height, items, font_size=18, color=WHITE, bullet_color=None):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_after = Pt(8)
        # Arrow bullet
        run1 = p.add_run()
        run1.text = "→  "
        run1.font.size = Pt(font_size)
        run1.font.color.rgb = bullet_color or RGBColor(0x4C, 0xAF, 0x50)
        run1.font.bold = True
        run1.font.name = 'Calibri'
        run2 = p.add_run()
        run2.text = item
        run2.font.size = Pt(font_size)
        run2.font.color.rgb = color
        run2.font.name = 'Calibri'
    return txBox


def add_rounded_rect(slide, left, top, width, height, fill_color, line_color=None):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape


def add_slide_number(slide, num, color=WHITE):
    add_textbox(slide, 12.2, 7.0, 1.0, 0.4, str(num),
                font_size=12, color=color, alignment=PP_ALIGN.RIGHT)


def add_screenshot_placeholder(slide, left, top, width, height, label, bg_color=DARK_BG):
    """Add a dashed-border rectangle as a screenshot placeholder."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(0xF0, 0xF0, 0xF0)
    shape.line.color.rgb = RGBColor(0xBB, 0xBB, 0xBB)
    shape.line.width = Pt(2)
    shape.line.dash_style = 4  # dash

    tf = shape.text_frame
    tf.word_wrap = True
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Icon line
    p = tf.paragraphs[0]
    p.space_before = Pt(max(0, (height * 72 / 2) - 30))
    run = p.add_run()
    run.text = "📷"
    run.font.size = Pt(28)
    run.font.color.rgb = GRAY

    # Label
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    run2 = p2.add_run()
    run2.text = f"Insert Screenshot: {label}"
    run2.font.size = Pt(12)
    run2.font.color.rgb = GRAY
    run2.font.italic = True
    run2.font.name = 'Calibri'

    return shape


# ============================================================
# SLIDE 1: Title
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
set_slide_gradient(slide, GREEN_DARK, GREEN_LIGHT)

add_textbox(slide, 1, 1.0, 11.3, 0.5, "CSE242 — Advanced Software Engineering",
            font_size=16, color=RGBColor(0xDD, 0xFF, 0xDD), alignment=PP_ALIGN.CENTER)
add_textbox(slide, 1, 2.0, 11.3, 1.0, "NutriQuest",
            font_size=54, bold=True, color=WHITE, alignment=PP_ALIGN.CENTER)
add_textbox(slide, 1, 3.2, 11.3, 0.6, "AI-Powered Gamified Nutrition & Healthy Eating Platform",
            font_size=26, color=GOLD, alignment=PP_ALIGN.CENTER)
add_textbox(slide, 1, 4.5, 11.3, 0.8,
            "Ali Nasser Sabry — 24P0248\nMohamed Shaaban — 25P0400",
            font_size=18, color=WHITE, alignment=PP_ALIGN.CENTER)
add_textbox(slide, 1, 5.8, 11.3, 0.4, "Spring 2026",
            font_size=14, color=RGBColor(0xBB, 0xDD, 0xBB), alignment=PP_ALIGN.CENTER)
add_slide_number(slide, 1)


# ============================================================
# SLIDE 2: Problem
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)

add_textbox(slide, 0.8, 0.4, 6, 0.7, "The Problem", font_size=38, bold=True, color=WHITE)

items = [
    'Unhealthy diets are a leading risk factor for global disease burden (WHO)',
    '70%+ abandonment rate in traditional health apps within 30 days',
    'Generic dietary advice fails to account for individual needs',
    'Sustained behavioral change requires external motivation'
]
add_bullet_list(slide, 0.8, 1.4, 6.5, 4.5, items, font_size=18, color=WHITE, bullet_color=GREEN_LIGHT)

# Stat cards
card1 = add_rounded_rect(slide, 8.2, 1.6, 4.3, 1.8, RGBColor(0x22, 0x22, 0x22), RGBColor(0x44, 0x44, 0x44))
add_textbox(slide, 8.4, 1.7, 3.9, 1.0, "2.8B", font_size=44, bold=True, color=GREEN_LIGHT, alignment=PP_ALIGN.CENTER)
add_textbox(slide, 8.4, 2.5, 3.9, 0.6, "Adults overweight or obese globally", font_size=14, color=GRAY, alignment=PP_ALIGN.CENTER)

card2 = add_rounded_rect(slide, 8.2, 3.8, 4.3, 1.8, RGBColor(0x22, 0x22, 0x22), RGBColor(0x44, 0x44, 0x44))
add_textbox(slide, 8.4, 3.9, 3.9, 1.0, "70%", font_size=44, bold=True, color=GREEN_LIGHT, alignment=PP_ALIGN.CENTER)
add_textbox(slide, 8.4, 4.7, 3.9, 0.6, "Health app abandonment in first month", font_size=14, color=GRAY, alignment=PP_ALIGN.CENTER)

add_slide_number(slide, 2)


# ============================================================
# SLIDE 3: Solution - Three Pillars
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, LIGHT_GRAY)

add_textbox(slide, 0.8, 0.4, 11, 0.7, "Our Solution: Three Pillars", font_size=38, bold=True, color=BLACK)

# Pillar cards
for i, (icon, title, desc) in enumerate([
    ("🤖", "AI Personalization",
     "Adaptive meal plans, nutritional gap analysis, smart food recommendations tailored to each user"),
    ("🎮", "Gamification",
     "Quests, XP, levels, streaks, achievements, and leaderboards for sustained engagement"),
    ("📚", "Education",
     "Interactive quizzes, contextual micro-learning, and AI-curated nutrition tips")
]):
    x = 0.8 + i * 4.1
    card = add_rounded_rect(slide, x, 1.6, 3.8, 4.5, WHITE, RGBColor(0xE0, 0xE0, 0xE0))
    add_textbox(slide, x, 1.8, 3.8, 0.7, icon, font_size=40, alignment=PP_ALIGN.CENTER, color=BLACK)
    add_textbox(slide, x + 0.3, 2.7, 3.2, 0.5, title, font_size=22, bold=True, color=GREEN_DARK, alignment=PP_ALIGN.CENTER)
    add_textbox(slide, x + 0.3, 3.4, 3.2, 2.2, desc, font_size=16, color=GRAY, alignment=PP_ALIGN.CENTER)

add_slide_number(slide, 3, color=GRAY)


# ============================================================
# SLIDE 4: Key Features
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)

add_textbox(slide, 0.8, 0.4, 11, 0.7, "Key Features", font_size=38, bold=True, color=WHITE)

left_items = [
    'Smart Meal Planner — AI-generated daily plans with macro breakdown',
    'Nutrition Tracker — Search, log, and visualize daily intake',
    'Quest System — Daily/weekly/special challenges with XP',
    'Achievement Badges — Milestone rewards (streaks, quizzes, goals)'
]
right_items = [
    'Leaderboard — Social ranking and friendly competition',
    'Nutrition Quizzes — Interactive learning with instant feedback',
    'AI Insights — Real-time nutritional gap detection',
    'Progress Dashboard — Visual analytics and weekly trends'
]
add_bullet_list(slide, 0.8, 1.4, 5.8, 5.0, left_items, font_size=17, color=WHITE)
add_bullet_list(slide, 6.8, 1.4, 5.8, 5.0, right_items, font_size=17, color=WHITE)

add_slide_number(slide, 4)


# ============================================================
# SLIDE 5: Requirements Engineering
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_gradient(slide, GREEN_DARK, GREEN_LIGHT)

add_textbox(slide, 0.8, 0.4, 11, 0.7, "Requirements Engineering", font_size=38, bold=True, color=WHITE)

# Functional side
add_textbox(slide, 0.8, 1.3, 5.5, 0.5, "Functional (30 total)", font_size=24, bold=True, color=GOLD)
func_items = [
    ("User Management", "5 requirements"),
    ("AI Meal Planning", "5 requirements"),
    ("Nutrition Tracking", "6 requirements"),
    ("Gamification", "6 requirements"),
    ("Education & Quizzes", "3 requirements"),
    ("Social & Engagement", "3 requirements"),
    ("Analytics", "2 requirements"),
]
y = 2.0
for cat, count in func_items:
    add_textbox(slide, 1.0, y, 3.5, 0.35, cat, font_size=16, color=WHITE)
    add_textbox(slide, 4.5, y, 2.5, 0.35, count, font_size=16, color=RGBColor(0xDD, 0xFF, 0xDD))
    y += 0.42

# Non-Functional side
add_textbox(slide, 7.0, 1.3, 5.5, 0.5, "Non-Functional (22 total)", font_size=24, bold=True, color=GOLD)
nf_items = [
    ("Performance", "<2s response time"),
    ("Reliability", "99.9% uptime"),
    ("Security", "AES-256, bcrypt, GDPR"),
    ("Usability", "WCAG 2.1 AA"),
    ("Scalability", "Docker/K8s, microservices"),
    ("Compatibility", "iOS, Android, Web"),
]
y = 2.0
for cat, detail in nf_items:
    add_textbox(slide, 7.2, y, 3.0, 0.35, cat, font_size=16, color=WHITE)
    add_textbox(slide, 10.2, y, 3.0, 0.35, detail, font_size=16, color=RGBColor(0xDD, 0xFF, 0xDD))
    y += 0.42

add_slide_number(slide, 5)


# ============================================================
# SLIDE 6: User Stories
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, LIGHT_GRAY)

add_textbox(slide, 0.8, 0.4, 11, 0.7, "User Stories", font_size=38, bold=True, color=BLACK)
add_textbox(slide, 0.8, 1.1, 11, 0.5,
            "15 user stories across 3 roles  |  73 story points total",
            font_size=18, color=GRAY)

# Sample story
add_textbox(slide, 0.8, 1.8, 5.8, 0.5, "Sample: View AI Meal Plan", font_size=22, bold=True, color=GREEN_DARK)
add_textbox(slide, 0.8, 2.4, 5.8, 1.0,
            '"As a user, I want to view my AI-generated daily meal plan, so that I know what to eat to meet my nutritional goals."',
            font_size=15, color=GRAY)
add_textbox(slide, 0.8, 3.3, 5.8, 0.4, "Acceptance Criteria:", font_size=16, bold=True, color=BLACK)
ac_items = [
    'Displays 4 meals with name, calories, macros',
    'Daily total within ±5% of caloric target',
    'Respects dietary preferences (no meat for vegetarians)',
    'Regeneration completes within 5 seconds'
]
add_bullet_list(slide, 0.8, 3.7, 5.8, 3.0, ac_items, font_size=15, color=BLACK, bullet_color=GREEN)

# Epics table
add_textbox(slide, 7.2, 1.8, 5.3, 0.5, "Epics", font_size=22, bold=True, color=GREEN_DARK)
epics = [
    ("Onboarding & Auth", "US-01, 02, 03"),
    ("AI Meal Planning", "US-04, 11"),
    ("Nutrition Tracking", "US-05, 06, 14"),
    ("Gamification", "US-07, 08, 09, 12"),
    ("Education", "US-10, 15"),
    ("Analytics", "US-13"),
]
y = 2.5
for epic, stories in epics:
    card = add_rounded_rect(slide, 7.2, y, 5.3, 0.45, WHITE, RGBColor(0xE0, 0xE0, 0xE0))
    add_textbox(slide, 7.4, y + 0.02, 2.8, 0.4, epic, font_size=14, bold=True, color=BLACK)
    add_textbox(slide, 10.2, y + 0.02, 2.2, 0.4, stories, font_size=14, color=GRAY)
    y += 0.55

add_slide_number(slide, 6, color=GRAY)


# ============================================================
# SLIDE 7: UML Design (with screenshot placeholders)
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)

add_textbox(slide, 0.8, 0.3, 11, 0.6, "UML Design Models", font_size=38, bold=True, color=WHITE)

# Use Case side
add_textbox(slide, 0.8, 1.0, 5.8, 0.5, "Use Case Diagram", font_size=22, bold=True, color=GREEN_LIGHT)
add_textbox(slide, 0.8, 1.5, 5.8, 0.5,
            "5 Actors  •  12 Use Cases  •  Include/Extend relationships",
            font_size=14, color=GRAY)
add_screenshot_placeholder(slide, 0.8, 2.1, 5.8, 4.8, "Use Case Diagram")

# Class Diagram side
add_textbox(slide, 7.0, 1.0, 5.8, 0.5, "Class Diagram", font_size=22, bold=True, color=GREEN_LIGHT)
add_textbox(slide, 7.0, 1.5, 5.8, 0.5,
            "18 Classes  •  4 Enums  •  Color-coded by category",
            font_size=14, color=GRAY)
add_screenshot_placeholder(slide, 7.0, 2.1, 5.8, 4.8, "Class Diagram")

add_slide_number(slide, 7)


# ============================================================
# SLIDE 8: Prototype GUI (with screenshot placeholders)
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, LIGHT_GRAY)

add_textbox(slide, 0.8, 0.3, 11, 0.6, "Prototype GUI", font_size=38, bold=True, color=BLACK)
add_textbox(slide, 0.8, 0.9, 11, 0.4,
            "10 interactive screens built with HTML5 / CSS3 / JavaScript",
            font_size=17, color=GRAY)

# 2 rows x 5 cols of screenshot placeholders
screens = [
    "Login", "Register", "Dashboard", "Meal Plan", "Tracker",
    "Quests", "Quiz", "Leaderboard", "Achievements", "Profile"
]
for i, name in enumerate(screens):
    col = i % 5
    row = i // 5
    x = 0.5 + col * 2.5
    y = 1.5 + row * 2.9
    add_screenshot_placeholder(slide, x, y, 2.2, 2.6, name)

add_slide_number(slide, 8, color=GRAY)


# ============================================================
# SLIDE 9: COCOMO
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, DARK_BG)

add_textbox(slide, 0.8, 0.4, 11, 0.7, "Cost Estimation (Basic COCOMO)", font_size=38, bold=True, color=WHITE)

# Model parameters
add_textbox(slide, 0.8, 1.3, 5.5, 0.5, "Model Parameters", font_size=22, bold=True, color=GREEN_LIGHT)
params = [
    ("Project Type:", "Organic"),
    ("Estimated Size:", "13 KLOC"),
    ("Coefficients:", "a=2.4, b=1.05, c=2.5, d=0.38"),
]
y = 2.0
for label, val in params:
    add_textbox(slide, 1.0, y, 2.5, 0.35, label, font_size=16, color=GRAY)
    add_textbox(slide, 3.5, y, 3.0, 0.35, val, font_size=16, bold=True, color=WHITE)
    y += 0.42

add_textbox(slide, 0.8, 3.6, 5.5, 0.5, "Results", font_size=22, bold=True, color=GREEN_LIGHT)
results = [
    ("Effort:", "34.94 person-months"),
    ("Dev Time:", "9.70 months"),
    ("Team Size:", "~4 persons"),
]
y = 4.2
for label, val in results:
    add_textbox(slide, 1.0, y, 2.5, 0.35, label, font_size=16, color=GRAY)
    add_textbox(slide, 3.5, y, 3.0, 0.35, val, font_size=16, bold=True, color=WHITE)
    y += 0.42

# Cost breakdown
add_textbox(slide, 7.0, 1.3, 5.5, 0.5, "Cost Breakdown", font_size=22, bold=True, color=GREEN_LIGHT)

card = add_rounded_rect(slide, 7.0, 2.0, 5.3, 1.5, RGBColor(0x22, 0x22, 0x22), RGBColor(0x44, 0x44, 0x44))
add_textbox(slide, 7.2, 2.1, 4.9, 0.8, "$151,231", font_size=42, bold=True, color=GREEN_LIGHT, alignment=PP_ALIGN.CENTER)
add_textbox(slide, 7.2, 2.9, 4.9, 0.4, "Total Estimated Project Cost", font_size=14, color=GRAY, alignment=PP_ALIGN.CENTER)

costs = [
    ("Labor (34.94 PM × $3,500)", "$122,290"),
    ("Non-Labor (cloud, APIs)", "$9,215"),
    ("Contingency (15%)", "$19,726"),
]
y = 3.9
for label, val in costs:
    add_textbox(slide, 7.2, y, 3.5, 0.35, label, font_size=15, color=GRAY)
    add_textbox(slide, 10.7, y, 1.5, 0.35, val, font_size=15, bold=True, color=WHITE, alignment=PP_ALIGN.RIGHT)
    y += 0.42

add_slide_number(slide, 9)


# ============================================================
# SLIDE 10: Team Contributions
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_gradient(slide, GREEN_DARK, GREEN_LIGHT)

add_textbox(slide, 0.8, 0.4, 11, 0.7, "Individual Contributions", font_size=38, bold=True, color=WHITE)

# Ali card
card1 = add_rounded_rect(slide, 0.8, 1.5, 5.5, 5.0, RGBColor(0x1A, 0x4A, 0x1A), RGBColor(0x44, 0x88, 0x44))
add_textbox(slide, 1.1, 1.7, 4.9, 0.5, "Ali Nasser Sabry", font_size=24, bold=True, color=WHITE)
add_textbox(slide, 1.1, 2.2, 4.9, 0.35, "24P0248", font_size=14, color=RGBColor(0xBB, 0xDD, 0xBB))
ali_items = [
    'Requirements Document (FR + NFR)',
    'COCOMO Cost Estimation',
    'UML Use Case Diagram (draw.io)',
    'Final Report (assembly)'
]
add_bullet_list(slide, 1.1, 2.8, 4.9, 3.2, ali_items, font_size=16, color=WHITE, bullet_color=GOLD)

# Mohamed card
card2 = add_rounded_rect(slide, 7.0, 1.5, 5.5, 5.0, RGBColor(0x1A, 0x4A, 0x1A), RGBColor(0x44, 0x88, 0x44))
add_textbox(slide, 7.3, 1.7, 4.9, 0.5, "Mohamed Shaaban", font_size=24, bold=True, color=WHITE)
add_textbox(slide, 7.3, 2.2, 4.9, 0.35, "25P0400", font_size=14, color=RGBColor(0xBB, 0xDD, 0xBB))
mo_items = [
    'Project Proposal Document',
    'User Stories (with acceptance criteria)',
    'UML Class Diagram',
    'Prototype GUI (Lovable)',
    'PowerPoint Presentation'
]
add_bullet_list(slide, 7.3, 2.8, 4.9, 3.2, mo_items, font_size=16, color=WHITE, bullet_color=GOLD)

add_slide_number(slide, 10)


# ============================================================
# SLIDE 11: Thank You
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_gradient(slide, ACCENT_ORANGE, ORANGE)

add_textbox(slide, 1, 2.0, 11.3, 1.2, "Thank You",
            font_size=60, bold=True, color=WHITE, alignment=PP_ALIGN.CENTER)
add_textbox(slide, 1, 3.5, 11.3, 0.6, "Questions?",
            font_size=28, color=WHITE, alignment=PP_ALIGN.CENTER)
add_textbox(slide, 1, 4.8, 11.3, 0.5, "NutriQuest — Eat Smart. Play Smart. Live Smart.",
            font_size=20, color=RGBColor(0xFF, 0xEE, 0xDD), alignment=PP_ALIGN.CENTER)
add_textbox(slide, 1, 5.8, 11.3, 0.4,
            "Ali Nasser Sabry (24P0248)  |  Mohamed Shaaban (25P0400)",
            font_size=14, color=RGBColor(0xFF, 0xDD, 0xBB), alignment=PP_ALIGN.CENTER)
add_textbox(slide, 1, 6.2, 11.3, 0.4,
            "CSE242 — Advanced Software Engineering — Spring 2026",
            font_size=12, color=RGBColor(0xFF, 0xCC, 0xAA), alignment=PP_ALIGN.CENTER)
add_slide_number(slide, 11)


# ============================================================
# SAVE
# ============================================================
out_path = os.path.join(os.path.dirname(__file__), 'NutriQuest_Presentation.pptx')
prs.save(out_path)
print(f"Saved: {out_path}")
