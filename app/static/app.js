const userSelect = document.querySelector("#user");
const list = document.querySelector("#releases");

const el = (tag, text, className) => {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
};
const day = (iso) =>
  new Date(`${iso}T00:00:00`).toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short" });
const rupees = (n) => `₹${n.toLocaleString("en-IN")}`;

function dependencyTable(dependencies) {
  const showCost = dependencies.some((d) => "cost_inr" in d);
  const table = el("table");
  const head = table.createTHead().insertRow();
  ["Team", "Needs", "Due", "Status", "Blocks release", ...(showCost ? ["Cost"] : [])].forEach((t) =>
    head.append(el("th", t)));
  const body = table.createTBody();
  for (const d of dependencies) {
    const row = body.insertRow();
    [d.team, d.title, day(d.due_date), d.status.replace("_", " "), d.blocking ? "Yes" : "No",
      ...(showCost ? [rupees(d.cost_inr)] : [])].forEach((t) => row.append(el("td", t)));
  }
  const wrap = el("div", undefined, "scroll");
  wrap.append(table);
  return wrap;
}

function releaseCard(release) {
  const card = el("section", undefined, "release");
  const head = el("div", undefined, "release-head");
  head.append(el("span", release.risk.level, `badge ${release.risk.level}`), el("h2", release.name));
  const budget = "budget_inr" in release ? ` · Budget ${rupees(release.budget_inr)}` : "";
  head.append(el("span", `${release.owner} · Target ${day(release.target_date)}${budget}`, "meta"));
  card.append(head);
  for (const reason of release.risk.reasons) {
    card.append(el("p", `${reason.title}: ${reason.message}`, "reason"));
  }
  card.append(dependencyTable(release.dependencies));
  return card;
}

async function load() {
  const response = await fetch("/api/releases", { headers: { "X-User": userSelect.value } });
  if (!response.ok) {
    list.replaceChildren(el("p", `Could not load releases (${response.status}).`));
    return;
  }
  list.replaceChildren(...(await response.json()).map(releaseCard));
}

async function start() {
  const [health, users] = await Promise.all(["/api/health", "/api/users"].map((u) => fetch(u).then((r) => r.json())));
  document.querySelector("#today").textContent = day(health.today);
  users.forEach((u) => userSelect.append(new Option(u.name, u.id)));
  userSelect.addEventListener("change", load);
  await load();
}

start();
