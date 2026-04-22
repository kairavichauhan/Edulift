import streamlit as st
import json
import matplotlib.pyplot as plt
import numpy as np
import time
import random

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="Edulift", layout="centered")

# ------------------ LOAD JSON ------------------
with open("data/content.json", encoding="utf-8") as f:
    content = json.load(f)

# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>
body {
    background-color: #0f172a;
    color: white;
}
.stButton>button {
    background-color: #6366f1;
    color: white;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 16px;
}
.stButton>button:hover {
    background-color: #4f46e5;
}
h1, h2, h3 {
    color: #e2e8f0;
}
</style>
""", unsafe_allow_html=True)

# ------------------ SESSION ------------------
if "page" not in st.session_state:
    st.session_state.page = "home"
if "subject" not in st.session_state:
    st.session_state.subject = None
if "chapter" not in st.session_state:
    st.session_state.chapter = None
if "concept" not in st.session_state:
    st.session_state.concept = None
if "animating" not in st.session_state:
    st.session_state.animating = False

# ------------------ HOME ------------------
def home():
    st.markdown("<h1 style='text-align:center;'>📚 EDULIFT</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center;'>Learn Smart. Learn Fast 🚀</h3>", unsafe_allow_html=True)

    st.write("")
    if st.button("✨ Start Learning"):
        st.session_state.page = "subjects"
        st.rerun()

# ------------------ SUBJECTS ------------------
def subjects():
    st.title("📘 Subjects")

    for subject in content:
        if st.button(subject.capitalize()):
            st.session_state.subject = subject
            st.session_state.page = "chapters"
            st.rerun()

    if st.button("🔙 Back"):
        st.session_state.page = "home"
        st.rerun()

# ------------------ CHAPTERS ------------------
def chapters():
    st.title("📂 Chapters")

    subject = st.session_state.subject

    for chapter in content[subject]:
        if st.button(f"📘 {chapter}"):
            st.session_state.chapter = chapter
            st.session_state.page = "concepts"
            st.rerun()

    if st.button("🔙 Back"):
        st.session_state.page = "subjects"
        st.rerun()

# ------------------ CONCEPTS ------------------
def concepts():
    st.title("🧠 Concepts")

    subject = st.session_state.subject
    chapter = st.session_state.chapter

    for concept in content[subject][chapter]:
        if st.button(f"📌 {concept}"):
            st.session_state.concept = concept
            st.session_state.page = "menu"
            st.rerun()

    if st.button("🔙 Back"):
        st.session_state.page = "chapters"
        st.rerun()

# ------------------ MENU ------------------
def menu():
    st.title("📚 Learning Options")
    st.markdown(f"### ✨ {st.session_state.concept}")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📖 Explanation"):
            st.session_state.page = "explanation"
            st.rerun()
        if st.button("🎬 Animation"):
            st.session_state.page = "animation"
            st.rerun()

    with col2:
        if st.button("🧠 Quiz"):
            st.session_state.page = "quiz"
            st.rerun()
        if st.button("🎮 Game"):
            st.session_state.page = "game"
            st.rerun()

    if st.button("🔙 Back"):
        st.session_state.page = "concepts"
        st.rerun()

# ------------------ EXPLANATION ------------------
def explanation():
    s = st.session_state.subject
    c = st.session_state.chapter
    con = st.session_state.concept

    st.title(f"📖 {con}")
    st.info(content[s][c][con]["explanation"])

    if st.button("🔙 Back"):
        st.session_state.page = "menu"
        st.rerun()

# ------------------ QUIZ ------------------
def quiz():
    s = st.session_state.subject
    c = st.session_state.chapter
    con = st.session_state.concept

    data = content[s][c][con]["quiz"]

    score = 0

    for i, q in enumerate(data):
        ans = st.radio(q["question"], q["options"], key=i)
        if ans == q["answer"]:
            score += 1

    if st.button("Submit"):
        st.success(f"Score: {score}/{len(data)}")

    if st.button("🔙 Back"):
        st.session_state.page = "menu"
        st.rerun()

# ------------------ ANIMATION ------------------
def animation():
    st.title("🎬 Animation")

    concept = st.session_state.concept.lower()

    if st.button("▶️ Play"):
        st.session_state.animating = True
        st.rerun()

    if st.button("🔁 Replay"): 
        st.session_state.animating = True
        st.rerun()

    if st.button("🔙 Back"):
        st.session_state.page = "menu"
        st.session_state.animating = False
        st.rerun()

    if st.session_state.animating:
        placeholder = st.empty()

        if "linear" in concept:
            linear_pair_animation()

        if "alternate" in concept:
           alternate_angles_animation()
    
        elif "supplementary" in concept:
            supplementary_animation()

        elif "corresponding" in concept:
            corresponding_angles_animation()

        elif "centre" in concept:
            centre_of_mass_animation()         


from matplotlib.patches import Wedge

from matplotlib.patches import Wedge

def alternate_angles_animation():
    placeholder = st.empty()

    for angle in np.linspace(30, 80, 25):
        fig, ax = plt.subplots()

        # ---------------- PARALLEL LINES ----------------
        ax.plot([-4, 4], [1, 1], linewidth=3, color="#6366f1")
        ax.plot([-4, 4], [-1, -1], linewidth=3, color="#6366f1")

        # ---------------- TRANSVERSAL ----------------
        ax.plot([-1, 1], [-2, 2], linewidth=3, color="#f97316")

        # ---------------- INTERSECTION POINTS ----------------
        top = (0, 1)
        bottom = (0, -1)

        # ---------------- ANGLE a (TOP LEFT INTERIOR) ----------------
        wedge1 = Wedge(
            center=top,
            r=0.8,
            theta1=200,
            theta2=200 + angle,
            facecolor="#22c55e",
            alpha=0.8
        )

        # ---------------- ANGLE b (BOTTOM RIGHT INTERIOR) ----------------
        wedge2 = Wedge(
            center=bottom,
            r=0.8,
            theta1=20,
            theta2=20 + angle,
            facecolor="#22c55e",
            alpha=0.8
        )

        ax.add_patch(wedge1)
        ax.add_patch(wedge2)

        # ---------------- Z SHAPE HIGHLIGHT ----------------
        ax.plot([-0.8, 0.8], [1, -1], linestyle="dashed", color="#38bdf8", linewidth=2)

        # ---------------- LABELS ----------------
        ax.text(-1.5, 1.3, f"a = {int(angle)}°", color="#22c55e", fontsize=12)
        ax.text(0.6, -1.6, f"b = {int(angle)}°", color="#22c55e", fontsize=12)

        # ---------------- CONCEPT TEXT ----------------
        ax.text(0, -2.4, "Alternate Interior Angles → a = b",
                color="#38bdf8", fontsize=14, ha='center')

        # ---------------- STYLING ----------------
        ax.set_xlim(-4, 4)
        ax.set_ylim(-3, 3)

        ax.set_facecolor("#0f172a")
        fig.patch.set_facecolor("#0f172a")

        ax.axis("off")

        placeholder.pyplot(fig, clear_figure=True)
        time.sleep(0.08)

def supplementary_animation():
    placeholder = st.empty()

    for angle in range(20, 160, 5):
        fig, ax = plt.subplots()

        # straight line
        ax.plot([-1, 1], [0, 0], linewidth=3)

        # rays
        x = np.cos(np.radians(angle))
        y = np.sin(np.radians(angle))

        ax.plot([0, x], [0, y], linewidth=4)
        ax.plot([0, -x], [0, -y], linewidth=4)

        # arcs
        arc1 = plt.Circle((0, 0), 0.3, color='cyan', alpha=0.5)
        arc2 = plt.Circle((0, 0), 0.5, color='orange', alpha=0.5)

        ax.add_patch(arc1)
        ax.add_patch(arc2)

        ax.text(0.3, 0.3, f"a={angle}°", color="white")
        ax.text(-0.7, 0.3, f"b={180-angle}°", color="white")

        ax.text(0, -1.2, "a + b = 180°", color="yellow")

        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)

        ax.set_facecolor("#0f172a")
        fig.patch.set_facecolor("#0f172a")
        ax.axis("off")

        placeholder.pyplot(fig)
        time.sleep(0.1)

def centre_of_mass_animation():
    placeholder = st.empty()

    for w in range(1, 10):
        fig, ax = plt.subplots()

        # line
        ax.plot([0, 10], [0, 0], linewidth=4)

        # masses (size changes)
        ax.scatter([2], [0], s=100*w, color="cyan")
        ax.scatter([8], [0], s=100*(10-w), color="orange")

        # COM calculation
        com = (2*w + 8*(10-w)) / (w + (10-w))

        ax.scatter([com], [0], s=300, color="yellow")
        ax.text(com, 0.3, "COM", color="white", ha='center')

        ax.set_xlim(0, 10)
        ax.set_ylim(-2, 2)

        ax.set_facecolor("#0f172a")
        fig.patch.set_facecolor("#0f172a")
        ax.axis("off")

        placeholder.pyplot(fig)
        time.sleep(0.3)


def corresponding_angles_animation():
    placeholder = st.empty()

    for angle in np.linspace(30, 80, 25):
        fig, ax = plt.subplots()

        # ---------------- PARALLEL LINES ----------------
        ax.plot([-4, 4], [1, 1], linewidth=3, color="#6366f1")
        ax.plot([-4, 4], [-1, -1], linewidth=3, color="#6366f1")

        # ---------------- TRANSVERSAL ----------------
        ax.plot([-2, 1], [-2, 2], linewidth=3, color="#f97316")

        # ---------------- INTERSECTION POINTS ----------------
        top = (-0.5, 1)
        bottom = (-1.0, -1)

        # ---------------- ANGLE a (TOP RIGHT POSITION) ----------------
        wedge1 = Wedge(
            center=top,
            r=0.8,
            theta1=300,
            theta2=300 + angle,
            facecolor="#22c55e",
            alpha=0.8
        )

        # ---------------- ANGLE b (BOTTOM RIGHT SAME POSITION) ----------------
        wedge2 = Wedge(
            center=bottom,
            r=0.8,
            theta1=300,
            theta2=300 + angle,
            facecolor="#22c55e",
            alpha=0.8
        )

        ax.add_patch(wedge1)
        ax.add_patch(wedge2)

        # ---------------- F SHAPE VISUAL ----------------
        ax.plot([-2, 0.5], [1, 1], linestyle="dashed", color="#38bdf8", linewidth=2)
        ax.plot([-2, -2], [1, -1], linestyle="dashed", color="#38bdf8", linewidth=2)
        ax.plot([-2, 0], [-1, -1], linestyle="dashed", color="#38bdf8", linewidth=2)

        # ---------------- LABELS ----------------
        ax.text(0.3, 1.3, f"a = {int(angle)}°", color="#22c55e", fontsize=12)
        ax.text(0.3, -1.6, f"b = {int(angle)}°", color="#22c55e", fontsize=12)

        # ---------------- CONCEPT TEXT ----------------
        ax.text(0, -2.4, "Corresponding Angles → a = b",
                color="#38bdf8", fontsize=14, ha='center')

        # ---------------- STYLING ----------------
        ax.set_xlim(-4, 4)
        ax.set_ylim(-3, 3)

        ax.set_facecolor("#0f172a")
        fig.patch.set_facecolor("#0f172a")

        ax.axis("off")

        placeholder.pyplot(fig, clear_figure=True)
        time.sleep(0.08)

def linear_pair_animation():
    placeholder = st.empty()

    # smooth movement
    for angle in np.linspace(20, 160, 30):
        fig, ax = plt.subplots()

        # straight base line
        ax.plot([-1, 1], [0, 0], linewidth=4, color="#6366f1")

        # rays
        x = np.cos(np.radians(angle))
        y = np.sin(np.radians(angle))

        ax.plot([0, x], [0, y], linewidth=4, color="#22c55e")
        ax.plot([0, -x], [0, -y], linewidth=4, color="#f97316")

        # --- ARC VISUAL (angle regions) ---
        arc1 = plt.Circle((0, 0), 0.4, color="#22c55e", alpha=0.3)
        arc2 = plt.Circle((0, 0), 0.6, color="#f97316", alpha=0.3)

        ax.add_patch(arc1)
        ax.add_patch(arc2)

        # labels
        ax.text(0.4, 0.4, f"a = {int(angle)}°", color="white", fontsize=12)
        ax.text(-0.9, 0.4, f"b = {int(180-angle)}°", color="white", fontsize=12)

        # key relation
        ax.text(0, -1.2, "a + b = 180°", color="#38bdf8", fontsize=14, ha='center')

        # styling
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)

        ax.set_facecolor("#0f172a")
        fig.patch.set_facecolor("#0f172a")

        ax.axis("off")

        placeholder.pyplot(fig, clear_figure=True)

        time.sleep(0.08)   # smooth speed
# ------------------ GAME ------------------
# ------------------ GAME ------------------
def game():
    st.title("🎮 Concept Game")

    concept = st.session_state.concept.lower()

    # -------- LINEAR PAIR GAME --------
    if "linear" in concept:
        st.title("🎮 Linear Pair Challenge")

        # INIT STATE
        if "angle_a" not in st.session_state:
            st.session_state.angle_a = random.choice([30, 45, 60, 90, 120])
            st.session_state.answered = False
            st.session_state.score = 0

        angle_a = st.session_state.angle_a
        correct_b = 180 - angle_a

        st.markdown(f"### Given Angle: **{angle_a}°**")

        # SLIDER
        user_input = st.slider("Choose the second angle", 0, 180, 90, key="angle_slider")

        # CHECK BUTTON
        if st.button("Check Answer", key="check_btn"):
            if abs(user_input - correct_b) <= 5:
                st.success("✅ Correct!")
                st.session_state.score += 1
            else:
                st.error(f"❌ Wrong! Correct = {correct_b}°")

            st.session_state.answered = True

        # NEXT QUESTION
        if st.session_state.answered:
            if st.button("Next Question", key="next_btn"):
                st.session_state.angle_a = random.choice([30, 45, 60, 90, 120])
                st.session_state.answered = False
                st.rerun()

        # SCORE
        st.markdown(f"### 🏆 Score: {st.session_state.score}")


       # -------- SUPPLEMENTARY ANGLES GAME --------
    elif "supplementary" in concept:
        st.title("🎮 Supplementary Angles Challenge")

        # INIT STATE
        if "supp_angle" not in st.session_state:
            st.session_state.supp_angle = random.choice([40, 55, 70, 95, 120])
            st.session_state.supp_answered = False
            st.session_state.supp_score = 0

        angle_a = st.session_state.supp_angle
        correct_b = 180 - angle_a

        st.markdown(f"### Given Angle a = **{angle_a}°**")
        st.write("Find angle b such that a + b = 180°")

        # -------- VISUAL --------
        fig, ax = plt.subplots()

        # straight line
        ax.plot([-2, 2], [0, 0], linewidth=4)

        # rays
        x = np.cos(np.radians(angle_a))
        y = np.sin(np.radians(angle_a))

        ax.plot([0, x], [0, y], linewidth=4)
        ax.plot([0, -1], [0, 0], linewidth=4)

        # labels
        ax.text(0.5, 0.4, "a", fontsize=14)
        ax.text(-1.2, 0.4, "b", fontsize=14)

        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.axis("off")

        st.pyplot(fig)

        # -------- INPUT --------
        user_input = st.slider("Enter angle b", 0, 180, 90, key="supp_slider")

        # -------- CHECK --------
        if st.button("Check Answer", key="supp_check"):
            if abs(user_input - correct_b) <= 5:
                st.success("✅ Correct! a + b = 180°")
                st.session_state.supp_score += 1
                st.balloons()
            else:
                st.error(f"❌ Wrong! Correct answer = {correct_b}°")

            st.session_state.supp_answered = True

        # -------- NEXT --------
        if st.session_state.supp_answered:
            if st.button("Next Question", key="supp_next"):
                st.session_state.supp_angle = random.choice([40, 55, 70, 95, 120])
                st.session_state.supp_answered = False
                st.rerun()

        # -------- SCORE --------
        st.markdown(f"### 🏆 Score: {st.session_state.supp_score}")

    # -------- ALTERNATE / CORRESPONDING GAME --------
        # -------- ALTERNATE ANGLES GAME --------
    elif "alternate" in concept:
        st.title("🎮 Alternate Angles Challenge")

        # INIT STATE
        if "alt_angle" not in st.session_state:
            st.session_state.alt_angle = random.choice([30, 45, 60, 75])
            st.session_state.alt_answered = False
            st.session_state.alt_score = 0

        angle_a = st.session_state.alt_angle

        st.markdown(f"### Given Angle a = **{angle_a}°**")
        st.write("Find angle b (alternate interior angle)")

        # VISUAL (simple Z shape)
        fig, ax = plt.subplots()

        # parallel lines
        ax.plot([-3, 3], [1, 1], linewidth=3)
        ax.plot([-3, 3], [-1, -1], linewidth=3)

        # transversal
        ax.plot([-1, 1], [-2, 2], linewidth=3)

        # labels
        ax.text(-1.2, 1.2, "a", fontsize=14)
        ax.text(0.8, -1.4, "b", fontsize=14)

        ax.set_xlim(-3, 3)
        ax.set_ylim(-2.5, 2.5)
        ax.axis("off")

        st.pyplot(fig)

        # INPUT
        user_input = st.slider("Enter angle b", 0, 180, 60, key="alt_slider")

        # CHECK
        if st.button("Check Answer", key="alt_check"):
            if abs(user_input - angle_a) <= 5:
                st.success("✅ Correct! Alternate angles are equal")
                st.session_state.alt_score += 1
                st.balloons()
            else:
                st.error(f"❌ Wrong! Correct answer = {angle_a}°")

            st.session_state.alt_answered = True

        # NEXT
        if st.session_state.alt_answered:
            if st.button("Next Question", key="alt_next"):
                st.session_state.alt_angle = random.choice([30, 45, 60, 75])
                st.session_state.alt_answered = False
                st.rerun()

        # SCORE
        st.markdown(f"### 🏆 Score: {st.session_state.alt_score}")


        # -------- CORRESPONDING ANGLES GAME --------
    elif "corresponding" in concept:
        st.title("🎮 Corresponding Angles Challenge")

        # INIT STATE
        if "corr_angle" not in st.session_state:
            st.session_state.corr_angle = random.choice([30, 45, 60, 75])
            st.session_state.corr_answered = False
            st.session_state.corr_score = 0

        angle_a = st.session_state.corr_angle

        st.markdown(f"### Given Angle a = **{angle_a}°**")
        st.write("Find angle b (corresponding angle)")

        # -------- VISUAL (F SHAPE) --------
        fig, ax = plt.subplots()

        # parallel lines
        ax.plot([-3, 3], [1, 1], linewidth=3)
        ax.plot([-3, 3], [-1, -1], linewidth=3)

        # transversal
        ax.plot([-2, 1], [-2, 2], linewidth=3)

        # labels (same position)
        ax.text(0.5, 1.2, "a", fontsize=14)
        ax.text(0.5, -1.4, "b", fontsize=14)

        ax.set_xlim(-3, 3)
        ax.set_ylim(-2.5, 2.5)
        ax.axis("off")

        st.pyplot(fig)

        # -------- INPUT --------
        user_input = st.slider("Enter angle b", 0, 180, 60, key="corr_slider")

        # -------- CHECK --------
        if st.button("Check Answer", key="corr_check"):
            if abs(user_input - angle_a) <= 5:
                st.success("✅ Correct! Corresponding angles are equal")
                st.session_state.corr_score += 1
                st.balloons()
            else:
                st.error(f"❌ Wrong! Correct answer = {angle_a}°")

            st.session_state.corr_answered = True

        # -------- NEXT --------
        if st.session_state.corr_answered:
            if st.button("Next Question", key="corr_next"):
                st.session_state.corr_angle = random.choice([30, 45, 60, 75])
                st.session_state.corr_answered = False
                st.rerun()

        # -------- SCORE --------
        st.markdown(f"### 🏆 Score: {st.session_state.corr_score}")

    # -------- CENTRE OF MASS GAME --------
    elif "centre" in concept:
        st.write("Where is the centre of mass?")

        pos = st.slider("Position", 0.0, 1.0, key="com_slider")

        if st.button("Check", key="com_check"):
            if abs(pos - 0.5) < 0.1:
                st.success("Balanced!")
            else:
                st.error("Not balanced!")

    else:
        st.info("Game coming soon")

    # BACK BUTTON (ONLY ONCE, OUTSIDE ALL BLOCKS)
    if st.button("🔙 Back", key="game_back"):
        st.session_state.page = "menu"
        st.rerun()
# ------------------ ROUTER ------------------
if st.session_state.page == "home":
    home()
elif st.session_state.page == "subjects":
    subjects()
elif st.session_state.page == "chapters":
    chapters()
elif st.session_state.page == "concepts":
    concepts()
elif st.session_state.page == "menu":
    menu()
elif st.session_state.page == "explanation":
    explanation()
elif st.session_state.page == "animation":
    animation()
elif st.session_state.page == "quiz":
    quiz()
elif st.session_state.page == "game":
    game()