# -*- coding: utf-8 -*-
"""
Generates the "Introduction to Simulink" course site.

Run: python build_site.py
Writes the HTML pages, assets/style.css and assets/progress.js next to this file.
GitHub Pages serves this folder at https://tjkim96.github.io/intro-to-simulink/

To add a course reading or homework: put the PDFs in readings/<slug>/ or homework/<slug>/ and
list them in COURSE_READINGS or HOMEWORK.

To publish a video: add its YouTube ID to KNOWN, using the exact title from
TOPICS, then run this script again. The title becomes a link with a checkbox,
and the page starts counting progress.
"""
import html, json, os

OUT = os.path.dirname(os.path.abspath(__file__))
CHANNEL = "https://www.youtube.com/@jaisohnkim"
COURSE = "Introduction to Simulink"

# Video title -> YouTube video ID.
KNOWN = {
    "Why Learn Simulink?": "hfiqLrNUi2c",
    "Why Engineers Need Models and Simulink": "5H_et7I-7tE",
    "Build Your First Simulink Model": "tJqAg6V3mJU",
    "How to Model a Differential Equation in Simulink": "fuQgQP1_RZU",
    "Initial Conditions and Reference Checks in Simulink": "3W1fKxJMbMA",
}

# ---------------------------------------------------------------------------
# Optional readings
# ---------------------------------------------------------------------------
HERMAN = "https://people.uncw.edu/hermanr/mat361/simulink/ODE_Simulink2021.pdf"
OXFORD = "https://eng.ox.ac.uk/media/skagi1c2/simulink_introduction-compressed.pdf"
CTMS = "https://ctms.engin.umich.edu/CTMS/index.php?"

def herman(where): return (f"Herman, {where}", HERMAN)
def oxford(where): return (f"Oxford Simulink notes, {where}", OXFORD)

# ---------------------------------------------------------------------------
# Course content, in teaching order
# ---------------------------------------------------------------------------
TOPICS = [
  dict(part="First models: from equations to block diagrams",
    slug="first-model", title="Why Simulate, Why Simulink, and Your First Model",
    example="Cooling aluminum component",
    blurb="Why engineers simulate, when Simulink is a good choice, and how to build and check a first "
          "model: a hot aluminum component cooling in a water bath.",
    goals=["Explain why engineers simulate and when Simulink is a useful choice",
           "Tell the difference between evidence from a simulation and validation against the real system",
           "Build a first-order model and check it against a known solution"],
    videos=["Why Learn Simulink?",
            "Why Engineers Need Models and Simulink", "Build Your First Simulink Model",
            "How to Model a Differential Equation in Simulink", "Initial Conditions and Reference Checks in Simulink"],
    readings=[herman("sections 1.1 and 2.2: solving an ODE, and Newton's law of cooling (pp. 1 and 29)"),
              oxford("pp. 3–6: Simulink basics")]),
  dict(slug="equations-and-states", title="Equations, States, and Integrator Chains",
    example="Mass-spring-damper and pendulum",
    blurb="How to read an equation of motion, choose its states, and turn it into a complete working model. "
          "The equations are always given, so the work is in understanding and building them.",
    goals=["Read an equation of motion term by term: meaning, units, and signs",
           "Build a second-order model from its highest derivative back to its position",
           "Recognize when a small-angle approximation stops being good enough"],
    videos=["From Equations to Signals", "Read the Equation of Motion", "From Equation to Working Model",
            "Push It: Step, Sine, and Pulse Forces", "A Pendulum and the Small-Angle Shortcut"],
    readings=[herman("sections 3.1 and 3.4: damped and forced oscillation, and the nonlinear pendulum (pp. 44 and 58)"),
              oxford("p. 19: ODE models")]),
  dict(slug="nonlinear-blocks", title="Coupled Equations and Nonlinear Blocks",
    example="Coupled thermal masses and a driven rotor",
    blurb="Models with more than one balance equation, and the blocks for drag, radiation, dead zones, "
          "limits, and decisions.",
    goals=["Turn two coupled balance equations into one model",
           "Choose a block for its mathematical and physical role",
           "Audit a model's signs, units, and limiting cases"],
    videos=["More Equations, More Blocks", "Two Balances, One Model", "Drag That Always Opposes Motion",
            "One Line or Many Blocks?", "Dead Zones and Limits", "Compare, Switch, Select",
            "Practice Studio: Build and Audit a Rotor Model"],
    readings=[herman("sections 2.3 and 5.1: free fall with drag, and coupled linear systems (pp. 33 and 75)"),
              oxford("p. 14: signal routing and logicals")]),

  dict(part="Studies run from MATLAB, solver accuracy, and debugging",
    slug="matlab-studies", title="MATLAB-Driven Simulation Studies",
    example="Choosing a damper",
    blurb="How to run a model from a MATLAB script, log its signals, and compare design options in a way "
          "someone else can reproduce.",
    goals=["Set up and rerun a simulation from MATLAB",
           "Log signals and calculate an engineering metric from them",
           "Compare a small set of designs and recommend one"],
    videos=["Make Your Studies Repeatable", "A Run You Can Reproduce", "Run the Model from MATLAB",
            "Log, Plot, and Compare", "Choose the Damper"],
    readings=[herman("sections 1.3 and 3.4: working with output, and running a model with sim (pp. 11 and 61)"),
              oxford("p. 17: MATLAB and Simulink together")]),
  dict(slug="solvers", title="Solvers and Numerical Credibility",
    example="Coupled thermal masses and vibration",
    blurb="What a solver does between the points on your plot, and how to tell whether a smooth curve is "
          "also an accurate one.",
    goals=["Tell solver steps apart from recorded output points",
           "Compare step sizes, tolerances, and solver types",
           "Handle stiff systems and sudden events"],
    videos=["Can You Trust the Curve?", "How a Solver Moves Forward in Time",
            "Smooth Is Not the Same as Accurate", "When One Fast Part Slows the Whole Run",
            "When Something Happens Between Steps"],
    readings=[herman("sections 1.6 and 3.3: ode45 and other solvers, and a bouncing ball (pp. 21 and 56)"),
              oxford("pp. 7 and 27: the solver, and zero crossings")]),
  dict(slug="debugging", title="Debugging, Algebraic Loops, and Physical Boundaries",
    example="Coated cooling component and a draining tank",
    blurb="A calm way to find what is wrong with a model, what an algebraic loop is and how to resolve one, "
          "and what a model should do when a tank runs empty.",
    goals=["Trace a wrong value back to its source",
           "Explain an algebraic loop and choose a justified way to resolve it",
           "Tell a failed simulation apart from a physically wrong result"],
    videos=["Diagnose, Don't Guess", "Read the Model Before You Edit It", "What Is an Algebraic Loop?",
            "Resolving an Algebraic Loop", "When the Tank Runs Empty", "Isolate, Predict, Change One Thing"],
    readings=[("Algebraic loops: a short primer (PDF)", "readings/debugging/algebraic-loops-primer.pdf"),
              ("Common mistakes and best practices, LibreTexts, section 11.15",
               "https://eng.libretexts.org/Courses/Irvine_Valley_College/Fundamentals_of_MATLAB_Programming/"
               "11%3A_Introduction_to_Simulink/11.15%3A_Common_Mistakes_and_Best_Practices")]),

  dict(part="Larger systems: subsystems, sampling, feedback, data, and modes",
    slug="subsystems", title="Subsystems, Masks, and Interfaces",
    example="Quarter-car suspension",
    blurb="How to split a larger system into components with clear inputs and outputs, and reuse them.",
    goals=["Break a coupled system into components with named ports and units",
           "Create a reusable masked component",
           "Judge a suspension on more than one measure"],
    videos=["Build Components People Can Understand", "From Equations to Architecture",
            "Subsystems and Masks", "Quarter-Car Suspension (1/2)", "Quarter-Car Suspension (2/2)"],
    readings=[herman("section 2.2: creating a subsystem (p. 31)"),
              oxford("pp. 12–13: subsystems and masks"),
              ("Suspension: Simulink modeling, University of Michigan",
               CTMS + "example=Suspension&section=SimulinkModeling")]),
  dict(slug="sampled-behavior", title="Model Representations and Sampled Behavior",
    example="Mass-spring-damper and operating-point models",
    blurb="Three ways to represent the same system, and what changes when a model runs on samples instead "
          "of continuous time.",
    goals=["Choose among integrator, transfer-function, and state-space models",
           "Compare a linearized model with its nonlinear original",
           "Tell continuous and sampled behavior apart"],
    videos=["Choose the Representation and the Timing", "One System, Three Representations",
            "Initial Conditions and Operating Points", "Small Changes Around an Operating Point",
            "Continuous and Discrete Behavior", "A Sample-Time Experiment"],
    readings=[herman("sections 4.1–4.2: state space and transfer functions (pp. 69–73)"),
              oxford("p. 23: discrete systems")]),
  dict(slug="feedback", title="Feedback and Actuator Limits",
    example="Conveyor or cruise control",
    blurb="How a feedback loop behaves when the actuator has limits, disturbances arrive, and the "
          "controller is sampled.",
    goals=["Build a loop and compare P, PI, and PID control",
           "Diagnose saturation and integral windup",
           "Recommend a design based on tracking, effort, and feasibility"],
    videos=["Evaluate a Realistic Feedback Loop", "Set Up a Speed-Control Loop", "Compare P, PI, and PID Control",
            "Actuator Limits and Integral Windup", "Disturbances and Sampled Controllers"],
    readings=[("Cruise control: Simulink controller design, University of Michigan",
               CTMS + "example=CruiseControl&section=SimulinkControl"),
              ("Motor speed control, University of Michigan (integrator windup section)",
               CTMS + "aux=Activities_DCmotorB")]),
  dict(slug="data-and-maps", title="Data, Component Maps, and Custom Equations",
    example="Fan and pump curves",
    blurb="How to bring measured data, component curves, and your own equations into a model.",
    goals=["Import a time history with the right units and time base",
           "Use a lookup table within its valid range",
           "Write a custom relationship and check it before connecting it"],
    videos=["Beyond Ideal Components", "Import a Time History", "Fan and Pump Maps",
            "MATLAB Function Blocks", "Check a Custom Relationship", "Connect a Data-Driven Component"],
    readings=[oxford("p. 11: user-defined functions and lookup tables")]),
  dict(slug="operating-modes", title="Operating Modes and Maintainable Models",
    example="Thermal management",
    blurb="How to model equipment that switches between modes, and keep a growing model organized enough "
          "to hand to someone else.",
    goals=["Model switching with hysteresis and avoid chatter",
           "Organize signals with buses and reusable components",
           "Restructure a model and show that its results haven't changed"],
    videos=["Prepare a Model for Reuse and Review", "Thermal Operating Modes", "Enabled and Triggered Behavior",
            "Organize Signals with Buses", "Reusable Libraries and Project Layout", "Restructure and Check"],
    readings=[oxford("pp. 12 and 14: enabled and triggered subsystems, and buses")]),

  dict(part="AI-agent tools, verification, and sensitivity",
    slug="ai-agents", title="AI Agents, Verification, and Sensitivity",
    example="Familiar thermal and suspension models",
    blurb="How to use an AI agent with Simulink for one well-defined task, then review and test its work "
          "with your own engineering evidence.",
    goals=["Write a specification and acceptance checks before asking for a change",
           "Review an agent's edit before accepting it",
           "State what your checks establish and what remains unvalidated"],
    videos=["Use AI with Engineering Evidence", "Meet the Simulink Agentic Toolkit",
            "Build from a Small Specification", "Review Before You Accept",
            "Verify the Model and Judge Its Physics", "Sensitivity and Fidelity",
            "Close the Edit, Review, and Test Loop"],
    readings=[herman("section 3.5: second-order ODEs in MATLAB (p. 64)")]),

  dict(part="Consolidation and project work",
    slug="consolidation", title="Catch-Up and Consolidation",
    example="Repairing and reproducing earlier models",
    blurb="Time to close gaps, rerun an earlier study from a clean start, and prepare a model someone else "
          "can run.",
    goals=["Repair common setup, interface, and logging mistakes",
           "Reproduce a study in a clean MATLAB session",
           "Package a model with a short brief and clear run instructions"],
    videos=["Consolidate and Catch Up", "Recovery Clinic: Common Mistakes", "Project Checkpoint Clinic",
            "Package Your Work"]),
  dict(slug="integration", title="Project Work and Integration Clinics",
    example="Equipment-cooling system",
    blurb="How to connect separate components into one system, using an equipment-cooling example, while you "
          "develop your own project.",
    goals=["Connect components through documented interfaces",
           "Add fan logic, a sensor, and component maps to a working model",
           "Check the complete system over a realistic scenario"],
    videos=["Integrate and Iterate", "Integration Clinic (1/3): Connect the Components",
            "Integration Clinic (2/3): Fan Logic and Sensors", "Integration Clinic (3/3): Scenarios and Checks"]),
  dict(slug="delivery", title="Independent Synthesis and Professional Delivery",
    example="A system you choose",
    blurb="How to review an unfamiliar model, defend a result to an engineering audience, and choose which "
          "tools to learn next.",
    goals=["Trace the physics and assumptions in someone else's model",
           "Defend a result, including its limits",
           "Know when Simscape, Stateflow, or Simulink Test would help"],
    videos=["Defend and Deliver Your Result", "Review an Unfamiliar Model", "Defend the Result", "Where Next?"]),
]

# ---------------------------------------------------------------------------
# Course readings (PDFs in readings/<slug>/). Each one is listed just before the
# video named here, which is where it sits in the course's activity order.
# ---------------------------------------------------------------------------
COURSE_READINGS = {
  "first-model": [
    ("Why Learn Simulink?", "Course Overview", "course-overview"),
    ("Why Engineers Need Models and Simulink", "Start Here: How This Course Works", "start-here"),
    ("Why Engineers Need Models and Simulink", "Why Simulate? A Design Decision", "why-simulate"),
    ("Build Your First Simulink Model", "Modeling a Cooling Aluminum Component", "cooling-component"),
  ],
  "nonlinear-blocks": [
    ("Two Balances, One Model", "Two Temperatures, Two Balances", "two-temperatures"),
  ],
  "debugging": [
    ("Read the Model Before You Edit It", "Read Before You Edit", "read-before-you-edit"),
    ("What Is an Algebraic Loop?", "A Temperature That Depends on Itself", "self-dependent-temperature"),
    ("When the Tank Runs Empty", "A Tank at Its Limit", "tank-at-its-limit"),
  ],
}

# Homework: add a topic here once its PDFs are in homework/<slug>/ and its files are on GitHub.
FILES = "https://github.com/tjkim96/Intro-to-Simulink/tree/main/"
HOMEWORK = {
  "first-model": [
    "Parameter change and time constant",
    "Changed initial condition",
    "Falling object with linear drag",
    "Cooling with a step in bath temperature",
  ],
}

# ---------------------------------------------------------------------------
# The paragraph at the top of each topic page. Each one links back to the topic
# before it and ahead to the topic after it, so update the neighbors together.
# ---------------------------------------------------------------------------
INTRO = {
  "first-model":
    "This topic opens the course by asking why engineers simulate at all, and when Simulink is a good tool "
    "for the job. You will turn a single first-order equation, for a hot aluminum component cooling in a water "
    "bath, into a working model, and then check it against a known solution. That habit of building from an "
    "equation and checking the result carries through every later topic. Next, you will apply it to equations "
    "of motion, where one integrator is no longer enough.",
  "equations-and-states":
    "In the first topic, you built a cooling model around a single integrator and checked it against a known "
    "solution. Equations of motion involve acceleration, so here you will read them term by term, choose "
    "states, and chain integrators to model a mass-spring-damper and a pendulum. The pendulum also shows where "
    "a convenient linear approximation stops being good enough. That sets up the next topic, where you will "
    "connect several balance equations and add the blocks that nonlinear behavior calls for.",
  "nonlinear-blocks":
    "So far, each system has had one governing equation, built from states and chains of integrators. This "
    "topic couples two or more balances and introduces blocks for drag, radiation, dead zones, limits, and "
    "decisions, with a check of signs, units, and limiting cases for the finished model. These larger models "
    "raise more design questions than you can answer by editing values and clicking Run. The next topic "
    "therefore moves control of your simulations into MATLAB scripts.",
  "matlab-studies":
    "You can now build models with several states and nonlinear terms, and check that they behave sensibly. "
    "Here you will run them from MATLAB, log their signals, and compare design options, such as dampers, in a "
    "way someone else can reproduce. A recommendation is only as good as the numbers behind it. The next topic "
    "asks how far you can trust those numbers, by looking at what the solver does between the points on your plot.",
  "solvers":
    "The last topic made your studies repeatable, but a result that repeats can still be inaccurate. This topic "
    "shows how a solver moves through time, how step size, tolerance, and solver type change an answer, and how "
    "to handle stiff systems and sudden events. With the numerics under control, a remaining wrong result points "
    "to the model or its physics. Finding that kind of fault is the subject of the next topic.",
  "debugging":
    "Having learned to judge the solver, you can now separate numerical error from mistakes in the model itself. "
    "In this topic you will trace wrong values to their source, resolve algebraic loops, and decide what a model "
    "should do at a physical limit, such as a tank running empty. These habits matter more as models grow. Next, "
    "you will keep larger systems readable by splitting them into subsystems with clear interfaces.",
  "subsystems":
    "You can now build a model, run studies with it, and track down its faults. As a system grows, a single "
    "diagram becomes hard to follow, so this topic divides a quarter-car suspension into reusable components with "
    "named ports, units, and masks. Clear components also make it easier to swap one description of a part for "
    "another. The next topic uses that idea to compare different representations of a system, including ones that "
    "run on samples.",
  "sampled-behavior":
    "After organizing systems into components, you will now look at the different forms a component can take. This "
    "topic compares integrator, transfer-function, and state-space models, linearizes around an operating point, "
    "and shows what changes when a model runs on samples instead of continuous time. Controllers depend on all of "
    "these ideas. The next topic closes the loop around a system and deals with what a real actuator can deliver.",
  "feedback":
    "The last topic gave you linear and sampled views of a system, which are the groundwork for control. Here you "
    "will build a feedback loop, compare P, PI, and PID control, and deal with saturation, windup, disturbances, "
    "and sampled controllers. Real loops also include parts whose behavior comes from measurements rather than "
    "from a neat equation. Next, you will bring measured data and component curves into your models.",
  "data-and-maps":
    "Your feedback loops have so far relied on equations for every part. This topic adds measured time histories, "
    "fan and pump maps as lookup tables, and custom relationships that you check before connecting them. Equipment "
    "described this way often behaves differently as conditions change, for example when a fan switches on. The "
    "next topic models those operating modes and keeps the growing model maintainable.",
  "operating-modes":
    "With measured data and component maps, your models can now describe real equipment. This topic makes that "
    "equipment switch between modes, using hysteresis to prevent chatter, and organizes the result with buses, "
    "reusable libraries, and careful restructuring. A well-organized model with defined checks is something you "
    "can safely ask an AI agent to work on. The next topic does that, and keeps you responsible for verifying "
    "what comes back.",
  "ai-agents":
    "You now know how to build, organize, and test a model yourself, which is what you need to judge work done by "
    "someone, or something, else. In this topic you will give an AI agent a small, well-specified task, review and "
    "test its changes, and study how sensitive your conclusions are to parameters and model detail. It adds the "
    "last major skill before your own project. The next topic pauses to close gaps and get your earlier work into "
    "reproducible shape.",
  "consolidation":
    "The earlier topics took you from a single cooling equation to agent-assisted models that you verify yourself. "
    "Before combining those skills, this topic has you repair common setup, interface, and logging mistakes, rerun "
    "a study from a clean start, and package a model so that someone else can run it. A clean, reproducible "
    "starting point makes integration much easier. Next, you will connect separate components into one "
    "equipment-cooling system while you develop your project.",
  "integration":
    "With your earlier models repaired and packaged, you are ready to make them work together. This topic connects "
    "components through documented interfaces, adds fan logic, a sensor, and component maps, and checks the whole "
    "system over a realistic scenario, using an equipment-cooling example alongside your own project. A working "
    "system is not the end of the job. In the final topic, you will review, explain, and defend the results.",
  "delivery":
    "The last topic brought components together into a complete, checked system. To finish the course, you will "
    "trace the physics and assumptions in an unfamiliar model and defend a result, including its limits, to an "
    "engineering audience. The same cycle you started with, from equations to model to evidence, is what makes "
    "that defense convincing. You will also see when tools such as Simscape, Stateflow, or Simulink Test are "
    "worth learning next.",
}

# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------
def esc(s): return html.escape(s, quote=True)

def published(t): return [v for v in t["videos"] if v in KNOWN]

def check_ids(t):
    """IDs of everything on a topic page that has a checkbox."""
    return ([f"r:{t['slug']}/{name}" for _, _, name in COURSE_READINGS.get(t["slug"], [])]
            + ["v:" + KNOWN[v] for v in published(t)])

def page_shell(title, active, body, description):
    nav = [("index.html", "Home"), ("index.html#topics", "Topics")]
    def item(href, label):
        current = ' class="active" aria-current="page"' if href == active else ""
        return f'      <a href="{href}"{current}>{label}</a>'
    nav_html = "\n".join(item(href, label) for href, label in nav)
    full = COURSE if active == "index.html" else f"{title} · Intro to Simulink"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(full)}</title>
<meta name="description" content="{esc(description)}">
<link rel="stylesheet" href="assets/style.css">
<link rel="icon" href="data:,">
<script src="assets/progress.js" defer></script>
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">Intro&nbsp;to&nbsp;Simulink</a>
    <nav aria-label="Main">
{nav_html}
      <a href="{CHANNEL}" target="_blank" rel="noopener">YouTube ↗</a>
      <a href="https://tjkim96.github.io/">Jaisohn Kim</a>
    </nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>Course by <a href="https://tjkim96.github.io/">T. Jaisohn Kim</a>. Lecture videos are published at
    <a href="{CHANNEL}" target="_blank" rel="noopener">youtube.com/@jaisohnkim</a>.
    MATLAB and Simulink are registered trademarks of The MathWorks, Inc.</p>
  </div>
</footer>
</body>
</html>
"""

def render_video(title):
    if title in KNOWN:
        return (f'<li><input type="checkbox" data-id="v:{esc(KNOWN[title])}" aria-label="Completed: {esc(title)}">'
                f'<a href="https://www.youtube.com/watch?v={esc(KNOWN[title])}" target="_blank" rel="noopener">'
                f'▶ {esc(title)}</a></li>')
    return f'<li class="soon">{esc(title)}</li>'

def render_reading(slug, title, name):
    path = f"readings/{slug}/{name}.pdf"
    assert os.path.isfile(os.path.join(OUT, path)), path
    return (f'<li class="reading"><input type="checkbox" data-id="r:{slug}/{name}" aria-label="Completed reading: {esc(title)}">'
            f'<span class="tag">PDF</span>'
            f'<a href="{path}" target="_blank" rel="noopener">Reading: {esc(title)}</a></li>')

def render_lessons(t):
    readings = COURSE_READINGS.get(t["slug"], [])
    assert all(before in t["videos"] for before, _, _ in readings), t["slug"]
    items = []
    for v in t["videos"]:
        items += [render_reading(t["slug"], title, name) for before, title, name in readings if before == v]
        items.append(render_video(v))
    return "\n".join(items)

def render_homework(slug):
    if slug not in HOMEWORK:
        return '<article class="panel">\n<h2>Homework</h2>\n<p class="note">Homework for this topic is coming soon.</p>\n</article>'
    for name in ("homework.pdf", "solutions.pdf"):
        assert os.path.isfile(os.path.join(OUT, "homework", slug, name)), name
    problems = "\n".join(f"<li>{esc(title)}</li>" for title in HOMEWORK[slug])
    return f"""<article class="panel">
<h2>Homework</h2>
<ol class="problems">
{problems}
</ol>
<ul class="plain">
<li><a href="homework/{slug}/homework.pdf" target="_blank" rel="noopener">Homework problems (PDF)</a></li>
<li><a href="{FILES}{slug}/homework/starter" target="_blank" rel="noopener">Starter models and scripts on GitHub</a></li>
</ul>
<h3>Solutions</h3>
<p class="note">Try the problems first.</p>
<ul class="plain">
<li><a href="homework/{slug}/solutions.pdf" target="_blank" rel="noopener">Solution document (PDF)</a></li>
<li><a href="{FILES}{slug}/homework/solutions" target="_blank" rel="noopener">Solution models on GitHub</a></li>
</ul>
</article>"""

def videos_note(t):
    done = len(published(t))
    if done == len(t["videos"]):
        return ""
    if done:
        return '<p class="note">Videos without a link aren\'t published yet.</p>'
    return '<p class="note">These videos aren\'t published yet. Each title becomes a link when its video is ready.</p>'

def render_topic(i):
    t = TOPICS[i]
    prev = f'<a href="{TOPICS[i-1]["slug"]}.html" class="prevnext">← {esc(TOPICS[i-1]["title"])}</a>' if i else "<span></span>"
    nxt = f'<a href="{TOPICS[i+1]["slug"]}.html" class="prevnext next">{esc(TOPICS[i+1]["title"])} →</a>' if i + 1 < len(TOPICS) else "<span></span>"
    goals = "\n".join(f"<li>{esc(g)}</li>" for g in t["goals"])
    videos = render_lessons(t)
    heading = "Lectures and readings" if t["slug"] in COURSE_READINGS else "Lectures"
    progress = '<p class="progress" data-page-progress></p>' if check_ids(t) else ""
    readings = ""
    if t.get("readings"):
        items = "\n".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(x)}</a></li>' for x, u in t["readings"])
        readings = f'<article class="panel">\n<h2>Optional reading</h2>\n<ul class="plain">\n{items}\n</ul>\n</article>'
    body = f"""
<h1>{esc(t['title'])}</h1>
<p class="blurb">{esc(INTRO[t['slug']])}</p>
{progress}
<div class="panels">
<article class="panel">
<h2>Learning Objectives</h2>
<ul class="goals">
{goals}
</ul>
</article>
<article class="panel">
<h2>{heading}</h2>
{videos_note(t)}
<ol class="videos">
{videos}
</ol>
</article>
{readings}
{render_homework(t["slug"])}
</div>
<nav class="topicnav" aria-label="Previous and next topic">{prev}{nxt}</nav>
"""
    return page_shell(t["title"], t["slug"] + ".html", body, t["blurb"])

def render_index():
    out = []
    for t in TOPICS:
        if t.get("part"):
            if out: out.append("</div>")
            out.append(f'<h3 class="part">{esc(t["part"])}</h3>\n<div class="topicgrid">')
        ids = json.dumps(check_ids(t))
        progress = f'\n  <p class="progress" data-ids="{esc(ids)}"></p>' if check_ids(t) else ""
        out.append(f'<a class="topiccard" href="{t["slug"]}.html">\n  <h4>{esc(t["title"])}</h4>\n'
                   f'  <p>{esc(t["example"])}</p>{progress}\n</a>')
    out.append("</div>")
    n_pub = sum(len(published(t)) for t in TOPICS)
    n_all = sum(len(t["videos"]) for t in TOPICS)
    if n_pub == n_all: callout = ""
    elif n_pub: callout = '<p class="callout">The course is still in production. New videos are linked here as they are published.</p>'
    else: callout = ('<p class="callout">The course is in production and no lectures are published yet. '
                     'The topics and titles below show the plan and may change.</p>')
    progress_help = ("<li>Check off each reading and video as you finish it. Your progress is saved in this browser only, "
                     "so it does not follow you to another device.</li>") if n_pub else ""
    reset = '<p><button type="button" id="reset-progress">Reset my progress</button></p>' if n_pub else ""
    body = f"""
<section class="hero">
  <h1>{COURSE}</h1>
  <p class="lede">Learn to take a system's governing equations, build the model in Simulink, and check
  that the results make sense. Every topic works through real engineering examples: heat transfer,
  vibration, suspensions, tanks, and feedback control.</p>
  {callout}
</section>

<figure class="chain">
  <p class="eq"><i>m</i> <i>x</i>″ + <i>c</i> <i>x</i>′ + <i>k</i> <i>x</i> = <i>F</i></p>
  <a href="assets/platform-model.png" aria-label="Open the model diagram full size"><img src="assets/platform-model.png" width="1828" height="583" alt="Simulink model of a mass-spring-damper. The net force passes through a gain of 1/m and two integrators to give position, with damping and spring forces fed back."></a>
  <img class="plot" src="assets/platform-response.png" width="1056" height="644" alt="Position against time. The platform starts at 0.02 meters and oscillates with shrinking amplitude until it settles at zero after about 6 seconds.">
  <figcaption>One of the first models in the course: a platform on a spring and damper, from its equation to a
  Simulink model to its motion after being released from 20 mm.</figcaption>
</figure>

<section>
  <h2>Audience</h2>
  <p>Upper-level engineering and science students, and anyone with a similar background. You should be comfortable
  with MATLAB or numerical methods, differential equations, and introductory control. No Simulink experience is
  assumed. You need MATLAB and Simulink to follow along.</p>
</section>

<section>
  <h2>How to Take This (Free) Course</h2>
  <ul class="howto">
    <li>Take the topics in order. Each one builds on the models before it, and the course is planned at about one topic a week.</li>
    <li>On each topic page, work from top to bottom: read each PDF and watch each video in the order listed.</li>
    <li>Build each model yourself as you watch. The equations are given, so you can focus on the model.</li>
    <li>Finish with the homework at the bottom of the page, then compare your work with the solutions.</li>
    {progress_help}
  </ul>
  <p>Homework is posted for the first topic, and more is coming. The books listed under Optional reading are extra.</p>
</section>

<section id="topics">
  <h2>Topics</h2>
  {chr(10).join(out)}
  {reset}
</section>

<section>
  <h2>Optional textbook</h2>
  <p>Most of the readings come from two free resources:</p>
  <ul class="howto">
    <li><a href="{HERMAN}" target="_blank" rel="noopener">Solving Differential Equations Using Simulink</a>
        by Russell Herman, licensed under
        <a href="https://creativecommons.org/licenses/by-nc-sa/3.0/us/" target="_blank" rel="noopener">CC BY-NC-SA 3.0 US</a>.</li>
    <li><a href="{OXFORD}" target="_blank" rel="noopener">An Introduction to Using Simulink</a>
        by Eric Peasley, University of Oxford.</li>
  </ul>
  <p>Their screenshots come from older Simulink releases, so menus may look different from yours.</p>
</section>
"""
    return page_shell("Home", "index.html", body,
                      "A free video course on how to build, run, and check Simulink models, "
                      "from a first cooling model to an independent project.")

CSS = """/* Colors and fonts match the Numerical Methods course site. */
:root{
  --ink:#1c2430; --muted:#5b6672; --line:#e3e7ec; --bg:#fbfbfc; --panel:#ffffff;
  --accent:#8b2f2f; --accent-ink:#6e2424; --focus:#2e5aac; --radius:10px;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
}
*{box-sizing:border-box;}
html,body{margin:0;padding:0;}
body{
  background:var(--bg); color:var(--ink); line-height:1.6;
  font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
}
.wrap{max-width:900px;margin:0 auto;padding:0 20px;}
a{color:var(--accent-ink);}
a:hover{color:var(--accent);}
a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid var(--focus);outline-offset:3px;}
h1,h2,h3,h4{font-family:var(--sans);line-height:1.25;text-wrap:balance;}

.site-header{border-bottom:1px solid var(--line);background:var(--panel);}
.site-header .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;padding:14px 20px;gap:10px;}
.brand{font-weight:700;font-size:1.15rem;text-decoration:none;color:var(--ink);}
.brand span{font-weight:400;color:var(--muted);font-size:0.85rem;white-space:nowrap;}
.site-header nav{display:flex;flex-wrap:wrap;gap:4px 18px;font-family:var(--sans);font-size:0.92rem;}
.site-header nav a{text-decoration:none;color:var(--muted);padding:4px 2px;border-bottom:2px solid transparent;}
.site-header nav a.active{color:var(--ink);border-bottom-color:var(--accent);font-weight:600;}
.site-header nav a:hover{color:var(--ink);}

main.wrap{padding:36px 20px 60px;}
h1{font-size:2rem;letter-spacing:-0.01em;margin:0 0 0.4em;}
h2{font-size:1.35rem;margin:2.2em 0 0.8em;border-bottom:1px solid var(--line);padding-bottom:0.3em;}
.lede{font-size:1.08rem;}
.howto{padding-left:1.2em;}
.howto li{margin-bottom:0.4em;}
.callout{background:#fbeeea;border:1px solid #e7c6bc;color:var(--accent-ink);border-radius:var(--radius);padding:10px 14px;font-family:var(--sans);font-size:0.95rem;}

.chain{margin:2em 0 0;padding:22px 24px;background:#fff;border:1px solid var(--line);border-radius:var(--radius);}
.chain .eq{margin:0 0 18px;text-align:center;font-size:1.6rem;}
.chain img{display:block;width:100%;height:auto;}
.chain .plot{max-width:460px;margin:22px auto 0;}
.chain figcaption{margin-top:16px;color:var(--muted);font-family:var(--sans);font-size:0.9rem;}

.part{font-size:1.05rem;margin:1.8em 0 0.7em;}
.topicgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;}
.topiccard{display:block;background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:16px 18px;text-decoration:none;color:var(--ink);transition:border-color .15s;}
.topiccard:hover{border-color:var(--accent);color:var(--ink);}
.topiccard h4{margin:0 0 6px;font-size:1.02rem;color:var(--accent-ink);}
.topiccard p{margin:0;color:var(--muted);font-size:0.95rem;line-height:1.45;}

.blurb{margin:0;font-size:1.08rem;}
.progress,.topiccard .progress{margin:8px 0 0;color:var(--muted);font-family:var(--sans);font-size:0.9rem;}
.panels{margin-top:1.6em;display:flex;flex-direction:column;gap:18px;}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:18px 22px;}
.panel h2{margin:0 0 10px;padding:0;border:0;font-size:1.1rem;color:var(--accent-ink);}
.panel ul,.panel ol{margin:0;}
.goals{padding-left:1.2em;}
.goals li{margin-bottom:4px;}
.plain{list-style:none;padding:0;}
.plain li{padding:4px 0;}
.note{margin:0 0 10px;color:var(--muted);font-style:italic;}
.videos{list-style:none;padding:0;font-family:var(--sans);font-size:0.96rem;}
.videos li{display:flex;align-items:flex-start;gap:8px;padding:5px 0;}
.videos li a{text-decoration:none;}
.videos li input{margin:5px 0 0;width:1rem;height:1rem;flex:none;accent-color:var(--accent);cursor:pointer;}
.videos li.done a{opacity:0.55;text-decoration:line-through;}

.tag{flex:none;margin-top:3px;line-height:1.4;font-size:0.68rem;font-weight:700;letter-spacing:0.04em;color:var(--accent-ink);border:1px solid #e7c6bc;background:#fbeeea;border-radius:4px;padding:0 4px;}
.problems{padding-left:1.4em;margin-bottom:10px !important;}
.panel h3{margin:16px 0 6px;font-size:1rem;}
.topicnav{display:flex;justify-content:space-between;gap:24px;margin-top:2.5em;padding-top:1em;border-top:1px solid var(--line);font-family:var(--sans);font-size:0.95rem;}
.prevnext{text-decoration:none;font-weight:600;max-width:48%;}
.prevnext.next{text-align:right;}

.site-footer{border-top:1px solid var(--line);padding:22px 0;color:var(--muted);font-family:var(--sans);font-size:0.85rem;}

@media (max-width:600px){
  h1{font-size:1.65rem;}
  .chain{padding:18px 14px;}
  .videos li{gap:12px;padding:8px 0;}
  .videos li input{width:1.5rem;height:1.5rem;margin:0;}
}
"""

PROGRESS_JS = """(function () {
  var KEY = "intro-simulink-progress";
  var memory = [];
  function load() {
    try { var saved = JSON.parse(localStorage.getItem(KEY)); if (Array.isArray(saved)) return saved; } catch (e) {}
    return memory;
  }
  function save(ids) {
    memory = ids;
    try { localStorage.setItem(KEY, JSON.stringify(ids)); } catch (e) {}
  }
  var boxes = Array.prototype.slice.call(document.querySelectorAll("input[data-id]"));
  function count(el, ids, done) {
    var n = ids.filter(function (id) { return done.indexOf(id) !== -1; }).length;
    el.textContent = n + " of " + ids.length + " completed";
  }
  function render() {
    var done = load();
    boxes.forEach(function (box) {
      box.checked = done.indexOf(box.dataset.id) !== -1;
      box.parentNode.classList.toggle("done", box.checked);
    });
    var page = document.querySelector("[data-page-progress]");
    if (page) count(page, boxes.map(function (b) { return b.dataset.id; }), done);
    document.querySelectorAll("[data-ids]").forEach(function (el) { count(el, JSON.parse(el.dataset.ids), done); });
  }
  boxes.forEach(function (box) {
    box.addEventListener("change", function () {
      var ids = load().filter(function (id) { return id !== box.dataset.id; });
      if (box.checked) ids.push(box.dataset.id);
      save(ids);
      render();
    });
  });
  var reset = document.getElementById("reset-progress");
  if (reset) reset.addEventListener("click", function () {
    if (confirm("Clear all your checkmarks?")) { save([]); render(); }
  });
  window.addEventListener("pageshow", render);
  window.addEventListener("storage", render);
  render();
})();
"""

def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

def main():
    titles = [v for t in TOPICS for v in t["videos"]]
    unknown = set(KNOWN) - set(titles)
    if unknown:
        raise SystemExit(f"These titles in KNOWN match no video in TOPICS: {sorted(unknown)}")
    assert len(titles) == len(set(titles)), "Two videos share a title"
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    write("assets/style.css", CSS)
    write("assets/progress.js", PROGRESS_JS)
    write("index.html", render_index())
    for i, t in enumerate(TOPICS):
        write(t["slug"] + ".html", render_topic(i))
    print("Built", 1 + len(TOPICS), "pages,", len(titles), "videos,", len(KNOWN), "published")

if __name__ == "__main__":
    main()
