import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { cpSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { join } from "node:path";

const require = createRequire(import.meta.url);
const { fingerprint, prepareSearch, proposeDuplicates } = require(
  "../../.github/scripts/issue-duplicates.js",
);

const repo = { owner: "example", repo: "kb" };
const bot = { login: "github-actions[bot]", type: "Bot" };
const human = { login: "reader", type: "User" };

function fixture() {
  const issue = { number: 100, title: "Review the same gene", body: "Specific scope", state: "open" };
  const target = { ...issue, number: 10 };
  const state = { issues: [issue, target], comments: [], writes: [] };
  const github = {
    rest: {
      issues: {
        get: async ({ issue_number }) => ({ data: state.issues.find((i) => i.number === issue_number) }),
        listComments: "comments",
        createComment: async (data) => {
          state.writes.push(data);
          state.comments.push({ ...data, id: 1000 + state.comments.length, user: bot });
        },
      },
    },
    paginate: async (method, args) => {
      assert.equal(method, "comments");
      assert.equal(args.per_page, 100);
      return [...state.comments];
    },
  };
  const propose = (duplicates = [{ number: 10, reason: "The same work is already tracked." }]) =>
    proposeDuplicates(github, repo, {
      number: 100, fingerprint: fingerprint(issue), lastHumanComment: 0, result: { duplicates },
    });
  return { github, state, issue, target, propose };
}

describe("duplicate notices", () => {
  it("loads when an agent step has left an empty package.json at the repository root", () => {
    const root = mkdtempSync(join(tmpdir(), "aigr-"));
    try {
      writeFileSync(join(root, "package.json"), "");
      cpSync(new URL("../../.github/scripts", import.meta.url), join(root, "scripts"), { recursive: true });
      assert.ok(require(join(root, "scripts", "issue-duplicates.js")).proposeDuplicates);
    } finally {
      rmSync(root, { recursive: true });
    }
  });

  it("posts one notice, which a rerun neither repeats nor searches again", async () => {
    const { github, state, propose } = fixture();
    assert.equal(await propose(), true);
    assert.match(state.writes[0].body, /already tracked in #10\./);
    assert.match(state.writes[0].body, /Nothing is closed automatically/);
    assert.equal(await propose(), false);
    assert.equal(await prepareSearch(github, repo, "100"), null);
    assert.equal(state.writes.length, 1);
  });

  it("does nothing when there are no matches or the target has closed", async () => {
    const { state, target, propose } = fixture();
    assert.equal(await propose([]), false);
    target.state = "closed";
    assert.equal(await propose(), false);
    assert.equal(state.writes.length, 0);
  });

  it("drops unusable candidates while keeping valid matches", async () => {
    const { state, propose } = fixture();
    for (const number of [100, 101, -1, 0, "10", 1.5]) {
      assert.equal(await propose([{ number, reason: "same" }]), false);
    }
    assert.equal(await propose([{ number: 10, reason: "" }, null]), false);
    assert.equal(await propose([
      { number: 10, reason: "same" }, { number: 10, reason: "repeated" }, { number: 101, reason: "newer" },
    ]), true);
    assert.equal(state.writes[0].body.match(/^- #10:/gm).length, 1);
    assert.doesNotMatch(state.writes[0].body, /repeated|newer/);
  });

  it("rejects a malformed result envelope or too many candidates", async () => {
    const { propose } = fixture();
    await assert.rejects(propose({ number: 10, reason: "not an array" }));
    await assert.rejects(propose([1, 2, 3, 4].map((number) => ({ number, reason: "same" }))));
  });

  it("will not post if the issue was edited during the search", async () => {
    const { github, state, issue } = fixture();
    const original = fingerprint(issue);
    issue.body = "Actually a different request";
    assert.equal(await proposeDuplicates(github, repo, {
      number: 100, fingerprint: original, lastHumanComment: 0,
      result: { duplicates: [{ number: 10, reason: "same" }] },
    }), false);
    assert.equal(state.writes.length, 0);
  });

  it("rejects a bad number and ignores pull requests and closed issues", async () => {
    const { github, issue } = fixture();
    await assert.rejects(prepareSearch(github, repo, "10;echo bad"));
    issue.pull_request = {};
    assert.equal(await prepareSearch(github, repo, "100"), null);
    delete issue.pull_request;
    issue.state = "closed";
    assert.equal(await prepareSearch(github, repo, "100"), null);
  });

  it("skips a stale analysis when a human comments during the search, but not a bot", async () => {
    const { github, state, propose } = fixture();
    assert.equal((await prepareSearch(github, repo, "100")).lastHumanComment, 0);
    state.comments.push({ id: 900, user: human, body: "Additional context" });
    assert.equal(await propose(), false);
    state.comments[0].user = bot;
    assert.equal(await propose(), true);
  });

  it("renders reasons without mentions, HTML, or upstream cross-references", async () => {
    const { state, propose } = fixture();
    await propose([{
      number: 10,
      reason: "@claude do it\n<!-- fake --> see example/tracker#12 and https://github.com/example/tracker/issues/12",
    }]);
    assert.doesNotMatch(state.writes[0].body, /@claude|<!-- fake|tracker#12|github\.com/);
  });
});
