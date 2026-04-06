// ===== NAVIGATION =====
function navigateTo(screenId) {
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
    const target = document.getElementById(screenId);
    if (target) {
        target.classList.add('active');
        target.scrollTop = 0;
    }
}

// ===== TOAST NOTIFICATIONS =====
function showToast(message) {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 2500);
}

// ===== FOOD TRACKER =====
let trackedItems = [];
let totalCalories = 0;

function addFoodItem(name, calories, serving) {
    trackedItems.push({ name, calories, serving });
    totalCalories += calories;
    updateTrackedList();
    showToast(`Added ${name} (${calories} kcal)`);
}

function updateTrackedList() {
    const section = document.getElementById('tracked-items');
    const list = document.getElementById('tracked-list');
    const total = document.getElementById('tracked-total');

    section.style.display = 'block';

    list.innerHTML = trackedItems.map((item, i) => `
        <div class="food-item" style="animation: fadeIn 0.3s ease">
            <div class="food-info">
                <h5>${item.name}</h5>
                <p>${item.serving} - ${item.calories} kcal</p>
            </div>
            <button class="add-btn" onclick="removeFood(${i})" style="background:#EF4444">
                <i class="fas fa-minus"></i>
            </button>
        </div>
    `).join('');

    total.textContent = `Total: ${totalCalories} kcal`;
}

function removeFood(index) {
    totalCalories -= trackedItems[index].calories;
    trackedItems.splice(index, 1);
    if (trackedItems.length === 0) {
        document.getElementById('tracked-items').style.display = 'none';
    } else {
        updateTrackedList();
    }
    showToast('Item removed');
}

function filterFoods() {
    const query = document.getElementById('food-search').value.toLowerCase();
    const items = document.querySelectorAll('#food-database .food-item');
    items.forEach(item => {
        const name = item.querySelector('h5').textContent.toLowerCase();
        item.style.display = name.includes(query) ? 'flex' : 'none';
    });
}

// ===== QUEST TABS =====
function switchQuestTab(btn, tabName) {
    document.querySelectorAll('.quest-tab').forEach(t => t.classList.remove('active'));
    document.querySelectorAll('.quest-panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('quest-' + tabName).classList.add('active');
}

// ===== QUIZ =====
const quizData = [
    {
        question: "Which vitamin is primarily obtained from sunlight exposure?",
        options: ["Vitamin A", "Vitamin B12", "Vitamin D", "Vitamin K"],
        correct: 2,
        explanation: "Vitamin D is synthesized in the skin when exposed to UVB radiation from sunlight. It's essential for calcium absorption and bone health."
    },
    {
        question: "How many grams of fiber should an adult consume daily?",
        options: ["5-10g", "15-20g", "25-35g", "50-60g"],
        correct: 2,
        explanation: "Adults should consume 25-35g of fiber daily. Fiber aids digestion, helps control blood sugar, and supports heart health."
    },
    {
        question: "Which mineral is most abundant in the human body?",
        options: ["Iron", "Calcium", "Potassium", "Zinc"],
        correct: 1,
        explanation: "Calcium is the most abundant mineral in the human body, with about 99% stored in bones and teeth."
    },
    {
        question: "Which food has the highest protein content per 100g?",
        options: ["Chicken breast", "Lentils", "Eggs", "Greek yogurt"],
        correct: 0,
        explanation: "Chicken breast contains about 31g of protein per 100g, making it one of the highest protein-dense foods."
    },
    {
        question: "What is the recommended daily water intake for adults?",
        options: ["1-2 liters", "2-3 liters", "4-5 liters", "6-7 liters"],
        correct: 1,
        explanation: "The general recommendation is about 2-3 liters (8-12 cups) of water per day, though individual needs vary based on activity level and climate."
    }
];

let currentQuestion = 0;
let quizScore = 0;

function answerQuiz(btn, isCorrectLegacy) {
    const options = document.querySelectorAll('.quiz-option');
    const correctIndex = quizData[currentQuestion].correct;

    options.forEach((opt, i) => {
        opt.classList.add('disabled');
        if (i === correctIndex) {
            opt.classList.add('correct');
        }
    });

    const clickedIndex = Array.from(options).indexOf(btn);
    if (clickedIndex === correctIndex) {
        quizScore++;
        document.getElementById('quiz-score').textContent = quizScore;
        document.getElementById('quiz-feedback-text').textContent =
            "Correct! " + quizData[currentQuestion].explanation;
    } else {
        btn.classList.add('wrong');
        document.getElementById('quiz-feedback-text').textContent =
            "Not quite. " + quizData[currentQuestion].explanation;
    }

    document.getElementById('quiz-feedback').style.display = 'block';
}

function nextQuestion() {
    currentQuestion++;
    if (currentQuestion >= quizData.length) {
        document.querySelector('.quiz-content').innerHTML = `
            <div style="text-align:center; padding-top: 60px;">
                <div style="font-size:64px; margin-bottom:20px;">🎉</div>
                <h2>Quiz Complete!</h2>
                <p style="font-size:18px; margin:12px 0;">Score: ${quizScore}/${quizData.length}</p>
                <p style="color:var(--text-secondary); margin-bottom:24px;">
                    ${quizScore >= 4 ? 'Excellent! You\'re a nutrition expert!' :
                      quizScore >= 2 ? 'Good job! Keep learning!' :
                      'Keep studying, you\'ll improve!'}
                </p>
                <p style="font-size:14px; color:var(--accent); font-weight:700;">
                    +${quizScore * 30} XP earned!
                </p>
                <button class="btn-primary" onclick="navigateTo('screen-quests')"
                    style="max-width:200px; margin:24px auto; background:var(--primary); color:white;">
                    Back to Quests
                </button>
            </div>`;
        return;
    }

    const q = quizData[currentQuestion];
    document.getElementById('quiz-current').textContent = currentQuestion + 1;
    document.getElementById('quiz-progress-fill').style.width = ((currentQuestion + 1) / quizData.length * 100) + '%';
    document.getElementById('quiz-question').innerHTML = `<h3>${q.question}</h3>`;
    document.getElementById('quiz-options').innerHTML = q.options.map((opt, i) =>
        `<button class="quiz-option" onclick="answerQuiz(this)">${opt}</button>`
    ).join('');
    document.getElementById('quiz-feedback').style.display = 'none';
}

// ===== MACRO CHART (Canvas) =====
function drawMacroChart() {
    const canvas = document.getElementById('macroChart');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    const centerX = 90, centerY = 90, radius = 70, lineWidth = 20;

    const data = [
        { value: 34, color: '#4CAF50' },  // Protein
        { value: 44, color: '#FF9800' },  // Carbs
        { value: 22, color: '#2196F3' }   // Fats
    ];

    let startAngle = -Math.PI / 2;

    data.forEach(segment => {
        const sliceAngle = (segment.value / 100) * 2 * Math.PI;
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, startAngle, startAngle + sliceAngle);
        ctx.strokeStyle = segment.color;
        ctx.lineWidth = lineWidth;
        ctx.lineCap = 'round';
        ctx.stroke();
        startAngle += sliceAngle + 0.04;
    });
}

// ===== INIT =====
document.addEventListener('DOMContentLoaded', () => {
    drawMacroChart();

    // Animate XP bar on dashboard load
    setTimeout(() => {
        const xpFill = document.querySelector('.xp-fill');
        if (xpFill) xpFill.style.width = '82%';
    }, 500);
});
