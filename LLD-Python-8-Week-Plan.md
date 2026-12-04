# 8-Week LLD Plan (Python)

Assumes about **1.5–2 hours a day**. Each week has what to **watch**, what to **do**, and a **done when** check before you move on. Concepts come from the Hindi channels you already like; all the coding is in Python.

---

## Week 1: Python OOP basics

> You can't do LLD well without solid OOP in Python.

### Watch
- **Corey Schafer, "Python OOP Tutorials"** (6 videos, English). Covers classes, class vs instance variables, inheritance, and dunder methods (`__init__`, `__repr__`, `__eq__`).
- Then look up the official docs or a short tutorial on `dataclasses`, `abc.ABC` / `@abstractmethod`, `enum.Enum` and type hints. You'll use these in every LLD solution.

### Do
- [ ] Model a library in Python: `Book`, `Member`, `Library`, with `Enum` for book status and `@dataclass` for the models.
- [ ] Write one abstract class, `Account(ABC)`, with two subclasses, `SavingsAccount` and `CurrentAccount`.

**✅ Done when:** you can explain the difference between inheritance and composition, and when you'd pick each one.

---

## Week 2: SOLID principles and class relationships

### Watch
- The SOLID and OOP videos from the **Coder Army** or **CodeNCode** LLD playlist (Hindi). The code there is in C++/Java — pause after each principle and rewrite their example in Python.
- The intro or roadmap playlist from your PDF (step 1).

### Do
- [ ] For each SOLID principle, write a small "bad" example and a "fixed" example in Python (5 small files).
- [ ] Learn to draw a basic UML class diagram: classes, has-a vs is-a arrows, and multiplicity (`1..*`). Pen and paper is fine.

**✅ Done when:** you can look at a class and say which SOLID principle it breaks.

---

## Weeks 3–4: The design patterns (about one per day)

### Watch
- The design-pattern videos in your chosen LLD playlist, for intuition in Hindi.
- **ArjanCodes** (YouTube, English). Covers Strategy, Observer, Factory and other patterns in idiomatic Python. Search for "ArjanCodes strategy pattern", "observer pattern" and so on.
- **Refactoring.Guru** (`refactoring.guru/design-patterns/python`). Read it alongside the videos.

### Order (most important first)
1. [ ] Strategy
2. [ ] Observer
3. [ ] Factory
4. [ ] Singleton
5. [ ] State
6. [ ] Builder
7. [ ] Decorator
8. [ ] Adapter
9. [ ] Command
10. [ ] Composite
11. [ ] Chain of Responsibility *(not in your PDF, but needed for the ATM problem)*

### Do for each pattern
- Write a 20–40 line Python version **from memory** after watching.
- Write one line in a notes file: `Use when ___. Example: ___.`

> **Python tip:** Python often makes patterns simpler. A Strategy can just be a function you pass in, and Singleton is often just a module-level object. Learn the class-based version for interviews anyway, and mention the Pythonic shortcut — it shows you know the language.

**✅ Done when:** you can say which pattern fits a scenario without looking it up (e.g. "different payment methods" → Strategy).

---

## Week 5: Your first machine coding problems (easy)

> Start working against a timer now.

### Do
Using problems from `workat.tech/machine-coding/practice`:
- [ ] Tic-Tac-Toe
- [ ] Snake & Ladder
- [ ] 2048 Game

### Format for each one (copy this every time)

| Time | Step |
|---|---|
| 10 min | Read the problem, list requirements, sketch classes on paper |
| 75 min | Build it in Python (`models.py`, `services.py`, `main.py`), core features first |
| 15 min | Add your own twist ("now support N players" or "add undo") and note how much code changed |
| Afterwards | Compare with workat.tech's solution and the Python version in `ashishps1/awesome-low-level-design`; write down 2–3 things they did better |

**✅ Done when:** you can finish an easy problem in 90 minutes with code that runs.

---

## Week 6: Core interview problems (part 1)

Watch the solution video for each problem in your LLD playlist — **but only after you've attempted it yourself.**

### Do
- [ ] **Parking Lot** — Strategy for spot allocation, Factory for vehicles
- [ ] **Splitwise** — Strategy for equal/exact/percent splits
- [ ] **Library Management System**
- [ ] **Elevator System** — State for elevator status, Strategy for scheduling

---

## Week 7: Concurrency in Python + core problems (part 2)

### Watch
- **Corey Schafer, "Python Threading Tutorial"**, plus his `concurrent.futures` video.
- Any short video on the **Python GIL**. Know what it is and why threads still help with waiting on I/O.

### Learn
- `threading.Thread`
- `threading.Lock`
- `queue.Queue`
- `ThreadPoolExecutor`

### Do
- [ ] **Movie Ticket Booking (BookMyShow)** — add a `threading.Lock` so two threads can't book the same seat. Test it by starting 10 threads that all try to book seat A1.
- [ ] **Notification System** — Observer and Factory (Email/SMS/Push)
- [ ] **Food Delivery** — State for the order lifecycle, Strategy for delivery-partner matching
- [ ] A thread-safe **producer-consumer** example with `queue.Queue`

**✅ Done when:** you can explain what a race condition is and show how your lock prevents one.

---

## Week 8: Harder problems and mock interviews

### Do
- [ ] **Problems:** ATM (State + Chain of Responsibility), In-Memory Key-Value Store, Rate Limiter, Ride-Sharing
- [ ] **Mock interviews (2–3):** get a friend to pick a problem you haven't seen and give you 90 minutes. At the end they add a new requirement, and you explain your design out loud for 5 minutes.
- [ ] **Design only (no full build)** for the big ones from your PDF: Chat App, Google Drive, E-commerce. Just the classes and the main flows.

---

## Rules that apply throughout

1. **Attempt before watching.** Watching a solution first feels productive but teaches you much less.
2. **Keep everything in one GitHub repo** (`lld-python/`), with one folder per problem. It's your revision material, and you can also share it with recruiters.
3. **Get the code running first, then make it elegant.** In the real round, a working program with decent structure beats a beautiful one that doesn't run.
4. **Revise on weekends.** Spend 30 minutes re-reading your pattern notes and one old solution.
