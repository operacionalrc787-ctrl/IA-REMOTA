const loginView = document.querySelector("#login-view");
const chatView = document.querySelector("#chat-view");
const loginForm = document.querySelector("#login-form");
const loginError = document.querySelector("#login-error");
const chatForm = document.querySelector("#chat-form");
const promptInput = document.querySelector("#prompt");
const messagesView = document.querySelector("#messages");
const welcome = document.querySelector("#welcome");
const sendButton = document.querySelector("#send-button");
const routeStatus = document.querySelector("#route-status");
const toast = document.querySelector("#toast");
const history = [];
let busy = false;
let toastTimer;

function showToast(text) {
  toast.textContent = text;
  toast.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.hidden = true; }, 5000);
}
async function api(path, options = {}) {
  const response = await fetch(path, { credentials: "same-origin", ...options });
  if (!response.ok) {
    let detail = "Não foi possível concluir a solicitação.";
    try { detail = (await response.json()).error || detail; } catch {}
    throw new Error(detail);
  }
  return response;
}
function setLoggedIn(isLoggedIn) {
  loginView.hidden = isLoggedIn;
  chatView.hidden = !isLoggedIn;
}
function addMessage(role, text) {
  const item = document.createElement("article");
  item.className = "message " + role;
  const body = document.createElement("div");
  body.className = "message-body";
  body.textContent = text;
  if (role === "assistant") {
    const meta = document.createElement("div");
    meta.className = "message-meta";
    meta.textContent = "Jarvis";
    item.append(meta);
  }
  item.append(body);
  messagesView.append(item);
  welcome.hidden = true;
  item.scrollIntoView({ block: "nearest", behavior: "smooth" });
  return { item, body };
}
function addSources(container, sources) {
  if (!Array.isArray(sources) || !sources.length) return;
  const section = document.createElement("div");
  section.className = "sources";
  const heading = document.createElement("strong");
  heading.textContent = "Fontes consultadas";
  section.append(heading);
  for (const source of sources) {
    if (typeof source.url !== "string" || !source.url.startsWith("https://")) continue;
    const link = document.createElement("a");
    link.href = source.url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = source.title || source.url;
    section.append(link);
  }
  container.append(section);
}
function parseEvent(block) {
  const lines = block.split("\n");
  const event = lines.find(line => line.startsWith("event:"))?.slice(6).trim() || "message";
  const data = lines.filter(line => line.startsWith("data:")).map(line => line.slice(5).trim()).join("\n");
  try { return { event, data: JSON.parse(data) }; } catch { return { event, data: {} }; }
}
async function streamChat() {
  if (busy) return;
  const text = promptInput.value.trim();
  if (!text) return;
  busy = true;
  sendButton.disabled = true;
  routeStatus.textContent = "Escolhendo o agente…";
  addMessage("user", text);
  history.push({ role: "user", content: text });
  promptInput.value = "";
  promptInput.style.height = "auto";
  const assistant = addMessage("assistant", "");
  const prior = history.slice(-15, -1);
  const requestMessages = prior.concat([{ role: "user", content: text }]);
  try {
    const response = await api("/api/chat", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ messages: requestMessages }),
    });
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let pending = "";
    let answer = "";
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      pending += decoder.decode(value, { stream: true });
      let boundary;
      while ((boundary = pending.indexOf("\n\n")) >= 0) {
        const block = pending.slice(0, boundary);
        pending = pending.slice(boundary + 2);
        if (!block.trim()) continue;
        const parsed = parseEvent(block);
        if (parsed.event === "meta") {
          routeStatus.textContent = parsed.data.agent + " · " + parsed.data.model.split("/").pop();
          assistant.item.querySelector(".message-meta").textContent = parsed.data.agent;
          if (parsed.data.searchNotice) showToast(parsed.data.searchNotice);
        } else if (parsed.event === "token") {
          answer += parsed.data.text || "";
          assistant.body.textContent = answer;
          assistant.item.scrollIntoView({ block: "nearest", behavior: "smooth" });
        } else if (parsed.event === "done") {
          addSources(assistant.item, parsed.data.sources);
          if (parsed.data.searchNotice) showToast(parsed.data.searchNotice);
        } else if (parsed.event === "error") {
          throw new Error(parsed.data.message || "O agente não conseguiu responder.");
        }
      }
    }
    history.push({ role: "assistant", content: answer });
  } catch (error) {
    assistant.item.remove();
    history.pop();
    showToast(error.message);
  } finally {
    busy = false;
    sendButton.disabled = false;
    routeStatus.textContent = "Seleção automática de agente";
    promptInput.focus();
  }
}
loginForm.addEventListener("submit", async event => {
  event.preventDefault();
  loginError.hidden = true;
  const password = new FormData(loginForm).get("password");
  try {
    await api("/api/login", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ password }) });
    loginForm.reset();
    setLoggedIn(true);
    promptInput.focus();
  } catch (error) {
    loginError.textContent = error.message;
    loginError.hidden = false;
  }
});
chatForm.addEventListener("submit", event => { event.preventDefault(); void streamChat(); });
promptInput.addEventListener("input", () => {
  promptInput.style.height = "auto";
  promptInput.style.height = Math.min(promptInput.scrollHeight, 180) + "px";
});
promptInput.addEventListener("keydown", event => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    chatForm.requestSubmit();
  }
});
document.querySelector("#logout-button").addEventListener("click", async () => {
  try { await api("/api/logout", { method: "POST" }); } catch {}
  history.length = 0;
  messagesView.replaceChildren();
  welcome.hidden = false;
  setLoggedIn(false);
});
document.querySelectorAll("[data-prompt]").forEach(button => button.addEventListener("click", () => {
  promptInput.value = button.dataset.prompt;
  promptInput.focus();
  promptInput.dispatchEvent(new Event("input"));
}));
(async () => {
  try {
    const session = await (await api("/api/session")).json();
    setLoggedIn(Boolean(session.authenticated));
    if (session.authenticated) promptInput.focus();
  } catch {
    setLoggedIn(false);
  }
})();
