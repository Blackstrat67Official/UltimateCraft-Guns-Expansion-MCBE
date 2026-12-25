// UltimateCraft: Guns Expansion - the Field Manual. The pages are in scripts/pages.js, the window is drawn by ui/server_form.json
import { world, system } from "@minecraft/server";
import { ActionFormData, FormCancelationReason } from "@minecraft/server-ui";
import { CHAPTERS } from "./pages.js";
import { masteryLines } from "./mastery.js";
import { openSettings } from "./settings.js";

const TITLE = "§u§c§g§e§5", SELECTED = "§0§1", GRID = 20, LIST = 8;
const PLACE = { home: 0, prev: 1, next: 2, cell: 3, chapter: 23, title: 38, number: 39, cover: 40, intro: 41, picture: 42, square: 43, name: 44, text: 45, statNames: 46, statValues: 47, listTitle: 48, item: 49, moreTitle: 57, more: 58, long: 66, longName: 67, settings: 68, total: 69 };
const INTRO = "Every weapon, attachment, grenade, medicine and piece of gear of the Guns Expansion: what it does, how good it is and how to make it.\n\nPick a chapter on the right. Tap a part or an attachment on a page to jump to its own page.";
const open = new Set(), last = new Map(); // where each player left the book
export const isManual = (id) => id === "field_manual";
const bar = (v) => { const n = Math.max(1, Math.min(22, Math.round(v * 22))); return `§4${"|".repeat(n)}§8${".".repeat(22 - n)}`; };
const pages = (c) => Math.ceil(CHAPTERS[c].entries.length / GRID);

function build(p, view) {
  const slots = Array.from({ length: PLACE.total }, () => ["", undefined]), chapter = CHAPTERS[view.chapter];
  if (!chapter) {
    slots[PLACE.cover] = ["Field Manual"]; slots[PLACE.intro] = [INTRO]; slots[PLACE.settings] = ["Settings"]; CHAPTERS.forEach((c, i) => { slots[PLACE.chapter + i] = [c.name, c.icon]; });
  } else {
    const first = view.page * GRID;
    /** @type {any} */
    const entry = chapter.entries[view.entry];
    slots[PLACE.home] = ["Contents"]; slots[PLACE.prev] = ["<"]; slots[PLACE.next] = [">"]; slots[PLACE.title] = [chapter.name]; slots[PLACE.number] = [pages(view.chapter) > 1 ? `${view.page + 1}/${pages(view.chapter)}` : entry.long ? "" : masteryLines(p, entry.icon.split("/").pop())];
    chapter.entries.slice(first, first + GRID).forEach((e, i) => { slots[PLACE.cell + i] = [e.name + (first + i === view.entry ? SELECTED : ""), e.icon]; });
    if (entry.long) { slots[PLACE.longName] = [entry.name]; slots[PLACE.long] = [entry.long]; }
    else {
      slots[PLACE.name] = [entry.name]; slots[entry.picture ? PLACE.picture : PLACE.square] = [entry.name, entry.picture ?? entry.icon]; slots[PLACE.text] = [entry.text];
      if (entry.stats) { slots[PLACE.statNames] = [entry.stats.map((s) => s[0]).join("\n")]; slots[PLACE.statValues] = [entry.stats.map((s) => bar(s[1])).join("\n")]; }
      if (entry.list) { slots[PLACE.listTitle] = [view.note ?? entry.list[0]]; entry.list[1].forEach(([, n, icon], i) => { slots[PLACE.item + i] = [n > 1 ? `${n}` : " ", icon]; }); }
      if (entry.more) { slots[PLACE.moreTitle] = [view.moreNote ?? entry.more[0]]; entry.more[1].forEach(([, n, icon], i) => { slots[PLACE.more + i] = [n > 1 ? `${n}` : " ", icon]; }); }
    }
  }
  const form = new ActionFormData().title(TITLE).body(chapter ? `${chapter.name}: ${chapter.entries[view.entry].name}` : "Field Manual");
  for (const [label, icon] of slots) form.button(label, icon);
  return form;
}
const show = (view, chapter, entry = 0) => { view.chapter = chapter; view.entry = entry; view.page = Math.floor(entry / GRID); };
/** opens the page with this name, if there is one */
function jump(view, name) {
  for (const [c, chapter] of CHAPTERS.entries()) { const e = chapter.entries.findIndex((x) => x.name === name); if (e >= 0 && !(c === view.chapter && e === view.entry)) { show(view, c, e); return true; } } return false;
}
function press(view, n) {
  delete view.note; delete view.moreNote; const chapter = CHAPTERS[view.chapter];
  if (!chapter) { if (CHAPTERS[n - PLACE.chapter]) show(view, n - PLACE.chapter); return; }
  if (n === PLACE.home) { view.chapter = -1; return; }
  if (n === PLACE.prev || n === PLACE.next) { // through the pages of the chapter, then to the chapter before or after
    const step = n === PLACE.next ? 1 : -1, page = view.page + step; if (page >= 0 && page < pages(view.chapter)) { view.page = page; view.entry = page * GRID; return; }
    const c = (view.chapter + step + CHAPTERS.length) % CHAPTERS.length; show(view, c, step > 0 ? 0 : (pages(c) - 1) * GRID); return;
  }
  const i = n - PLACE.cell; if (i >= 0 && i < GRID) { if (chapter.entries[view.page * GRID + i]) view.entry = view.page * GRID + i; return; }
  const entry = chapter.entries[view.entry];
  for (const [place, list, note] of [[PLACE.item, entry.list, "note"], [PLACE.more, entry.more, "moreNote"]]) {
    const it = n >= place && n < place + LIST ? list?.[1][n - place] : undefined; if (it && !jump(view, it[0])) view[note] = `${it[1]} x ${it[0]}`;
  }
}
const pause = (ticks) => new Promise((done) => system.runTimeout(() => done(undefined), ticks));
export async function openManual(p) {
  if (open.has(p.id)) return; open.add(p.id); const view = last.get(p.id) ?? { chapter: -1, page: 0, entry: 0 }; last.set(p.id, view);
  try {
    p.playSound("arsenale.pagina", { volume: .8 });
    for (let busy = 0; p.isValid;) {
      const answer = await build(p, view).show(p); if (!p.isValid) return;
      if (answer.canceled) { if (answer.cancelationReason !== FormCancelationReason.UserBusy || ++busy > 20) return; await pause(4); continue; }
      busy = 0; if (view.chapter < 0 && answer.selection === PLACE.settings) { await openSettings(p); await pause(2); continue; }
      const before = `${view.chapter}/${view.page}`; press(view, answer.selection ?? -1); if (`${view.chapter}/${view.page}` !== before) p.playSound("arsenale.pagina", { volume: .8 });
    }
  } catch (e) { if (p.isValid) console.warn(`[UltimateCraft Guns] manual: ${e}`); } finally { open.delete(p.id); }
}
world.beforeEvents.playerLeave.subscribe(({ player }) => { open.delete(player.id); last.delete(player.id); });
