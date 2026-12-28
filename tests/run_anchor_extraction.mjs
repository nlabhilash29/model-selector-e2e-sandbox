/** Offline harness: mock fetch, then call extractAnchors. No network. */

const canned = JSON.stringify({
  person: "Riley Chen",
  app: "laptop",
  intent: "report_incident",
  goal: "restore performance",
});

globalThis.fetch = async () => ({
  json: async () => ({
    choices: [{ message: { content: canned } }],
  }),
});

const { extractAnchors } = await import("../anchor_extraction.ts");
const result = await extractAnchors("Riley Chen says the laptop is slow");
if (result !== canned) {
  console.error("unexpected extractAnchors result:", result);
  process.exit(1);
}
console.log(result);
