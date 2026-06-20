const STORAGE_KEY = "aiHciAdaptiveDashboard.preferences";
const LOG_KEY = "aiHciAdaptiveDashboard.interactions";

const defaultState = {
  userLevel: "intermediate",
  goal: "learn_fast",
  accessibilityMode: "default",
  timePreference: "morning",
  interactionCount: 0,
  recommendedLayout: "balanced",
  explanation: "The dashboard is using the default balanced study layout."
};

const controls = {
  userLevel: document.getElementById("userLevel"),
  goal: document.getElementById("goal"),
  accessibilityMode: document.getElementById("accessibilityMode"),
  resetProfile: document.getElementById("resetProfile"),
  primaryAction: document.getElementById("primaryAction"),
  timePreferenceGroup: document.getElementById("timePreferenceGroup")
};

const view = {
  profileBadge: document.getElementById("profileBadge"),
  goalBadge: document.getElementById("goalBadge"),
  layoutBadge: document.getElementById("layoutBadge"),
  heroTitle: document.getElementById("heroTitle"),
  heroCopy: document.getElementById("heroCopy"),
  focusScore: document.getElementById("focusScore"),
  loadScore: document.getElementById("loadScore"),
  advancedSignal: document.getElementById("advancedSignal"),
  recommendationMode: document.getElementById("recommendationMode"),
  recommendations: document.getElementById("recommendations"),
  workspaceTitle: document.getElementById("workspaceTitle"),
  timePreferenceLabel: document.getElementById("timePreferenceLabel"),
  taskBlocks: document.getElementById("taskBlocks"),
  interactionCount: document.getElementById("interactionCount"),
  interactionLog: document.getElementById("interactionLog"),
  engineExplanation: document.getElementById("engineExplanation")
};

let state = loadPreferences();
let interactionLog = loadInteractionLog();

function loadPreferences() {
  const saved = localStorage.getItem(STORAGE_KEY);
  if (!saved) return { ...defaultState };

  try {
    return { ...defaultState, ...JSON.parse(saved) };
  } catch {
    return { ...defaultState };
  }
}

function savePreferences() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
}

function loadInteractionLog() {
  try {
    return JSON.parse(localStorage.getItem(LOG_KEY) || "[]").slice(0, 6);
  } catch {
    return [];
  }
}

function saveInteractionLog() {
  localStorage.setItem(LOG_KEY, JSON.stringify(interactionLog.slice(0, 6)));
}

function labelize(value) {
  return value
    .split("_")
    .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
    .join(" ");
}

function logInteraction(message) {
  state.interactionCount += 1;
  interactionLog.unshift(`${new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })} - ${message}`);
  interactionLog = interactionLog.slice(0, 6);
  saveInteractionLog();
}

function calculateAdaptation() {
  const explanation = [];
  let recommendedLayout = "balanced";
  let focus = 82;
  let load = "Moderate";

  // This lightweight scoring model acts as the demo's AI-inspired adaptation engine.
  // It combines explicit user preferences with behavioral signals, then maps the
  // score to visible interface changes without sending data to any remote service.
  if (state.userLevel === "beginner") {
    recommendedLayout = "guided";
    focus -= 8;
    load = "Low";
    explanation.push("Beginner profile selected, so the UI shows fewer metrics and more guided study steps.");
  } else if (state.userLevel === "advanced") {
    recommendedLayout = "dense";
    focus += 8;
    load = "High";
    explanation.push("Advanced profile selected, so the UI exposes denser planning and advanced progress signals.");
  } else {
    explanation.push("Intermediate profile selected, so the UI balances guidance with independent task control.");
  }

  if (state.goal === "reduce_stress") {
    recommendedLayout = "calm";
    focus += 4;
    load = "Low";
    explanation.push("Reduce Stress goal selected, so notifications are softened and wellness reminders are prioritized.");
  }

  if (state.goal === "deep_focus") {
    recommendedLayout = "focus";
    focus += 10;
    explanation.push("Deep Focus goal selected, so distractions are reduced and a single task block is emphasized.");
  }

  if (state.goal === "learn_fast") {
    explanation.push("Learn Fast goal selected, so quick actions and progress-oriented recommendations are highlighted.");
  }

  if (state.accessibilityMode === "large_text") {
    explanation.push("Large Text is active, so typography and spacing increase for readability.");
  }

  if (state.accessibilityMode === "high_contrast") {
    explanation.push("High Contrast is active, so the interface switches to stronger foreground/background contrast.");
  }

  if (state.interactionCount >= 5) {
    focus += 3;
    explanation.push("Repeated interactions suggest engagement, so the engine keeps recent actions visible for continuity.");
  }

  state.recommendedLayout = recommendedLayout;
  state.explanation = explanation.join(" ");

  return {
    focus: Math.min(98, Math.max(52, focus)),
    load
  };
}

function renderRecommendations() {
  const base = {
    beginner: [
      ["Use the guided outline", "Review one concept, one example, and one reflection question."],
      ["Keep the session short", "Start with a 12-minute sprint before increasing difficulty."],
      ["Ask for clarification", "Mark confusing topics instead of pushing through uncertainty."]
    ],
    intermediate: [
      ["Balance speed and retention", "Use a 20-minute study block followed by a short self-check."],
      ["Compare examples", "Review two solved examples before attempting a new task."],
      ["Track friction", "Log where the interface or content slowed you down."]
    ],
    advanced: [
      ["Use dense review mode", "Work from metrics, summaries, and constraints before reading hints."],
      ["Challenge the model", "Test the recommendation against your own plan and revise if needed."],
      ["Compress routine tasks", "Hide basic guidance and focus on advanced performance indicators."]
    ]
  };

  const goalRecommendation = {
    learn_fast: ["Prioritize quick wins", "The dashboard promotes fast retrieval practice and visible progress."],
    reduce_stress: ["Lower pressure", "The dashboard reduces alerts and adds a recovery-oriented reminder."],
    deep_focus: ["Protect attention", "The dashboard suppresses distractions and centers one high-value task."]
  };

  const items = [goalRecommendation[state.goal], ...base[state.userLevel]];
  view.recommendations.innerHTML = items
    .map(
      ([title, copy]) => `
        <article class="recommendation-item">
          <h3>${title}</h3>
          <p>${copy}</p>
        </article>
      `
    )
    .join("");
}

function renderTasks() {
  const tasks = {
    learn_fast: [
      ["Concept sprint", "Review the core definition and one concrete example."],
      ["Recall check", "Write three facts without looking at notes."],
      ["Progress marker", "Record the topic that improved most."]
    ],
    reduce_stress: [
      ["Calm review", "Read the summary slowly and identify one manageable action."],
      ["Wellness pause", "Take a short break before the next activity."],
      ["Confidence note", "Write one part that feels clearer than before."]
    ],
    deep_focus: [
      ["Focus block", "Work on one difficult concept with notifications hidden."],
      ["Evidence check", "Connect the concept to a citation or class example."],
      ["Closure note", "Summarize the outcome in two sentences."]
    ]
  };

  view.taskBlocks.innerHTML = tasks[state.goal]
    .map(
      ([title, copy]) => `
        <article class="task-block">
          <div>
            <h3>${title}</h3>
            <p>${copy}</p>
          </div>
          <button type="button" data-task="${title}">Done</button>
        </article>
      `
    )
    .join("");
}

function explainAdaptation() {
  view.engineExplanation.textContent = state.explanation;
}

function updateAdaptiveUI() {
  const scores = calculateAdaptation();

  document.body.classList.toggle("large-text", state.accessibilityMode === "large_text");
  document.body.classList.toggle("high-contrast", state.accessibilityMode === "high_contrast");
  document.body.dataset.level = state.userLevel;
  document.body.dataset.goal = state.goal;
  document.body.dataset.layout = state.recommendedLayout;

  controls.userLevel.value = state.userLevel;
  controls.goal.value = state.goal;
  controls.accessibilityMode.value = state.accessibilityMode;

  document
    .querySelectorAll("[data-time]")
    .forEach((button) => button.classList.toggle("active", button.dataset.time === state.timePreference));

  view.profileBadge.textContent = labelize(state.userLevel);
  view.goalBadge.textContent = labelize(state.goal);
  view.layoutBadge.textContent = `${labelize(state.recommendedLayout)} layout`;
  view.focusScore.textContent = `${scores.focus}%`;
  view.loadScore.textContent = scores.load;
  view.advancedSignal.textContent = state.userLevel === "advanced" ? "8.7" : "4.2";
  view.recommendationMode.textContent = labelize(state.recommendedLayout);
  view.timePreferenceLabel.textContent = labelize(state.timePreference);
  view.interactionCount.textContent = `${state.interactionCount} actions`;

  const heroText = {
    beginner: ["Start with a guided learning path", "The interface is simplifying choices, increasing guidance, and reducing advanced metrics."],
    intermediate: ["Start a focused learning sprint", "The dashboard is balancing guidance, progress visibility, and a manageable number of choices."],
    advanced: ["Open dense performance mode", "The interface is surfacing advanced signals and compact planning blocks for faster expert review."]
  };

  if (state.goal === "reduce_stress") {
    heroText[state.userLevel][0] = "Start a calm study session";
    heroText[state.userLevel][1] = "The interface is lowering cognitive load and emphasizing wellness-oriented study steps.";
  }

  if (state.goal === "deep_focus") {
    heroText[state.userLevel][0] = "Enter deep focus mode";
    heroText[state.userLevel][1] = "The interface is reducing distractions and prioritizing one concentrated task block.";
  }

  view.heroTitle.textContent = heroText[state.userLevel][0];
  view.heroCopy.textContent = heroText[state.userLevel][1];
  view.workspaceTitle.textContent = state.goal === "deep_focus" ? "Focus block" : "Study plan";

  renderRecommendations();
  renderTasks();
  explainAdaptation();

  view.interactionLog.innerHTML = interactionLog.length
    ? interactionLog.map((item) => `<li>${item}</li>`).join("")
    : "<li>No interactions logged yet. Activity stays in this browser only.</li>";

  savePreferences();
}

function updateStateFromControls(event) {
  state[event.target.id] = event.target.value;
  logInteraction(`${event.target.labels[0].textContent} changed to ${labelize(event.target.value)}`);
  updateAdaptiveUI();
}

controls.userLevel.addEventListener("change", updateStateFromControls);
controls.goal.addEventListener("change", updateStateFromControls);
controls.accessibilityMode.addEventListener("change", updateStateFromControls);

controls.primaryAction.addEventListener("click", () => {
  logInteraction("Primary study interaction logged");
  updateAdaptiveUI();
});

controls.timePreferenceGroup.addEventListener("click", (event) => {
  const button = event.target.closest("[data-time]");
  if (!button) return;
  state.timePreference = button.dataset.time;
  logInteraction(`Study block preference changed to ${labelize(state.timePreference)}`);
  updateAdaptiveUI();
});

view.taskBlocks.addEventListener("click", (event) => {
  const button = event.target.closest("[data-task]");
  if (!button) return;
  logInteraction(`${button.dataset.task} marked done`);
  updateAdaptiveUI();
});

controls.resetProfile.addEventListener("click", () => {
  state = { ...defaultState };
  interactionLog = [];
  localStorage.removeItem(STORAGE_KEY);
  localStorage.removeItem(LOG_KEY);
  updateAdaptiveUI();
});

updateAdaptiveUI();
