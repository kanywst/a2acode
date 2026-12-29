// Copy buttons on commands, and the replay in the robot's screen.
for (const cmd of document.querySelectorAll(".cmd")) {
  const line = document.createElement("div");
  line.className = "line";
  cmd.replaceWith(line);
  const button = document.createElement("button");
  button.type = "button";
  button.className = "copy";
  button.textContent = "Copy";
  button.setAttribute("aria-label", `Copy: ${cmd.textContent}`);
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(cmd.textContent);
      button.textContent = "Copied";
    } catch {
      getSelection().selectAllChildren(cmd);
      button.textContent = "Selected";
    }
    setTimeout(() => (button.textContent = "Copy"), 1500);
  });
  line.append(cmd, button);
}

// Output recorded from `a2acode call` against the echo backend.
const runs = {
  allow: `<span class="ps">$</span> a2acode call "allow" --task …

  · <span class="ok">✓</span> Echo
sudo reboot
<span class="ok">[completed]</span> $0.0 · 1.0 turns`,
  deny: `<span class="ps">$</span> a2acode call "no, leave the machine up" --task …

  · ✗ Echo: permission denied: no, leave the machine up
permission denied; nothing run (no, leave the machine up)
<span class="ok">[completed]</span> $0.0 · 1.0 turns`,
};
const said = {
  allow: "You approved it, so the task carried on.",
  deny: "You refused, so nothing ran.",
};

const robot = document.querySelector(".robot");
const log = document.getElementById("log");
const question = document.getElementById("question");
const choices = document.getElementById("choices");
const again = document.getElementById("again");
const paused = { log: log.innerHTML, question: question.textContent };

function show(state) {
  const waiting = state === "waiting";
  robot.dataset.state = state;
  log.innerHTML = waiting ? paused.log : runs[state];
  question.textContent = waiting ? paused.question : said[state];
  choices.hidden = !waiting;
  again.hidden = waiting;
}

choices.addEventListener("click", (event) => {
  const { answer } = event.target.dataset;
  if (!answer) return;
  show(answer);
  again.focus({ preventScroll: true });
});
again.addEventListener("click", () => {
  show("waiting");
  choices.querySelector("button").focus({ preventScroll: true });
});
show("waiting");
