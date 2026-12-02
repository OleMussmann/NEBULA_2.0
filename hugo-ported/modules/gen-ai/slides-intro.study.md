---
title: "Introduction Slides (study view)"
type: study
order: 0
---

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/escience_theme@0.4.0/components.css">

<p class="study-intro"><a href="slides-intro.deck.html">Open as presentation</a> · <a href="slides-intro.deck.html?annotations">with notes</a></p>

<section class="study-slide" id="generative-ai">

<div class="study-slide-content escience-components">

<style>
.reveal.overview {
  background-color: gray;
}
</style>


<!-- https://www.pexels.com/video/futuristic-circuit-board-animation-37013442/ -->

## Generative AI

#### A Pilot

</div>

<p class="study-present"><a href="slides-intro.deck.html#/generative-ai">Present from slide 1</a></p>

</section>

<section class="study-slide" id="overview">

<div class="study-slide-content escience-components">

<!-- https://www.pexels.com/photo/very-large-array-observation-facility-in-new-mexico-usa-5032708/ -->

## Overview

</div>

<p class="study-present"><a href="slides-intro.deck.html#/overview">Present from slide 2</a></p>

</section>

<section class="study-slide" id="a-brief-history-of-ai">

<div class="study-slide-content escience-components">

### A Brief History of AI

<div style="font-size: smaller;">

- **1940s–1950s**: neural computation, Turing’s questions and early machine intelligence
- **1956 onward**: AI becomes a named research field, initially dominated by symbolic reasoning
- **1960s–1970s**: strong optimism, expert systems and public investment
- **AI winters**: limited computing, brittle systems, theoretical limits and unmet promises reduce confidence
- **1980s–2000s**: expert systems, statistical learning, better data and larger computation
- **2010s onward**: deep learning and foundation models enable broad generative capabilities
- **2022+**: Chat LLM's (OpenAI launches public ChatGPT)

</div>

</div>

<p class="study-present"><a href="slides-intro.deck.html#/a-brief-history-of-ai">Present from slide 3</a></p>

</section>

<section class="study-slide" id="from-ai-to-genai">

<div class="study-slide-content escience-components">

### From AI to genAI

<div class="card bordered" style="font-size:0.82em;">
  <strong>Artificial Intelligence</strong>
  <div class="card bordered fragment" data-fragment-index="0">
    <strong>Machine Learning</strong>
    <div class="card bordered fragment" data-fragment-index="1">
      <strong>Deep Learning</strong>
      <div class="card fragment" data-fragment-index="2">
        <strong>Generative AI</strong>
        <div class="columns" style="--columns: repeat(4, 1fr); --gap: 1rem; text-align:center;">
          <div class="card"><strong>Language models</strong></div>
          <div class="card fragment semi-fade-out" data-fragment-index="3">Image models</div>
          <div class="card fragment semi-fade-out" data-fragment-index="3">Audio models</div>
          <div class="card fragment semi-fade-out" data-fragment-index="3">Video models</div>
        </div>
      </div>
    </div>
  </div>
</div>

</div>

<div class="study-notes">

- Most AI is not generative
- AI: expert systems, rule-based reasoning, search and planning, **and machine learning**
- Machine learning: linear regression, random forests, clustering, **and deep learning**
- Deep learning: image classifiers, speech recognition, anomaly detection, and **genAI**
- genAI: Many current models are multimodal and span several of the four types
- Simplifications:
  - Generative AI sits inside deep learning in practice today, not by definition (earlier generative methods such as Markov chains were not deep learning)
  - Not every language model is generative: encoder models such as BERT are used to classify and embed
- Language models are the focus of this module

</div>

<p class="study-present"><a href="slides-intro.deck.html#/from-ai-to-genai">Present from slide 4</a></p>

</section>

<section class="study-slide" id="ai-capabilities">

<div class="study-slide-content escience-components">

### AI Capabilities

<div class="stepper" style="--columns: 7em repeat(3, 1fr); --gap: 1em; min-height:18em; font-size:0.82em;">
  <div class="step card columns items-center">
    <strong>Create</strong>
    <span>Generate</span>
    <span>Summarize</span>
    <span>Translate</span>
  </div>
  <div class="detail columns">
    <em class="muted">e.g.</em>
    <span>Draft text, code, images, slides</span>
    <span>Papers, meeting notes, transcripts</span>
    <span>Languages, programming languages</span>
  </div>
  <div class="step card columns items-center fragment">
    <strong>Understand</strong>
    <span>Classify</span>
    <span>Extract</span>
    <span>Detect</span>
  </div>
  <div class="detail columns">
    <em class="muted">e.g.</em>
    <span>Publications, species, images, emails</span>
    <span>Metadata, entities, keywords</span>
    <span>Anomalies, fraud, tumors</span>
  </div>
  <div class="step card columns items-center fragment">
    <strong>Find</strong>
    <span>Search</span>
    <span>Recommend</span>
    <span>Predict</span>
  </div>
  <div class="detail columns">
    <em class="muted">e.g.</em>
    <span>Semantic search over documents</span>
    <span>Papers, resources</span>
    <span>Forecast outcomes with data</span>
  </div>
  <div class="step card columns items-center fragment">
    <strong>Interact</strong>
    <span>Converse</span>
    <span>Reason</span>
    <span>Act</span>
  </div>
  <div class="detail columns">
    <em class="muted">e.g.</em>
    <span>Chat assistants</span>
    <span>Solve problems, infer conclusions</span>
    <span>Use tools, execute workflows, control robots</span>
  </div>
</div>

</div>

<p class="study-present"><a href="slides-intro.deck.html#/ai-capabilities">Present from slide 5</a></p>

</section>

<section class="study-slide" id="four-roles-for-ai-in-research">

<div class="study-slide-content escience-components">

### Four roles for AI in research

1. Research object: study AI systems, data, behaviour or impacts
2. Research instrument: use AI to measure, classify, generate or analyse
3. Research co-creator: use AI during ideation, drafting or interpretation
4. Research infrastructure: embed AI in services, repositories, portals or workflows

</div>

<p class="study-present"><a href="slides-intro.deck.html#/four-roles-for-ai-in-research">Present from slide 6</a></p>

</section>

<section class="study-slide" id="what-is-an-llm">

<div class="study-slide-content escience-components">

### What is an LLM?

- Predicts the next token, one at a time: fluent ≠ true
- Non-deterministic: same prompt, different answers
- Frozen at a training cutoff: doesn't know the latest library versions
- No separation between instructions and data: everything is just text in the context
- Context window: everything the model "sees" — fills up, degrades, gets compacted

</div>

<p class="study-present"><a href="slides-intro.deck.html#/what-is-an-llm">Present from slide 7</a></p>

</section>

<section class="study-slide" id="agent-model-harness">

<div class="study-slide-content escience-components">

### Agent = Model + Harness

- **Model**: the LLM, stateless, only produces text
- **Harness**: the loop around it — runs tools, enforces permissions, manages context
  - Tools: file edits, shell, web search, MCP servers
  - Skills and instruction files `AGENTS.md`
  - "Memory" is just files fed back into the context

</div>

<p class="study-present"><a href="slides-intro.deck.html#/agent-model-harness">Present from slide 8</a></p>

</section>

<section class="study-slide" id="how-genai-fits-in-your-workflow">

<div class="study-slide-content escience-components">

### How GenAI fits in your workflow

<div class="columns" style="--columns: repeat(6, 1fr); --gap: 1rem; font-size:0.82em;">
  <div class="card" style="grid-column:span 2;">
    <strong>💬 Planning / Sparring</strong>
    <p>Discuss architecture, talk through trade-offs, get a second opinion on your design</p>
  </div>
  <div class="card fragment" style="grid-column:span 2;">
    <strong>⌨️ Tab Completion</strong>
    <p>Inline suggestions as you type — low risk, high daily value</p>
  </div>
  <div class="card fragment" style="grid-column:span 2;">
    <strong>🧱 Code Block Generation</strong>
    <p>Ask for a function, a regex, a test — review and integrate manually</p>
  </div>
  <div class="card highlight fragment" style="grid-column:span 3;">
    <strong>🤖 Agentic Coding</strong>
    <p>Model reads/writes files, runs tests, operates autonomously — <em>our focus today</em></p>
  </div>
  <div class="card fragment" style="grid-column:span 3;">
    <strong>🌟 Autonomous Agents</strong>
    <p>Execute scheduled tasks, react to web hooks, no or little user interaction</p>
  </div>
</div>

</div>

<div class="study-notes">

- Different risk profiles per use-case

</div>

<p class="study-present"><a href="slides-intro.deck.html#/how-genai-fits-in-your-workflow">Present from slide 9</a></p>

</section>

<section class="study-slide" id="what-you-can-use-it-for-today">

<div class="study-slide-content escience-components">

### What You Can Use It For Today

<div class="columns" style="--gap: 1rem; font-size:0.82em;">
  <div class="card">
    <strong>🔍 Code Explanation</strong>
    <p>Paste unfamiliar code and ask for a walkthrough — useful for legacy scripts or inherited projects</p>
  </div>
  <div class="card fragment">
    <strong>♻️ Refactoring</strong>
    <p>Restructure working code for readability, performance, or style — with tests in place first</p>
  </div>
  <div class="card fragment">
    <strong>🧪 Tests &amp; Docs</strong>
    <p>Generate unit tests and docstrings — read the tests, they reveal the model's assumptions</p>
  </div>
  <div class="card fragment">
    <strong>🚀 DevOps</strong>
    <p>CI config, Dockerfiles, environment files — well-covered territory with high AI reliability</p>
  </div>
</div>

</div>

<p class="study-present"><a href="slides-intro.deck.html#/what-you-can-use-it-for-today">Present from slide 10</a></p>

</section>

<section class="study-slide" id="strengths-weaknesses">

<div class="study-slide-content escience-components">

<!-- https://pixabay.com/illustrations/weigh-up-plus-minus-libra-2856321/ -->

## Strengths & Weaknesses

</div>

<p class="study-present"><a href="slides-intro.deck.html#/strengths-weaknesses">Present from slide 11</a></p>

</section>

<section class="study-slide" id="well-suited">

<div class="study-slide-content escience-components">

### Well Suited

- 🧑‍💻 Sparring partner / pair programmer / junior dev
- ⚗️ Prototyping and exploring unfamiliar territory
- 🤖 Automating repetitive or tedious tasks
- 🌐 Popular frameworks and languages (Python, tidyverse, SQL…)
- 🔍 Sifting through log files and stack traces
- 📚 Learning about new-to-you technologies
- 🔣 Regex (genuinely very good at this)

</div>

<p class="study-present"><a href="slides-intro.deck.html#/well-suited">Present from slide 12</a></p>

</section>

<section class="study-slide" id="dangerous-territory">

<div class="study-slide-content escience-components">

### Dangerous Territory

- 📜 Gigantic inputs — clobbers the context window
- 🔮 Used as an oracle or on autopilot
- 📈 Feature creep — it will enthusiastically build things you didn't ask for
- 🧩 Niche frameworks and languages
- 🧮 Statistical reasoning — wrong tools/types, silent NA drops, off-by-one errors
- ✨ <strong>Looks correct ≠ works correctly</strong>

<p class="card bordered highlight" style="font-size:0.75em;">
  The output reads like it was written by a competent analyst. That is exactly the danger.
</p>

</div>

<p class="study-present"><a href="slides-intro.deck.html#/dangerous-territory">Present from slide 13</a></p>

</section>

<section class="study-slide" id="slide-2-3">

<div class="study-slide-content escience-components">

> “[An LLM] doesn’t know it’s wrong. It doesn’t know anything. It’s very good at sounding right.”
>
> <span class="fragment">– Claude.ai, asked about LLMs</span>

</div>

<div class="study-notes">

Who said this quote?

LLMs are a **pattern matcher**, not reasoner:
- Hallucinations
- Overconfidence
- Domain Weakness

</div>

<p class="study-present"><a href="slides-intro.deck.html#/slide-2-3">Present from slide 14</a></p>

</section>

<section class="study-slide" id="up-skill-rather-than-de-skill">

<div class="study-slide-content escience-components">

### Up-Skill rather than De-Skill

<ul class="stepper" style="min-height:11em; font-size:0.82em;">
  <li class="step"><strong>Locate technical information quickly</strong>
    <ul class="detail"><li>Instead of reading through multiple documentation pages, you can ask AI to find the relevant function, argument, or method for your task.</li></ul>
  </li>
  <li class="step fragment"><strong>Summarise key concepts</strong>
    <ul class="detail"><li>AI can condense long documentation into concise, understandable explanations. You can even ask AI to tailor explanations to your code and dataset.</li></ul>
  </li>
  <li class="step fragment"><strong>Clarify ambiguous points</strong>
    <ul class="detail"><li>You can follow up iteratively, asking AI to rephrase explanations or provide examples.</li></ul>
  </li>
  <li class="step fragment"><strong>Code comprehension</strong>
    <ul class="detail"><li>Paste code generated by AI or colleagues and ask for line-by-line explanations.</li></ul>
  </li>
  <li class="step fragment"><strong>Contextual learning</strong>
    <ul class="detail"><li>Ask why certain functions or methods are used, what alternatives exist, and best practices.</li></ul>
  </li>
</ul>

</div>

<p class="study-present"><a href="slides-intro.deck.html#/up-skill-rather-than-de-skill">Present from slide 15</a></p>

</section>

<section class="study-slide" id="exercise-1-ai-battle-15-min">

<div class="study-slide-content escience-components">

### Exercise 1: AI Battle (15 min)

</div>

<p class="study-present"><a href="slides-intro.deck.html#/exercise-1-ai-battle-15-min">Present from slide 16</a></p>

</section>

<section class="study-slide" id="access-deployment">

<div class="study-slide-content escience-components">

<!-- https://www.pexels.com/photo/modern-workspace-with-laptop-and-code-display-34804016/ -->

## Access & Deployment

</div>

<p class="study-present"><a href="slides-intro.deck.html#/access-deployment">Present from slide 17</a></p>

</section>

<section class="study-slide" id="hosting">

<div class="study-slide-content escience-components">

### Hosting

<div class="stepper" style="--columns: 1fr 1.4fr; --gap: 1em; min-height:17em; font-size:0.82em;">
  <div class="columns muted" style="font-size:0.8em;"><span>Route</span><span>Useful when …</span></div>
  <div class="step card columns items-center">
    <strong>Commercial hosted service</strong>
    <span>Fast access and broad capability matter</span>
  </div>
  <div class="detail"><strong>Ask:</strong> What data is retained, where, for how long and under which terms?</div>
  <div class="step card columns items-center fragment">
    <strong>EU-hosted service</strong>
    <span>Jurisdiction, procurement or institutional policy matters</span>
  </div>
  <div class="detail"><strong>Ask:</strong> Which legal entity, subprocessors and service commitments apply?</div>
  <div class="step card columns items-center fragment">
    <strong>Institution-hosted service</strong>
    <span>Sensitive data or local integration matters</span>
  </div>
  <div class="detail"><strong>Ask:</strong> Who operates it, who can access logs and how is it maintained?</div>
  <div class="step card columns items-center fragment">
    <strong>Local model</strong>
    <span>Data must remain within a controlled environment</span>
  </div>
  <div class="detail"><strong>Ask:</strong> What quality, update, support and security trade-offs follow?</div>
</div>

</div>

<div class="study-notes">

- The routes run from most convenient (commercial) to most control (local)
- Open-weight models are a property of the model, not a hosting route: they can run on any of these routes
  - Useful when inspectability, adaptation or local execution matters
  - Ask: What do the licence, training-data disclosures and hardware needs permit?

</div>

<p class="study-present"><a href="slides-intro.deck.html#/hosting">Present from slide 18</a></p>

</section>

<section class="study-slide" id="residency-vs-jurisdiction">

<div class="study-slide-content escience-components">

### Residency vs Jurisdiction

- **Residency**: where the data is stored and processed
- **Jurisdiction**: whose law applies to the provider
- An EU datacenter run by a US company is still subject to the US CLOUD Act
- Also check: Data Processing Addendum (DPA), Zero Data Retention (ZDR), subprocessors, no training on your data

</div>

<div class="study-notes">

- DPA, ZDR - see Exercise 2 "Client Settings"
- Some LLM "vendors" offer models themselves, others are _routers_ that broker between you and other vendors
  - Now you have _two_ companies to check

</div>

<p class="study-present"><a href="slides-intro.deck.html#/residency-vs-jurisdiction">Present from slide 19</a></p>

</section>

<section class="study-slide" id="cost-model">

<div class="study-slide-content escience-components">

### Cost Model

- **Subscription**: flat fee, usage limits
- **API**: pay per token, input and output priced separately
- Agentic use consumes far more tokens than chat — the whole context is re-sent every turn
  - Cache hits are cheaper, but cost still piles up
- Larger models cost more: match model size to the task

</div>

<div class="study-notes">

- Input tokens: what you type
- Output tokens: what the LLM returns
- Cache: input + output of previous turns
  - The agent processes _the entire conversation_ every turn
- Tips
  - Start a new conversation for a new topic
  - Use cheaper models for simpler tasks
  - Play with the "thinking" level of models

</div>

<p class="study-present"><a href="slides-intro.deck.html#/cost-model">Present from slide 20</a></p>

</section>

<section class="study-slide" id="a-framework-for-tool-assessment">

<div class="study-slide-content escience-components">

### A Framework for Tool Assessment

<div style="font-size: smaller;">

- **Purpose** What research task is being supported, and what would count as success?
- **Data** What information enters the system, and is it sensitive, personal, confidential or unpublished?
- **Control** Who can inspect, correct, stop and reproduce the workflow?
- **Evidence** How will quality, bias, uncertainty and failure be checked?
- **Governance** Which policies, licences, contracts and responsibilities apply?
- **Continuity** Can the work be rerun if the model, provider or interface changes?

</div>

</div>

<p class="study-present"><a href="slides-intro.deck.html#/a-framework-for-tool-assessment">Present from slide 21</a></p>

</section>

<section class="study-slide" id="security-biases-ethics">

<div class="study-slide-content escience-components">

<!-- https://www.pexels.com/photo/a-golden-balance-scale-beside-a-laptop-6077797/ -->

## Security, Biases & Ethics

</div>

<p class="study-present"><a href="slides-intro.deck.html#/security-biases-ethics">Present from slide 22</a></p>

</section>

<section class="study-slide" id="a-risk-map-for-research-support">

<div class="study-slide-content escience-components">

### A Risk Map for Research Support

<div class="stepper preview" style="font-size:0.82em;">
  <div class="columns" style="--columns: repeat(12, 1fr); --gap: 0.6em;">
    <div class="step card" style="grid-column:span 3;"><strong>🎯 Reliability</strong></div>
    <div class="step card fragment" style="grid-column:span 3;"><strong>🔒 Privacy</strong></div>
    <div class="step card fragment" style="grid-column:span 3;"><strong>🛡️ Security</strong></div>
    <div class="step card fragment" style="grid-column:span 3;"><strong>⚖️ Bias</strong></div>
    <div class="step card fragment" style="grid-column:span 4;"><strong>©️ Copyright</strong></div>
    <div class="step card fragment" style="grid-column:span 4;"><strong>🔁 Reproducibility</strong></div>
    <div class="step card fragment" style="grid-column:span 4;"><strong>🌱 Sustainability</strong></div>
  </div>
  <div class="details">
    <div class="detail">
      <strong class="label">🎯 Reliability</strong>
      <div class="columns" style="--gap: 2em;">
        <div><strong>Typical failure</strong><br>Plausible but false claims, fabricated references or buggy code</div>
        <div><strong>Support response</strong><br>Require source checking, tests, domain review and uncertainty labels</div>
      </div>
    </div>
    <div class="detail">
      <strong class="label">🔒 Privacy</strong>
      <div class="columns" style="--gap: 2em;">
        <div><strong>Typical failure</strong><br>Sensitive prompts or files reach an external provider</div>
        <div><strong>Support response</strong><br>Classify data, use approved environments and minimise inputs</div>
      </div>
    </div>
    <div class="detail">
      <strong class="label">🛡️ Security</strong>
      <div class="columns" style="--gap: 2em;">
        <div><strong>Typical failure</strong><br>Prompt injection, malicious content, unsafe tool calls or leaked secrets</div>
        <div><strong>Support response</strong><br>Limit permissions, sandbox actions and review connected tools</div>
      </div>
    </div>
    <div class="detail">
      <strong class="label">⚖️ Bias</strong>
      <div class="columns" style="--gap: 2em;">
        <div><strong>Typical failure</strong><br>Training data or evaluation gaps shape outputs</div>
        <div><strong>Support response</strong><br>Examine affected groups, document limitations and seek domain expertise</div>
      </div>
    </div>
    <div class="detail">
      <strong class="label">©️ Copyright</strong>
      <div class="columns" style="--gap: 2em;">
        <div><strong>Typical failure</strong><br>Outputs or training data create unclear reuse conditions</div>
        <div><strong>Support response</strong><br>Check licences, provenance, attribution and institutional guidance</div>
      </div>
    </div>
    <div class="detail">
      <strong class="label">🔁 Reproducibility</strong>
      <div class="columns" style="--gap: 2em;">
        <div><strong>Typical failure</strong><br>Model, prompt, retrieval context or interface changes</div>
        <div><strong>Support response</strong><br>Record versions, inputs, settings, outputs and review decisions</div>
      </div>
    </div>
    <div class="detail">
      <strong class="label">🌱 Sustainability</strong>
      <div class="columns" style="--gap: 2em;">
        <div><strong>Typical failure</strong><br>Resource-intensive computation or duplicated infrastructure</div>
        <div><strong>Support response</strong><br>Match model size and frequency to the task; prefer proportionate use</div>
      </div>
    </div>
  </div>
</div>

</div>

<div class="study-notes">

- Privacy includes confidentiality
- Bias includes representativeness
- Copyright includes licensing

</div>

<p class="study-present"><a href="slides-intro.deck.html#/a-risk-map-for-research-support">Present from slide 23</a></p>

</section>

<section class="study-slide" id="the-lethal-trifecta">

<div class="study-slide-content escience-components">

### The Lethal Trifecta

Dangerous when an agent has **all three**:

1. Access to private data 🔐
2. Exposure to untrusted content (web pages, issues, emails, files) 🌐
3. A way to communicate externally 📤

<br>
<br>

<ul>
  <li class="fragment">Remove one leg, and prompt injection loses most of its teeth.</li>
  <li class="fragment">Sandboxing can help protecting against injection <em>and</em> mistakes.</li>
</ul>

</div>

<p class="study-present"><a href="slides-intro.deck.html#/the-lethal-trifecta">Present from slide 24</a></p>

</section>

<section class="study-slide" id="licensing">

<div class="study-slide-content escience-components">

### Licensing

- Purely AI-generated output is likely not copyrightable (US and EU)
- Open-source licences rely on copyright, so licensing purely AI-written code is shaky
- Generated code may reproduce licensed code verbatim
  - Snippet scanners exist (e.g. SCANOSS), but tooling is immature
  - Vendor "public code" filters and indemnities shift liability, but don't guarantee clean code
- Some open-source projects restrict or ban AI-generated contributions

</div>

<p class="study-present"><a href="slides-intro.deck.html#/licensing">Present from slide 25</a></p>

</section>

<section class="study-slide" id="exercise-2-checking-ai-client-settings-15-mins">

<div class="study-slide-content escience-components">

### Exercise 2: Checking AI Client Settings (15 mins)

</div>

<p class="study-present"><a href="slides-intro.deck.html#/exercise-2-checking-ai-client-settings-15-mins">Present from slide 26</a></p>

</section>

<section class="study-slide" id="practice">

<div class="study-slide-content escience-components">

<!-- https://www.pexels.com/photo/young-man-jumping-on-green-hill-5104548/ -->

## Practice

</div>

<p class="study-present"><a href="slides-intro.deck.html#/practice">Present from slide 27</a></p>

</section>

<section class="study-slide" id="good-practices">

<div class="study-slide-content escience-components">

### Good Practices

1. Before touching code, discuss the architecture with the AI — it's a good sparring partner
2. Ask it to review your plan and surface edge cases you haven't considered
3. Supply links to relevant documentation in your prompt
4. Write the agreed plan to a file — this becomes compact context for future sessions

</div>

<div class="study-notes">

- Also see tab "Prompt Engineering"

</div>

<p class="study-present"><a href="slides-intro.deck.html#/good-practices">Present from slide 28</a></p>

</section>

<section class="study-slide" id="the-prompt-framework">

<div class="study-slide-content escience-components">

### The Prompt Framework

**Role + Context + Task + Constraints + References**

<table style="width:100%; border-collapse:collapse; font-size: smaller;">
  <tr>
    <th scope="row" style="padding:0.4rem 0.8rem; white-space:nowrap;">Role</th>
    <td style="padding:0.4rem 0.8rem;">"You are helping an RSE writing a data analysis pipeline in Python…"</td>
  </tr>
  <tr>
    <th scope="row" style="padding:0.4rem 0.8rem; white-space:nowrap;">Context</th>
    <td style="padding:0.4rem 0.8rem;">Hardware, data format, scale, existing codebase, language/version</td>
  </tr>
  <tr>
    <th scope="row" style="padding:0.4rem 0.8rem; white-space:nowrap;">Task</th>
    <td style="padding:0.4rem 0.8rem;">Specific, measurable outcome — not "make it faster", but "reduce runtime below 30s on 10GB input"</td>
  </tr>
  <tr>
    <th scope="row" style="padding:0.4rem 0.8rem; white-space:nowrap;">Constraints</th>
    <td style="padding:0.4rem 0.8rem;">Memory limits, coding conventions, libraries allowed, what must not change</td>
  </tr>
  <tr>
    <th scope="row" style="padding:0.4rem 0.8rem; white-space:nowrap;">References</th>
    <td style="padding:0.4rem 0.8rem;">Package docs, similar code, API specs — especially for niche libraries</td>
  </tr>
</table>

</div>

<div class="study-notes">

- The better models get, the less important the "Role" becomes

</div>

<p class="study-present"><a href="slides-intro.deck.html#/the-prompt-framework">Present from slide 29</a></p>

</section>

<section class="study-slide" id="prompt-engineering-tips">

<div class="study-slide-content escience-components">

### Prompt Engineering Tips

<div style="font-size: smaller;">

- Start broad ➜ discuss ➜ refine ➜ add constraints before implementation
- Ambiguity during <em>implementation</em> is dangerous — be precise about signatures, types, return values
- Ask for <strong>options</strong>: "Give me three approaches and their trade-offs"
- Ask for <strong>steps</strong>: "Walk me through this optimisation step by step"
- Provide <strong>examples</strong>: "This R function does X — implement the equivalent in Python"
- Explaining the problem clearly helps <em>you</em> understand it better too

</div>

</div>

<div class="study-notes">

- Writing a good prompt _requires the same clarity as writing a good specification_.
- If you can't write a good specification, you have not fully defined the problem yet.

</div>

<p class="study-present"><a href="slides-intro.deck.html#/prompt-engineering-tips">Present from slide 30</a></p>

</section>

<section class="study-slide" id="transparency-about-ai">

<div class="study-slide-content escience-components">

### Transparency about AI

Record, where relevant:

- purpose and research activity
- tool, provider, model and access route
- date or version information
- data or context supplied
- material generated, transformed or evaluated
- human review and verification performed
- limitations, uncertainty and unresolved concerns
- how the use affected authorship, attribution or interpretation

</div>

<p class="study-present"><a href="slides-intro.deck.html#/transparency-about-ai">Present from slide 31</a></p>

</section>

<section class="study-slide" id="exercise-3-ai-declaration-tool-15-min">

<div class="study-slide-content escience-components">

### Exercise 3: AI Declaration Tool (15 min)

</div>

<p class="study-present"><a href="slides-intro.deck.html#/exercise-3-ai-declaration-tool-15-min">Present from slide 32</a></p>

</section>

<section class="study-slide" id="wrap-up">

<div class="study-slide-content escience-components">

<!-- https://www.pexels.com/photo/a-notebook-with-blank-pages-6192336/ -->

## Wrap-Up

</div>

<p class="study-present"><a href="slides-intro.deck.html#/wrap-up">Present from slide 33</a></p>

</section>

<section class="study-slide" id="key-takeaways">

<div class="study-slide-content escience-components">

### Key Takeaways

- Generative AI is a changing capability family.
- Good advice starts with purpose, data, control, evidence, governance and continuity.
- Human review, domain knowledge and reproducible records remain central.
- Tool choice should follow the research workflow and institutional context.
- Research support professionals can turn broad principles into practical routes for safe, FAIR and sustainable use.

</div>

<p class="study-present"><a href="slides-intro.deck.html#/key-takeaways">Present from slide 34</a></p>

</section>

<section class="study-slide" id="slide-6-2">

<div class="study-slide-content escience-components">

[www.esciencecenter.nl](https://www.esciencecenter.nl)

info@esciencecenter.nl

020 - 460 47 70

</div>

<p class="study-present"><a href="slides-intro.deck.html#/slide-6-2">Present from slide 35</a></p>

</section>
