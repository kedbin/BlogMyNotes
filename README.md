### Problem Statement

I tackle the "Writer's Block of the Expert." Many engineers and scientists have brilliant, complex ideas trapped in messy notebooks, whiteboard photos, or fragmented thoughts. They want to share these insights but lack the time or editorial skill to transform raw inputs into polished, scientifically-grounded articles that resonate with a broader audience. Specifically, I am solving for the creation of high-quality content for a niche technical journal called **"Relearn.ing"**, which demands a very specific, rigor-heavy, engineering-first voice.

### Why agents?

Agents are the perfect solution here because "writing a good article" is not a linear task; it's a cyclic process of **research, drafting, critiquing, and refining**.

1.  **Iterative Quality Control:** A single LLM prompt often struggles to strictly adhere to complex style guides (e.g., "Use first person," "No LaTeX," "Specific YAML frontmatter") while simultaneously being creative. My architecture splits these concerns: one agent writes, another critiques.
2.  **External Verification:** The "Researcher" agent needs autonomy to search the web for 15-20 legitimate scientific sources to back up claims. A standard chatbot might hallucinate citations; an agent with tools can verify them.
3.  **Multimodal Orchestration:** The workflow starts with raw, often visual data (images of notes) and ends with structured text. Agents handle this hand-off seamlessly.

### What you created

I built **"BlogMyNotes"**, an automated editorial newsroom for the "Relearn.ing" journal.

**Architecture:**
I implemented a **Hierarchical Loop Architecture**:
*   **Root Agent (Orchestrator):** The entry point. It accepts multimodal input (e.g., an image of handwritten notes), digitizes it, extracts the "seed idea," and passes it to the refinement team.
*   **Refinement Agent (LoopAgent):** This wrapper runs the editorial cycle up to 5 times or until the draft meets the quality bar.
    *   **Sequential Refiner:** Inside the loop, two agents work in a strict relay:
        *   **Researcher Agent:** The writer. It uses `google_search` to find real academic papers and writes the draft following the "Relearn.ing" Design Guide.
        *   **Critic Agent:** The editor. It evaluates the draft against a strict rubric (Scientific Rigor, Design Guide Compliance, Actionability). It assigns a score (1-10) and provides specific feedback. If the score is >= 8, it triggers the `exit_loop` tool to finalize the article.

### Demo

*(Imagine a video or screenshot here)*

**Input:** A photo of a sticky note saying: *"Microservices are like biological cells. We need to stop treating them like monoliths. Focus on the membrane (API)."*

**Process:**
1.  **Researcher:** Searches for "biological systems theory in software architecture" and "Conway's Law."
2.  **Draft 1:** Produces a text.
3.  **Critic:** "Score: 6/10. Violation: You used 'We' instead of 'I'. Missing YAML frontmatter. Need more citations."
4.  **Loop:** Researcher rewrites, correcting the voice and adding the frontmatter.
5.  **Final Output:** A polished Markdown file:
    ```markdown
    ---
    title: "The Cell Membrane: An API Protocol"
    category: "Relearn Engineering / Microservices"
    ...
    ---
    # The Fallacy
    We treat services like castles...
    # The Model
    Biology teaches us that the membrane is defined by what it lets in...
    ```

### The Build

I used the **Google Agent Development Kit (ADK)** (specifically the `google.adk.agents` library) to structure my application.

*   **Models:** `gemini-3-pro-preview` for its advanced reasoning and multimodal capabilities.
*   **Tools:**
    *   `google_search`: For grounding content in reality.
    *   `exit_loop`: To allow the Critic to autonomously decide when the work is "done."
*   **Logic:**
    *   `LoopAgent` for the iterative refinement cycle.
    *   `SequentialAgent` to ensure the Critic always speaks *after* the Researcher.

### If I had more time, this is what I'd do

1.  **Human-in-the-Loop:** Add a step where the user can offer mid-flight feedback before the final polish ("Make it punchier").
2.  **Image Generation:** Add an "Illustrator Agent" that generates diagrams or cover art based on the article's metaphors using an image generation model.
3.  **Deployment:** Deploy this as a Telegram or Discord bot so I can snap a picture of my notebook and receive a draft article directly in the chat.
4.  **Knowledge Graph:** Instead of just searching the web, allow the agent to search my personal Obsidian/Notion database to link the new article with my past notes.
