import streamlit as st
import pandas as pd

# ==============================
# TEXTS (Multi-language support)
# ==============================

TEXTS = {
    "en": {
        "app_title": "Math & AI Jobs Learning App",
        "tagline": "Explore functions, graphs, and how AI might affect different jobs (using fake data for learning).",
        "sidebar_lang": "Language / Idioma",
        "lang_english": "English",
        "lang_spanish": "Español",

        "tab_learn": "Learn Math",
        "tab_ai": "AI vs Jobs",

        # Learn tab
        "learn_heading": "Learn Math Concepts",
        "learn_intro": "Choose a topic to explore:",
        "topic_function": "What is a function?",
        "topic_linear": "Linear vs Nonlinear Graphs",
        "topic_tables": "Function Tables",

        "learn_function_title": "What is a function?",
        "learn_function_body": (
            "A **function** is a rule that gives **exactly one output** for each input.\n\n"
            "**Example that *is* a function:**\n\n"
            "| x | y |\n"
            "|---|---|\n"
            "| 1 | 3 |\n"
            "| 2 | 5 |\n"
            "| 3 | 7 |\n\n"
            "Each input value (1, 2, 3) has only one output.\n\n"
            "**Example that is *not* a function:**\n\n"
            "| x | y |\n"
            "|---|---|\n"
            "| 1 | 3 |\n"
            "| 1 | 5 |\n\n"
            "Here, **x = 1** has two different outputs (3 and 5), so this is **not** a function."
        ),
        "function_quiz_question": (
            "Quiz: Is this relation a function?\n\n"
            "(2, 4), (3, 9), (4, 16), (5, 25)"
        ),
        "option_yes": "Yes",
        "option_no": "No",
        "function_quiz_correct": "✅ Correct! Every input x has exactly one output y, so this *is* a function.",
        "function_quiz_wrong": "❌ Not quite. It actually *is* a function: each x value has only one y.",

        "learn_linear_title": "Linear vs Nonlinear Graphs",
        "learn_linear_body": (
            "A **linear graph** is a **straight line**.\n\n"
            "In a linear function, the change (difference) in y is the **same every step** in x.\n\n"
            "**Example of a linear pattern:**\n\n"
            "| Year | Probability |\n"
            "|------|-------------|\n"
            "| 2024 | 10%         |\n"
            "| 2025 | 20%         |\n"
            "| 2026 | 30%         |\n"
            "| 2027 | 40%         |\n\n"
            "Differences: +10, +10, +10 → linear.\n\n"
            "**Example of a nonlinear pattern:**\n\n"
            "| Year | Probability |\n"
            "|------|-------------|\n"
            "| 2024 | 10%         |\n"
            "| 2025 | 15%         |\n"
            "| 2026 | 25%         |\n"
            "| 2027 | 40%         |\n\n"
            "Differences: +5, +10, +15 → not equal → **nonlinear**."
        ),

        "learn_tables_title": "Function Tables",
        "learn_tables_body": (
            "A **function table** shows input values (x) and their outputs (y).\n\n"
            "Example rule: **y = 2x + 1**\n\n"
            "| x | y |\n"
            "|---|---|\n"
            "| 0 | 1 |\n"
            "| 1 | 3 |\n"
            "| 2 | 5 |\n"
            "| 3 | 7 |\n\n"
            "Each row follows the rule y = 2x + 1."
        ),
        "table_quiz_question": (
            "Quiz: For the rule y = 3x, what is y when x = 4?"
        ),
        "table_quiz_correct": "✅ Correct! y = 3 × 4 = 12.",
        "table_quiz_wrong": "❌ Not quite. The correct answer is 12, because y = 3 × 4.",

        # AI vs Jobs tab
        "ai_heading": "AI vs Jobs Simulator",
        "ai_intro": (
            "Choose a job to see **approximate** probabilities of AI automating parts of that job "
            "from 2024 to 2030. These are loosely inspired by research on automation risk but are "
            "still simplified estimates for learning math, **not real predictions**."
        ),
        "job_select_label": "Select a job:",
        "table_title": "AI automation probability per year",
        "fake_warning": (
            "⚠️ These numbers are rough estimates inspired by research on automation risk. "
            "They are simplified and only for learning math, not for real career decisions."
        ),
        "math_result_title": "Math Result",
        "is_function_label": "Is this relation a function?",
        "is_linear_label": "Is the graph linear?",
        "yes_label": "Yes",
        "no_label": "No",
        "linear_explain": (
            "Because the probability changes by the **same amount each year**, the graph is a straight line "
            "(a **linear** function)."
        ),
        "nonlinear_explain": (
            "Because the probability does **not** change by the same amount each year, the graph is "
            "**nonlinear** (not a straight line)."
        ),
        "differences_title": "Differences between consecutive years",
        "differences_caption": "If these differences are all the same, the graph is linear.",
    },

    "es": {
        "app_title": "App de Matemáticas y Trabajos con IA",
        "tagline": "Explora funciones, gráficas y cómo la IA podría afectar diferentes trabajos (usando datos falsos para aprender).",
        "sidebar_lang": "Idioma / Language",
        "lang_english": "Inglés",
        "lang_spanish": "Español",

        "tab_learn": "Aprender Matemáticas",
        "tab_ai": "IA vs Trabajos",

        # Learn tab
        "learn_heading": "Aprende conceptos de matemáticas",
        "learn_intro": "Elige un tema para explorar:",
        "topic_function": "¿Qué es una función?",
        "topic_linear": "Gráficas lineales y no lineales",
        "topic_tables": "Tablas de función",

        "learn_function_title": "¿Qué es una función?",
        "learn_function_body": (
            "Una **función** es una regla que da **exactamente una salida** para cada entrada.\n\n"
            "**Ejemplo que SÍ es una función:**\n\n"
            "| x | y |\n"
            "|---|---|\n"
            "| 1 | 3 |\n"
            "| 2 | 5 |\n"
            "| 3 | 7 |\n\n"
            "Cada valor de entrada (1, 2, 3) tiene solo una salida.\n\n"
            "**Ejemplo que NO es una función:**\n\n"
            "| x | y |\n"
            "|---|---|\n"
            "| 1 | 3 |\n"
            "| 1 | 5 |\n\n"
            "Aquí, **x = 1** tiene dos salidas diferentes (3 y 5), así que **no** es una función."
        ),
        "function_quiz_question": (
            "Pregunta: ¿Esta relación es una función?\n\n"
            "(2, 4), (3, 9), (4, 16), (5, 25)"
        ),
        "option_yes": "Sí",
        "option_no": "No",
        "function_quiz_correct": "✅ ¡Correcto! Cada x tiene exactamente un y, así que SÍ es una función.",
        "function_quiz_wrong": "❌ No exactamente. En realidad SÍ es una función: cada valor de x tiene solo un y.",

        "learn_linear_title": "Gráficas lineales y no lineales",
        "learn_linear_body": (
            "Una **gráfica lineal** es una **línea recta**.\n\n"
            "En una función lineal, el cambio (diferencia) en y es el **mismo en cada paso** de x.\n\n"
            "**Ejemplo de patrón lineal:**\n\n"
            "| Año | Probabilidad |\n"
            "|-----|--------------|\n"
            "| 2024 | 10%         |\n"
            "| 2025 | 20%         |\n"
            "| 2026 | 30%         |\n"
            "| 2027 | 40%         |\n\n"
            "Diferencias: +10, +10, +10 → lineal.\n\n"
            "**Ejemplo de patrón no lineal:**\n\n"
            "| Año | Probabilidad |\n"
            "|-----|--------------|\n"
            "| 2024 | 10%         |\n"
            "| 2025 | 15%         |\n"
            "| 2026 | 25%         |\n"
            "| 2027 | 40%         |\n\n"
            "Diferencias: +5, +10, +15 → no son iguales → **no lineal**."
        ),

        "learn_tables_title": "Tablas de función",
        "learn_tables_body": (
            "Una **tabla de función** muestra valores de entrada (x) y sus salidas (y).\n\n"
            "Ejemplo de regla: **y = 2x + 1**\n\n"
            "| x | y |\n"
            "|---|---|\n"
            "| 0 | 1 |\n"
            "| 1 | 3 |\n"
            "| 2 | 5 |\n"
            "| 3 | 7 |\n\n"
            "Cada fila sigue la regla y = 2x + 1."
        ),
        "table_quiz_question": (
            "Pregunta: Para la regla y = 3x, ¿cuánto vale y cuando x = 4?"
        ),
        "table_quiz_correct": "✅ ¡Correcto! y = 3 × 4 = 12.",
        "table_quiz_wrong": "❌ No exactamente. La respuesta correcta es 12, porque y = 3 × 4.",

        # AI vs Jobs tab
        "ai_heading": "Simulador IA vs Trabajos",
        "ai_intro": (
            "Elige un trabajo para ver probabilidades **aproximadas** de que la IA automatice partes "
            "de ese trabajo desde 2024 hasta 2030. Están inspiradas en estudios sobre riesgo de automatización, "
            "pero siguen siendo estimaciones simples para aprender matemáticas, **no predicciones reales**."
        ),
        "job_select_label": "Elige un trabajo:",
        "table_title": "Probabilidad de automatización por año",
        "fake_warning": (
            "⚠️ Estos números son estimaciones aproximadas inspiradas en estudios sobre riesgo de automatización. "
            "Son simplificaciones para aprender matemáticas, no deben usarse para tomar decisiones reales de carrera."
        ),
        "math_result_title": "Resultado matemático",
        "is_function_label": "¿Esta relación es una función?",
        "is_linear_label": "¿La gráfica es lineal?",
        "yes_label": "Sí",
        "no_label": "No",
        "linear_explain": (
            "Como la probabilidad cambia por la **misma cantidad cada año**, la gráfica es una línea recta "
            "(una función **lineal**)."
        ),
        "nonlinear_explain": (
            "Como la probabilidad **no** cambia por la misma cantidad cada año, la gráfica es "
            "**no lineal** (no es una línea recta)."
        ),
        "differences_title": "Diferencias entre años consecutivos",
        "differences_caption": "Si todas estas diferencias son iguales, la gráfica es lineal.",
    },

    "ar": {
        "app_title": "تطبيق تعلّم الرياضيات والوظائف مع الذكاء الاصطناعي",
        "tagline": "استكشف الدوال، والرسوم البيانية، وكيف يمكن أن يؤثر الذكاء الاصطناعي على بعض الوظائف (لأغراض تعليمية فقط).",
        "sidebar_lang": "اللغة / Language",
        "lang_english": "الإنجليزية",
        "lang_spanish": "الإسبانية",
        "lang_arabic": "العربية",

        "tab_learn": "تعلّم الرياضيات",
        "tab_ai": "الذكاء الاصطناعي والوظائف",

        # Learn tab
        "learn_heading": "تعلّم مفاهيم في الرياضيات",
        "learn_intro": "اختر موضوعًا للاستكشاف:",
        "topic_function": "ما هي الدالة؟",
        "topic_linear": "الرسوم البيانية الخطية وغير الخطية",
        "topic_tables": "جداول الدوال",

        "learn_function_title": "ما هي الدالة؟",
        "learn_function_body": (
            "**الدالة** هي قاعدة تعطي **قيمة مخرَج واحدة فقط** لكل قيمة دخل.\n\n"
            "**مثال يُعتبر دالة:**\n\n"
            "| x | y |\n"
            "|---|---|\n"
            "| 1 | 3 |\n"
            "| 2 | 5 |\n"
            "| 3 | 7 |\n\n"
            "كل قيمة دخل (1، 2، 3) لها قيمة خرج واحدة فقط.\n\n"
            "**مثال لا يُعتبر دالة:**\n\n"
            "| x | y |\n"
            "|---|---|\n"
            "| 1 | 3 |\n"
            "| 1 | 5 |\n\n"
            "هنا، **x = 1** لها قيمتا خرج مختلفتان (3 و 5)، لذلك هذا **ليس** دالة."
        ),
        "function_quiz_question": (
            "سؤال: هل هذه العلاقة دالة؟\n\n"
            "(2, 4), (3, 9), (4, 16), (5, 25)"
        ),
        "option_yes": "نعم",
        "option_no": "لا",
        "function_quiz_correct": "✅ صحيح! لكل قيمة x قيمة y واحدة فقط، لذلك هذه دالة.",
        "function_quiz_wrong": "❌ ليست الإجابة الصحيحة. في الحقيقة هذه دالة لأن كل x لها y واحدة فقط.",

        "learn_linear_title": "الرسوم البيانية الخطية وغير الخطية",
        "learn_linear_body": (
            "الرسمة **الخطية** هي **خط مستقيم**.\n\n"
            "في الدالة الخطية يكون التغيّر في y **نفسه في كل خطوة** في x.\n\n"
            "**مثال على نمط خطي:**\n\n"
            "| السنة | الاحتمال |\n"
            "|------|-----------|\n"
            "| 2024 | 10%       |\n"
            "| 2025 | 20%       |\n"
            "| 2026 | 30%       |\n"
            "| 2027 | 40%       |\n\n"
            "الفروق: +10، +10، +10 → خطي.\n\n"
            "**مثال على نمط غير خطي:**\n\n"
            "| السنة | الاحتمال |\n"
            "|------|-----------|\n"
            "| 2024 | 10%       |\n"
            "| 2025 | 15%       |\n"
            "| 2026 | 25%       |\n"
            "| 2027 | 40%       |\n\n"
            "الفروق: +5، +10، +15 → ليست متساوية → **غير خطي**."
        ),

        "learn_tables_title": "جداول الدوال",
        "learn_tables_body": (
            "يُظهر **جدول الدالة** قيم الدخل (x) وقيم الخرج (y).\n\n"
            "مثال على قاعدة: **y = 2x + 1**\n\n"
            "| x | y |\n"
            "|---|---|\n"
            "| 0 | 1 |\n"
            "| 1 | 3 |\n"
            "| 2 | 5 |\n"
            "| 3 | 7 |\n\n"
            "كل سطر يتبع القاعدة y = 2x + 1."
        ),
        "table_quiz_question": (
            "سؤال: حسب القاعدة y = 3x، ما قيمة y عندما تكون x = 4؟"
        ),
        "table_quiz_correct": "✅ صحيح! ‏y = 3 × 4 = 12.",
        "table_quiz_wrong": "❌ ليست الإجابة الصحيحة. القيمة الصحيحة هي 12 لأن y = 3 × 4.",

        # AI vs Jobs tab
        "ai_heading": "محاكي الذكاء الاصطناعي والوظائف",
        "ai_intro": (
            "اختر وظيفة لتشاهد **تقديرات تقريبية** لاحتمال أن يقوم الذكاء الاصطناعي بأتمتة جزء من هذه "
            "الوظيفة بين 2024 و 2030. هذه الأرقام مستوحاة من دراسات عن خطر الأتمتة لكنها ما زالت "
            "تقديرات مبسَّطة من أجل تعلّم الرياضيات، وليست تنبؤات حقيقية."
        ),
        "job_select_label": "اختر وظيفة:",
        "table_title": "احتمال الأتمتة حسب السنة",
        "fake_warning": (
            "⚠️ هذه الأرقام تقديرات تقريبية مبسَّطة لتعلّم الرياضيات، ولا يجب استخدامها لاتخاذ قرارات "
            "حقيقية بخصوص المهنة."
        ),
        "math_result_title": "النتيجة الرياضية",
        "is_function_label": "هل هذه العلاقة دالة؟",
        "is_linear_label": "هل الرسم البياني خطي؟",
        "yes_label": "نعم",
        "no_label": "لا",
        "linear_explain": (
            "لأن الاحتمال يتغيّر بالمقدار **نفسه كل سنة**، يكون الرسم البياني خطًا مستقيمًا "
            "(أي دالة **خطية**)."
        ),
        "nonlinear_explain": (
            "لأن الاحتمال **لا** يتغيّر بالمقدار نفسه كل سنة، يكون الرسم البياني "
            "**غير خطي** (ليس خطًا مستقيمًا)."
        ),
        "differences_title": "الفروق بين السنوات المتتالية",
        "differences_caption": "إذا كانت كل هذه الفروق متساوية، فإن الرسم البياني خطي.",
    },
}

YEARS = list(range(2024, 2031))  # 2024–2030 inclusive

# Fake but more "realistic-feeling" AI automation probabilities for each job
# NOTE: These are STILL simplified estimates for learning and NOT real predictions.
# Values loosely reflect that routine digital tasks are easier to automate than
# complex human-facing or highly regulated work. Some extra "dummy" jobs are
# included with perfectly linear patterns so students can clearly see linear vs
# nonlinear graphs.
JOB_DATA = {
    # Many parts of teaching require human interaction and judgement; automation grows slowly.
    "Teacher":  [8, 9, 10, 12, 14, 16, 18],   # ≈ 10–20% range by 2030
    # Medicine is highly regulated; automation mostly supports diagnosis/admin work.
    "Doctor":   [4, 4, 5, 6, 7, 8, 9],        # stays under ~10%
    # Engineering has many digital tasks and tools; more room for partial automation.
    "Engineer": [12, 14, 16, 19, 22, 26, 30], # grows into ~30% range
    # ----- Dummy jobs with perfectly linear patterns for teaching -----
    "Data Entry":   [10, 15, 20, 25, 30, 35, 40],  # +5 each year
    "Factory Operator": [20, 25, 30, 35, 40, 45, 50],  # +5 each year
    "Retail Assistant": [5, 10, 15, 20, 25, 30, 35],   # +5 each year
}


# ====================
# Global page settings
# ====================

st.set_page_config(
    page_title="Math & AI Jobs Learning App",
    page_icon="📈",
    layout="wide",
)


# ======================
# Utility / math helpers
# ======================

def get_text(key: str) -> str:
    lang = st.session_state.get("lang", "en")
    return TEXTS[lang][key]


def is_function(xs, ys) -> bool:
    """Check if (x, y) pairs represent a function (no repeated x with different y)."""
    seen = {}
    for x, y in zip(xs, ys):
        if x in seen and seen[x] != y:
            return False
        seen[x] = y
    return True


def is_linear(ys) -> bool:
    """Check if y-values form a linear pattern: equal differences."""
    if len(ys) < 3:
        return True
    diffs = [ys[i] - ys[i - 1] for i in range(1, len(ys))]
    return all(d == diffs[0] for d in diffs[1:])


# ===============
# Styling / theme
# ===============


def inject_custom_css():
    """Inject a light, modern theme using CSS, without changing Streamlit's core layout."""
    st.markdown(
        """
        <style>
        /* Make the main app a bit wider and cleaner with good contrast */
        div[data-testid="stAppViewContainer"] {
            background: #ffffff;
        }

        div[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #111827, #1f2937);
            color: #e5e7eb;
        }

        div[data-testid="stSidebar"] * {
            color: #e5e7eb !important;
        }

        /* Card-like containers for main content */
        .app-card {
            background: #ffffff;
            padding: 1.5rem 1.75rem;
            border-radius: 1.1rem;
            box-shadow: 0 18px 45px rgba(15, 23, 42, 0.10);
            border: 1px solid rgba(148, 163, 184, 0.25);
        }

        /* More compact cards (good for short info blocks) */
        .app-card-info {
            background: #ffffff;
            padding: 0.9rem 1.2rem;
            border-radius: 1.1rem;
            box-shadow: 0 18px 45px rgba(15, 23, 42, 0.10);
            border: 1px solid rgba(148, 163, 184, 0.25);
        }

        /* Ensure text inside cards is dark enough */
        .app-card h1,
        .app-card h2,
        .app-card h3,
        .app-card h4,
        .app-card p,
        .app-card label,
        .app-card span {
            color: #0f172a !important;
        }

        /* Global markdown/text color to avoid washed-out content */
        div[data-testid="stMarkdownContainer"] * {
            color: #111827 !important;
        }

        /* Streamlit captions (like the note under the differences table) */
        div[data-testid="stCaptionContainer"] * {
            color: #4b5563 !important;  /* darker gray for readability */
            font-size: 0.9rem !important;
        }

        /* Radio/checkbox labels */
        label[data-testid="stWidgetLabel"] > div {
            color: #111827 !important;
            font-weight: 500;
        }

        /* Primary buttons (e.g., "Check my answer") */
        div.stButton > button {
            background: linear-gradient(135deg, #4f46e5, #6366f1) !important;
            color: #ffffff !important;
            border-radius: 999px !important;
            padding: 0.45rem 1.4rem !important;
            border: none !important;
            font-weight: 600 !important;
            box-shadow: 0 10px 25px rgba(79, 70, 229, 0.35);
        }

        div.stButton > button:hover {
            background: linear-gradient(135deg, #4338ca, #4f46e5) !important;
            box-shadow: 0 12px 30px rgba(79, 70, 229, 0.45);
        }

        /* Text input for quizzes: light background and dark text */
        div[data-testid="stTextInput"] input {
            background-color: #ffffff !important;
            color: #111827 !important;
            border-radius: 0.75rem !important;
            border: 1px solid #cbd5e1 !important;
            padding: 0.4rem 0.75rem !important;
        }

        /* Nicer tabs */
        div[data-baseweb="tab-list"] {
            gap: 0.5rem;
        }

        button[role="tab"] {
            border-radius: 999px !important;
            border: 1px solid rgba(148, 163, 184, 0.4) !important;
            padding: 0.45rem 1.2rem !important;
            font-weight: 600 !important;
        }

        button[role="tab"][aria-selected="true"] {
            background: linear-gradient(135deg, #4f46e5, #6366f1) !important;
            color: white !important;
            border-color: transparent !important;
        }

        /* Slightly round tables and charts */
        .stDataFrame, .stTable, .stPlotlyChart, .stAltairChart, .stVegaLiteChart {
            border-radius: 0.8rem;
            overflow: hidden;
            box-shadow: 0 10px 35px rgba(15, 23, 42, 0.08);
        }

        /* Quiz feedback spacing */
        .element-container .stSuccess, .element-container .stError, .element-container .stInfo {
            margin-top: 0.75rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============
# Learn pages
# ============

def render_learn_tab():
    with st.container():
        st.markdown(
            f"<div class='app-card'><h2>{get_text('learn_heading')}</h2>"
            f"<p style='margin-bottom: 0;'>{get_text('learn_intro')}</p></div>",
            unsafe_allow_html=True,
        )

    topic = st.radio(
        label="",
        options=[
            "function",
            "linear",
            "tables",
        ],
        format_func=lambda x: {
            "function": get_text("topic_function"),
            "linear": get_text("topic_linear"),
            "tables": get_text("topic_tables"),
        }[x],
    )

    if topic == "function":
        st.subheader(get_text("learn_function_title"))
        st.markdown(get_text("learn_function_body"))

        st.markdown("---")
        st.markdown(f"**{get_text('function_quiz_question')}**")
        answer = st.radio(
            "",
            options=["yes", "no"],
            format_func=lambda x: get_text("option_yes") if x == "yes" else get_text("option_no"),
            key="function_quiz_answer",
        )

        # Show feedback only after the student clicks the button
        if st.button("Check my answer", key="function_quiz_check"):
            st.session_state["function_quiz_submitted"] = True

        if st.session_state.get("function_quiz_submitted") and answer:
            if answer == "yes":
                st.success(get_text("function_quiz_correct"))
            else:
                st.error(get_text("function_quiz_wrong"))

    elif topic == "linear":
        st.subheader(get_text("learn_linear_title"))
        st.markdown(get_text("learn_linear_body"))

    elif topic == "tables":
        st.subheader(get_text("learn_tables_title"))
        st.markdown(get_text("learn_tables_body"))

        st.markdown("---")
        st.markdown(f"**{get_text('table_quiz_question')}**")
        user_answer = st.text_input("", key="table_quiz_input")

        # Check answer only when the button is pressed
        if st.button("Check my answer", key="table_quiz_check"):
            st.session_state["table_quiz_submitted"] = True

        if st.session_state.get("table_quiz_submitted") and user_answer:
            if user_answer.strip() == "12":
                st.success(get_text("table_quiz_correct"))
            else:
                st.error(get_text("table_quiz_wrong"))


# ==================
# AI vs Jobs section
# ==================

def render_ai_tab():
    # Top hero card with description and job selector
    top_col1, top_col2 = st.columns([2.2, 1.3])

    with top_col1:
        st.markdown(
            f"<div class='app-card'><h2>{get_text('ai_heading')}</h2>"
            f"<p style='margin-bottom: 0.75rem;'>{get_text('ai_intro')}</p></div>",
            unsafe_allow_html=True,
        )

    with top_col2:
        st.markdown(
            "<div class='app-card'>"
            f"<h4 style='margin-top: 0;'>{get_text('job_select_label')}</h4>",
            unsafe_allow_html=True,
        )
        job = st.selectbox("", options=list(JOB_DATA.keys()), key="job_select")
        st.markdown("</div>", unsafe_allow_html=True)

    probs = JOB_DATA[job]
    df = pd.DataFrame({"Year": YEARS, "Probability (%)": probs}).set_index("Year")

    # Table and graph side by side
    table_col, chart_col = st.columns([1.3, 1.7])

    with table_col:
        st.markdown(
            f"<div class='app-card'><h3 style='margin-top: 0;'>{get_text('table_title')}</h3>",
            unsafe_allow_html=True,
        )
        st.caption(get_text("fake_warning"))
        st.dataframe(df)
        st.markdown("</div>", unsafe_allow_html=True)

    with chart_col:
        st.markdown(
            "<div class='app-card'><h3 style='margin-top: 0;'>Graph</h3>",
            unsafe_allow_html=True,
        )
        st.line_chart(df)
        st.markdown("</div>", unsafe_allow_html=True)

    # Math properties
    func = is_function(YEARS, probs)
    linear = is_linear(probs)

    st.markdown("<br>", unsafe_allow_html=True)

    metrics_col1, metrics_col2 = st.columns(2)
    with metrics_col1:
        st.markdown(
            f"<div class='app-card'><h3 style='margin-top: 0;'>{get_text('math_result_title')}</h3>",
            unsafe_allow_html=True,
        )
        col1, col2 = st.columns(2)
        with col1:
            st.metric(get_text("is_function_label"), get_text("yes_label") if func else get_text("no_label"))
        with col2:
            st.metric(get_text("is_linear_label"), get_text("yes_label") if linear else get_text("no_label"))
        st.markdown("</div>", unsafe_allow_html=True)

    with metrics_col2:
        st.markdown("<div class='app-card-info'>", unsafe_allow_html=True)
        if linear:
            st.info(get_text("linear_explain"))
        else:
            st.info(get_text("nonlinear_explain"))
        st.markdown("</div>", unsafe_allow_html=True)

    # Show differences between years to visually teach linearity
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        f"<div class='app-card'><h3 style='margin-top: 0;'>{get_text('differences_title')}</h3>",
        unsafe_allow_html=True,
    )
    diffs = [probs[i] - probs[i - 1] for i in range(1, len(probs))]
    diff_df = pd.DataFrame(
        {
            "From Year": YEARS[:-1],
            "To Year": YEARS[1:],
            "Difference in Probability": diffs,
        }
    )
    st.caption(get_text("differences_caption"))
    diff_display = diff_df.set_index("From Year")
    # Center-align table contents and headers for a cleaner layout
    styled_diff = (
        diff_display.style
        .set_properties(**{"text-align": "center"})
        .set_table_styles(
            [
                {
                    "selector": "th",
                    "props": [("text-align", "center")],
                }
            ]
        )
    )
    st.table(styled_diff)
    st.markdown("</div>", unsafe_allow_html=True)


# ==========
# Main app
# ==========

def main():
    # Read current language (default to English) without raising KeyError
    current_lang = st.session_state.get("lang", "en")

    # Apply custom styling
    inject_custom_css()

    # Sidebar language selection
    lang_label = get_text("sidebar_lang") if "lang" in st.session_state else "Language / Idioma"
    lang_options = ["en", "es", "ar"]
    lang_choice = st.sidebar.selectbox(
        lang_label,
        options=lang_options,
        format_func=lambda x: (
            TEXTS["en"]["lang_english"]
            if x == "en"
            else TEXTS["es"]["lang_spanish"]
            if x == "es"
            else TEXTS["ar"]["lang_arabic"]
        ),
        index=lang_options.index(current_lang) if current_lang in lang_options else 0,
    )
    st.session_state["lang"] = lang_choice

    # Title & tagline in a hero-style card
    st.markdown(
        f"""
        <div class="app-card" style="margin-bottom: 1.25rem;">
            <div style="display:flex; align-items:flex-start; justify-content:space-between; gap:1.5rem;">
                <div>
                    <h1 style="margin-bottom:0.35rem;">{get_text('app_title')}</h1>
                    <p style="font-size:1.02rem; margin-bottom:0;">
                        {get_text('tagline')}
                    </p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Tabs
    tab_learn, tab_ai = st.tabs([get_text("tab_learn"), get_text("tab_ai")])

    with tab_learn:
        render_learn_tab()

    with tab_ai:
        render_ai_tab()


if __name__ == "__main__":
    main()
