import requests
import json

# =======================
# 🔑 CONFIGURATION
# =======================
API_KEY = "YOUR_GEMINI_API_KEY"
STEPFUN_URL = f"https://generativelanguage.googleapis.com/v1beta2/models/stepfun-3.5-flash:generateMessage?key={API_KEY}"

HEADERS = {"Content-Type": "application/json"}

# =======================
# 🔥 HELPER FUNCTIONS
# =======================

def call_ai(prompt_text, temperature=0.2):
    """
    Sends prompt to Gemini StepFun API and returns AI answer.
    """
    payload = {
        "prompt": {
            "messages": [
                {"author": "user", "content": [{"type": "text", "text": prompt_text}]}
            ]
        },
        "temperature": temperature,
        "candidate_count": 1
    }
    response = requests.post(STEPFUN_URL, headers=HEADERS, data=json.dumps(payload))
    if response.status_code == 200:
        data = response.json()
        return data['candidates'][0]['content'][0]['text']
    else:
        return f"❌ API Error: {response.status_code} {response.text}"


# =======================
# 📊 FEATURE 1: Rank Predictor
# =======================
def rank_predictor(percentile, total_candidates=900000):
    """
    Predicts JEE Main/Advanced rank from percentile.
    """
    try:
        percentile = float(percentile)
        rank = round((100 - percentile) * total_candidates / 100)
        return f"Predicted Rank: {rank}"
    except:
        return "Invalid percentile"


# =======================
# 🏫 FEATURE 2: College Predictor
# =======================
def college_predictor(percentile):
    """
    Suggests NITs/IITs/IIITs based on percentile.
    """
    rank = (100 - float(percentile)) * 900000 / 100
    # Example logic, can be replaced with full dataset
    if rank <= 1000:
        return "IITs: Any branch likely"
    elif rank <= 5000:
        return "Top NITs: NIT Trichy, NIT Surathkal, IIIT Hyderabad"
    elif rank <= 15000:
        return "Other NITs & IIITs possible"
    else:
        return "State colleges or low-tier NITs possible"


# =======================
# 📚 FEATURE 3: AI Doubt Solver
# =======================
def solve_doubt(question):
    """
    AI solves JEE/Board doubts in Hindi+English, no LaTeX
    """
    prompt = f"""
You are a JEE Main & Advanced AI mentor.
Rules:
1. No LaTeX
2. Explain step-by-step
3. Use Hindi + English
4. Exam oriented
Question: {question}
"""
    return call_ai(prompt)


# =======================
# 📝 FEATURE 4: Test Generator
# =======================
def generate_test(chapter, num_questions=10, difficulty="Mixed"):
    """
    Generates MCQs in plain text for a chapter
    """
    prompt = f"""
Generate {num_questions} JEE Main/Advanced MCQs
Chapter: {chapter}
Difficulty: {difficulty}
Provide:
Question
Options A B C D
Correct Answer
Short Explanation
No LaTeX
"""
    return call_ai(prompt)


# =======================
# 📖 FEATURE 5: Study Tracker / Productivity Booster
# =======================
def study_tracker(subject, hours_studied):
    """
    Gives AI suggestions to improve study + productivity
    """
    prompt = f"""
You are an AI study tracker and productivity coach.
Student studied {hours_studied} hours on {subject}.
Give tips to improve retention, focus, and next-day plan.
"""
    return call_ai(prompt)


# =======================
# 🎓 FEATURE 6: Board/Class Helper
# =======================
def board_helper(topic, medium="Hindi"):
    """
    Explains board/NCERT topic in simple language
    """
    prompt = f"""
Explain class 12 Physics topic: {topic}
Medium: {medium}
Board exam focus
Examples included
No LaTeX
"""
    return call_ai(prompt)


# =======================
# 🌟 MAIN TEST (Example)
# =======================
if __name__ == "__main__":
    print("===== Rank Predictor =====")
    print(rank_predictor(98.5))

    print("\n===== College Predictor =====")
    print(college_predictor(98.5))

    print("\n===== Solve Doubt =====")
    print(solve_doubt("A particle moves with u=2 m/s and a=3 m/s². Find distance in 4 sec."))

    print("\n===== Generate Test =====")
    print(generate_test("Electrostatics", num_questions=5))

    print("\n===== Study Tracker =====")
    print(study_tracker("Physics", 4))

    print("\n===== Board Helper =====")
    print(board_helper("Current Electricity"))
