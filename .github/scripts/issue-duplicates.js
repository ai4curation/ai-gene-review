// Ported from DisMech, without its label and three-day auto-closure.
// The model supplies candidates; only this deterministic code writes to GitHub.
const { createHash } = require('node:crypto');

const MARKER = '<!-- aigr-duplicate:v1 -->';

function fingerprint(issue) {
  return createHash('sha256').update(JSON.stringify([issue.title, issue.body])).digest('hex');
}

function isHuman(user) {
  // Missing/deleted identities count as human, so that uncertainty stops a notice.
  return user?.type !== 'Bot' && !user?.login?.endsWith('[bot]');
}

function lastHumanComment(comments) {
  return Math.max(0, ...comments.filter(comment => isHuman(comment.user)).map(comment => comment.id));
}

function isNotice(comment) {
  return comment.user?.login === 'github-actions[bot]' && Boolean(comment.body?.includes(MARKER));
}

async function commentsFor(github, repo, number) {
  return github.paginate(github.rest.issues.listComments, {
    ...repo, issue_number: number, per_page: 100,
  });
}

async function getIssue(github, repo, number) {
  return (await github.rest.issues.get({ ...repo, issue_number: number })).data;
}

async function prepareSearch(github, repo, value) {
  if (!/^[1-9][0-9]*$/.test(String(value)) || !Number.isSafeInteger(Number(value))) {
    throw new Error('Issue number must be a positive integer');
  }
  const issue = await getIssue(github, repo, Number(value));
  if (issue.state !== 'open' || issue.pull_request || issue.locked) return null;
  const comments = await commentsFor(github, repo, issue.number);
  if (comments.some(isNotice)) return null;
  return { number: issue.number, fingerprint: fingerprint(issue), lastHumanComment: lastHumanComment(comments) };
}

function validateCandidates(result, number) {
  if (!Number.isSafeInteger(number) || number < 1 || !Array.isArray(result?.duplicates) ||
      result.duplicates.length > 3) throw new Error('Invalid duplicate results');
  const seen = new Set();
  const valid = [];
  for (const item of result.duplicates) {
    if (!Number.isSafeInteger(item?.number) || item.number < 1 || item.number >= number ||
        seen.has(item.number) || typeof item.reason !== 'string' ||
        !item.reason.trim() || item.reason.length > 1000) {
      // Plausible model mistakes should not discard other usable matches.
      continue;
    }
    seen.add(item.number);
    valid.push(item);
  }
  return valid.sort((a, b) => a.number - b.number);
}

function plainReason(reason) {
  // Keep model text in a single paragraph, without HTML, mentions, or anything
  // GitHub would turn into a cross-reference on an upstream tracker's issue.
  return reason.replace(/\s+/g, ' ').trim()
    .replace(/https?:\/\/\S+/gi, '(link removed)').replace(/[@#]/g, '$&\u200b')
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

async function proposeDuplicates(github, repo, { number, fingerprint: original, lastHumanComment: lastHuman, result }) {
  const candidates = validateCandidates(result, number);
  if (!candidates.length) return false;
  if (!Number.isSafeInteger(lastHuman) || lastHuman < 0) throw new Error('Missing discussion snapshot');
  const issue = await getIssue(github, repo, number);
  if (issue.state !== 'open' || issue.pull_request || issue.locked ||
      fingerprint(issue) !== original) return false;
  const valid = [];
  for (const item of candidates) {
    const target = await getIssue(github, repo, item.number);
    if (target.state === 'open' && !target.pull_request) valid.push(item);
  }
  if (!valid.length) return false;
  // A rerun must not post twice, and new human context makes the search stale.
  const comments = await commentsFor(github, repo, number);
  if (comments.some(isNotice) || lastHumanComment(comments) !== lastHuman) return false;
  const body = [
    `This appears to duplicate work already tracked in #${valid[0].number}.`,
    '',
    ...valid.map(item => `- #${item.number}: ${plainReason(item.reason)}`),
    '',
    'Nothing is closed automatically. If this is a duplicate, please close it; otherwise ignore this notice.',
    '',
    MARKER,
  ].join('\n');
  await github.rest.issues.createComment({ ...repo, issue_number: number, body });
  return true;
}

module.exports = { fingerprint, prepareSearch, proposeDuplicates };
