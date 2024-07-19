// Ops dashboard: poll /stats and /deadletter and render.
async function refresh() {
  const stats = await (await fetch("/stats")).json();
  for (const k of ["received", "synced", "failed"]) {
    document.getElementById(k).textContent = stats[k] ?? 0;
  }
  // synced leads
  const sync = await (await fetch("/synced")).json();
  const botByContact = Object.fromEntries((sync.bot_messages || []).map((m) => [m.contact_id, m.text]));
  const okBody = document.getElementById("ok");
  if (!(sync.contacts || []).length) {
    okBody.innerHTML = '<tr><td colspan="5" class="muted">No synced leads yet.</td></tr>';
  } else {
    okBody.innerHTML = sync.contacts.map((c) => `
      <tr>
        <td class="muted">${new Date(c.synced_at).toLocaleString()}</td>
        <td>${esc(c.name || "")}</td>
        <td>${esc(c.phone || "")}</td>
        <td>${(c.tags || []).map((t) => `<span class="tag">${esc(t)}</span>`).join("")}</td>
        <td class="muted">${esc(botByContact[c.id] || "")}</td>
      </tr>`).join("");
  }

  const dl = await (await fetch("/deadletter")).json();
  const body = document.getElementById("dl");
  if (!dl.length) { body.innerHTML = '<tr><td colspan="4" class="muted">No failures.</td></tr>'; return; }
  body.innerHTML = dl.map((r) => `
    <tr>
      <td class="muted">${new Date(r.ts).toLocaleString()}</td>
      <td>${esc(r.contact.name || "")}</td>
      <td>${esc(r.contact.phone || "")}</td>
      <td class="muted">${esc(r.error)}</td>
    </tr>`).join("");
}

function esc(s) { return String(s).replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c])); }

refresh();
setInterval(refresh, 4000);
