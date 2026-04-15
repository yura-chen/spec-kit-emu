const compactMode = document.getElementById("compact-mode");
const detailsMode = document.getElementById("details-mode");
const stateJson = document.getElementById("state-json");

const lampA = document.getElementById("lamp-a");
const lampB = document.getElementById("lamp-b");

const wsUrl = `${location.protocol === "https:" ? "wss" : "ws"}://${location.host}/ws`;
let ws;

function setMode(mode) {
  if (mode === "compact") {
    compactMode.classList.add("mode-active");
    detailsMode.classList.remove("mode-active");
  } else {
    compactMode.classList.remove("mode-active");
    detailsMode.classList.add("mode-active");
  }
}

function switchTab(tabName) {
  document.querySelectorAll(".tab").forEach((tab) => {
    tab.classList.toggle("tab-active", tab.dataset.tab === tabName);
  });
  document.querySelectorAll(".tab-panel").forEach((panel) => {
    panel.classList.toggle("tab-panel-active", panel.id === `tab-${tabName}`);
  });
}

function rgbToCss(rgb) {
  return `rgb(${rgb.r}, ${rgb.g}, ${rgb.b})`;
}

function updateLampUi(state) {
  lampA.style.background = `radial-gradient(circle, ${rgbToCss(state.channels.A.rgb)}, #222)`;
  lampB.style.background = `radial-gradient(circle, ${rgbToCss(state.channels.B.rgb)}, #222)`;
}

async function fetchState() {
  const response = await fetch("/api/state");
  const data = await response.json();
  stateJson.textContent = JSON.stringify(data, null, 2);
  updateLampUi(data);
}

async function loadSettings() {
  const response = await fetch("/api/settings");
  const settings = await response.json();
  document.getElementById("runtime-mode").value = settings.runtime_mode;
  document.getElementById("serial-port").value = settings.serial.port;
  document.getElementById("serial-baud").value = settings.serial.baud_rate;
  document.getElementById("ws-source").value = settings.ws_source;
  document.getElementById("external-url").value = settings.external_ws_url || "";
  document.getElementById("x-client-id").value = settings.x_client_id || "ms-lamp-service";
  document.getElementById("x-client-type").value = settings.x_client_type || "";
}

async function saveSettings() {
  const payload = {
    settings: {
      runtime_mode: document.getElementById("runtime-mode").value,
      serial: {
        port: document.getElementById("serial-port").value,
        baud_rate: Number(document.getElementById("serial-baud").value || "115200"),
        parity: "none",
        stop_bits: "1",
        data_bits: "8",
      },
      ws_source: document.getElementById("ws-source").value,
      external_ws_url: document.getElementById("external-url").value || null,
      x_client_id: document.getElementById("x-client-id").value || "ms-lamp-service",
      x_client_type: document.getElementById("x-client-type").value || "desktop-emulator",
      ui: { default_mode: "compact", always_on_top: true },
    },
  };
  await fetch("/api/settings", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

function ensureWs() {
  if (ws && ws.readyState === WebSocket.OPEN) return;
  ws = new WebSocket(wsUrl);
  ws.onmessage = async () => fetchState();
}

function sendWs(action, payload, channel) {
  ensureWs();
  ws.addEventListener(
    "open",
    () => ws.send(JSON.stringify({ request_id: crypto.randomUUID(), action, payload, channel })),
    { once: true },
  );
  if (ws.readyState === WebSocket.OPEN) {
    ws.send(JSON.stringify({ request_id: crypto.randomUUID(), action, payload, channel }));
  }
}

document.getElementById("open-details").addEventListener("click", () => setMode("details"));
document.getElementById("back-compact").addEventListener("click", () => setMode("compact"));

document.querySelectorAll(".tab").forEach((tab) => {
  tab.addEventListener("click", () => switchTab(tab.dataset.tab));
});

document.getElementById("send-color").addEventListener("click", () => {
  const channel = document.getElementById("control-channel").value;
  const hex = document.getElementById("color-input").value.replace("#", "");
  const rgb = {
    r: parseInt(hex.slice(0, 2), 16),
    g: parseInt(hex.slice(2, 4), 16),
    b: parseInt(hex.slice(4, 6), 16),
  };
  sendWs("set_color", { rgb, brightness: 100 }, channel);
});

document.getElementById("send-raw").addEventListener("click", () => {
  const raw = document.getElementById("raw-command").value;
  sendWs("command", { raw }, "A");
});

document.getElementById("save-settings").addEventListener("click", saveSettings);

lampA.addEventListener("click", () => sendWs("set_state", { power: true }, "A"));
lampB.addEventListener("click", () => sendWs("set_state", { power: true }, "B"));

setMode("compact");
switchTab("control");
loadSettings().then(fetchState);
setInterval(fetchState, 1000);
