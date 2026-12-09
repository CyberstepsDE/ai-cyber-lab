const controlSelect = document.getElementById("control");
const requirementBox = document.getElementById("requirement");
const resultBox = document.getElementById("result");
const checkButton = document.getElementById("check");

let controls = [];

function showMessage(message, isError) {
  resultBox.textContent = "";
  const p = document.createElement("p");
  p.textContent = message;
  p.className = isError ? "error" : "placeholder";
  resultBox.appendChild(p);
}

// Plain display of the answer. Step 6 makes it look better and marks quotes.
function showResult(data) {
  resultBox.textContent = "";
  const add = (label, value) => {
    const p = document.createElement("p");
    const strong = document.createElement("strong");
    strong.textContent = label + " ";
    p.appendChild(strong);
    p.appendChild(document.createTextNode(value));
    resultBox.appendChild(p);
  };
  const statusLine = document.createElement("p");
  const badge = document.createElement("span");
  badge.textContent = data.status;
  badge.className = "badge " + data.status.replace(" ", "-");
  statusLine.appendChild(document.createTextNode("Status: "));
  statusLine.appendChild(badge);
  resultBox.appendChild(statusLine);
  if (data.quotes.length === 0) {
    add("Quotes:", "none");
  } else {
    const heading = document.createElement("p");
    const headingText = document.createElement("strong");
    headingText.textContent = "Quotes (checked by the app against your text):";
    heading.appendChild(headingText);
    resultBox.appendChild(heading);
    const list = document.createElement("ul");
    for (const quote of data.quotes) {
      const item = document.createElement("li");
      item.appendChild(document.createTextNode('"' + quote.text + '" '));
      const mark = document.createElement("span");
      mark.textContent = quote.found ? "(found)" : "NOT FOUND";
      if (!quote.found) mark.className = "error";
      item.appendChild(mark);
      list.appendChild(item);
    }
    resultBox.appendChild(list);
  }
  add("Missing:", data.missing || "nothing named");
  add("Follow-up questions:", data.questions.length ? data.questions.join(" | ") : "none");
}

function showRequirement() {
  const control = controls.find((c) => c.id === controlSelect.value);
  requirementBox.textContent = control ? control.requirement : "";
}

async function loadControls() {
  try {
    const response = await fetch("controls.json");
    if (!response.ok) throw new Error("HTTP " + response.status);
    controls = await response.json();
    for (const control of controls) {
      const option = document.createElement("option");
      option.value = control.id;
      option.textContent = control.name;
      controlSelect.appendChild(option);
    }
    showRequirement();
  } catch (error) {
    showMessage("Could not load the list of controls.", true);
  }
}

controlSelect.addEventListener("change", showRequirement);

// Sends the access code, the control and the text to the server function.
checkButton.addEventListener("click", async () => {
  const text = document.getElementById("text").value.trim();
  const passcode = document.getElementById("passcode").value;
  if (!passcode) return showMessage("Please enter the access code.", true);
  if (!text) return showMessage("Please paste a text to check.", true);

  checkButton.disabled = true;
  showMessage("Checking...", false);
  try {
    const response = await fetch("/api/check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ passcode, controlId: controlSelect.value, text }),
    });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) return showMessage(data.error || "Request failed.", true);
    showResult(data);
  } catch (error) {
    showMessage("Could not reach the server.", true);
  } finally {
    checkButton.disabled = false;
  }
});

loadControls();
