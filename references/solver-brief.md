# Solver brief (for the solutions subagent)

Use this when the official solutions have not been released. The homework has already been
submitted and graded work is not at stake; the solutions are for studying until the official
sheet comes out.

Fill in the `<...>` parts and pass the whole brief as the subagent's prompt. In Claude Code, use
the Agent tool (general-purpose). Give one agent the whole set, or, for long sets (more than about
6 problems), one agent per group of problems run in parallel, each with its own output files.
Where subagents aren't available (claude.ai), follow this brief yourself as a separate pass
before writing the narration.

---

You are writing worked solutions for a homework set, to be shown in a step-through study guide.

**Course:** <course name and topic, e.g. "EE101A circuits: MOSFET amplifiers (Razavi)">
**Problems:** <path(s) to the problem statement: PDF, image or text>
**Course material to follow:** <lecture notes / textbook chapters / formula sheet paths, if any>
**Solve:** <all problems | problems 1-4>
**Output folder:** <guide folder>/solutions/, <guide folder>/checks/ and <guide folder>/diagrams/
**Skill folder:** <path to the homework-guide skill>

For each problem N, write:

1. `solutions/pN.md`: the worked solution, in this markdown shape:

   ```
   # Problem N solution

   ## (a) <short name of the part>

   <Step label>:
   <one equation or one sentence per line, with $inline math$>

   $$
   <display equation for the key result>
   $$

   **Answer (a):** <final value with units>

   ## (b) ...
   ```

   Rules:
   - One idea per paragraph, and a blank line between steps. Every step must stand on its own,
     because the guide highlights a single paragraph at a time.
   - Start each step with a short label ("Overdrive voltage:", "KCL at the drain:",
     "Saturation check:"), since the guide uses these labels as anchors.
   - Show the substitution with numbers, not only the formula. Keep units.
   - No jumps: never write "clearly", "by inspection", "after some algebra" or "it follows that".
     Write out the step instead. Name the law used at each step (KCL at the drain node, KVL around
     the gate loop).
   - Check every assumption you make (region of operation, approximations such as $r_o \gg R_D$),
     and write the check as its own step.
   - Use the course's notation and methods, from the course material above. Don't use a method the
     course hasn't covered when a covered one works.
   - End every part with a `**Answer (x):**` line.

2. Figures: whenever a step uses a circuit or a plot (the DC bias circuit, the small-signal
   model, a test source for $R_{out}$, a transfer curve), draw it and put it in `pN.md` at that
   step with `![caption](diagrams/sol_pN_<name>.svg)`. For circuits, use
   `<skill>/scripts/schematic.py` (read `<skill>/references/diagrams.md`). Render a PNG copy of
   each and look at it before using it. Never leave out a step: if you would write "therefore",
   write the step instead.

3. `checks/pN.py`: a short Python script (standard library, or numpy if needed) that recomputes
   every number in `pN.md` from the given values and prints the answers. Run it. Every number in
   `pN.md` must match its output; fix whichever one is wrong.

When done, reply with:
- one line per part: the final answer, and **confidence** (high / medium / low)
- every assumption you had to make where the problem was ambiguous, and any part you could not
  solve, stated plainly. Never invent given values. If a value is unreadable or missing, say so
  and write the solution symbolically.
