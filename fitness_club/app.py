from flask import Flask, render_template

app = Flask(__name__)

programs = [
    {
        "title": "Силовые тренировки",
        "image": "program_strength.svg",
        "description": "Максимальный прогресс, сила и стиль. Персональные циклы для роста мышц и устойчивости.",
        "price": "₽4 900"
    },
    {
        "title": "Кардио",
        "image": "program_cardio.svg",
        "description": "Энергичные занятия для выносливости, жиросжигания и здоровья сердца.",
        "price": "₽3 900"
    },
    {
        "title": "Йога",
        "image": "program_yoga.svg",
        "description": "Гибкость, баланс и внутренняя гармония в премиум студии.",
        "price": "₽3 500"
    },
    {
        "title": "Кроссфит",
        "image": "program_crossfit.svg",
        "description": "Высокая интенсивность, функциональная подготовка и мотивация команды.",
        "price": "₽5 200"
    },
    {
        "title": "Персональные тренировки",
        "image": "program_personal.svg",
        "description": "Индивидуальная программа, составленная с учетом целей и возможностей.",
        "price": "₽6 800"
    }
]

trainers = [
    {
        "name": "Алексей Морозов",
        "image": "trainer_1.svg",
        "specialty": "Силовой тренинг, функциональный фитнес",
        "experience": "12 лет"
    },
    {
        "name": "Мария Новикова",
        "image": "trainer_2.svg",
        "specialty": "Кардио, похудение, восстановление",
        "experience": "9 лет"
    },
    {
        "name": "Екатерина Иванова",
        "image": "trainer_3.svg",
        "specialty": "Йога, пилатес, стретчинг",
        "experience": "8 лет"
    }
]

plans = [
    {
        "title": "Базовый",
        "price": "₽3 200",
        "details": [
            "Доступ в зал 5 дней в неделю",
            "Групповые занятия",
            "Персональная консультация"
        ],
        "highlight": False
    },
    {
        "title": "Стандарт",
        "price": "₽5 500",
        "details": [
            "Безлимитный доступ к залу",
            "2 персональные тренировки",
            "Питательный план"
        ],
        "highlight": True
    },
    {
        "title": "Премиум",
        "price": "₽8 900",
        "details": [
            "VIP-доступ 24/7",
            "Неограниченные тренировки",
            "Персональный куратор"
        ],
        "highlight": False
    }
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/programs')
def programs_page():
    return render_template('programs.html', programs=programs)

@app.route('/trainers')
def trainers_page():
    return render_template('trainers.html', trainers=trainers)

@app.route('/pricing')
def pricing_page():
    return render_template('pricing.html', plans=plans)

@app.route('/contact')
def contact_page():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
