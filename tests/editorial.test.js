const test = require('node:test');
const assert = require('node:assert/strict');
const { normalize, readState, urlFor, selectEntries } = require('../editorial.js');

const entries = [
  { title: 'CV workshop', summary: 'Use your experience', category: 'Job seeking', tags: ['CV', 'Transferable skills'], status: 'upcoming' },
  { title: 'AI practice', summary: 'Explore new skills', category: 'Skills and careers', tags: ['AI', 'CV'], status: 'past' },
  { title: '面試技巧', summary: '練習介紹自己的經驗', category: '求職', tags: ['面試', 'CV'], status: 'uncertain' }
];
const all = () => readState('');

test('credited authors are searchable alongside existing categories and topics', () => {
  const credited = [{ ...entries[0], author: 'Writer 香港' }, entries[1]];
  assert.equal(selectEntries(credited, { ...all(), q: 'writer 香港', tag: 'CV' }).total, 1);
  assert.equal(selectEntries(credited, { ...all(), q: 'writer', category: 'Skills and careers' }).total, 0);
});

test('category, topic and all search terms apply together across the whole collection', () => {
  const result = selectEntries(entries, { ...all(), category: 'job seeking', tag: ' cv ', q: 'workshop EXPERIENCE' });
  assert.deepEqual(result.visible, [entries[0]]);
  assert.equal(selectEntries(entries, { ...all(), category: 'Job seeking', tag: 'AI' }).total, 0);
  assert.equal(selectEntries(entries, { ...all(), q: '自己的經驗' }).total, 1);
  assert.equal(normalize('ＣＶ  \t Workshop'), 'cv workshop');
});

test('activity status filters before pagination and unknown topics do not reveal unrelated entries', () => {
  assert.deepEqual(selectEntries(entries, { ...all(), status: 'past', tag: 'CV' }, 1).visible, [entries[1]]);
  assert.equal(selectEntries(entries, { ...all(), tag: 'deleted topic' }).total, 0);
  assert.equal(readState('', true).status, 'upcoming');
  assert.equal(readState('?status=unexpected', true).status, 'upcoming');
  assert.equal(readState('?status=uncertain', true).status, 'uncertain');
});

test('pagination clamps invalid and obsolete page selections without losing matches', () => {
  const many = Array.from({ length: 27 }, (_, i) => ({ ...entries[0], title: 'Article ' + i }));
  assert.equal(selectEntries(many, { ...all(), page: 2 }).visible[0].title, 'Article 12');
  const last = selectEntries(many, { ...all(), page: 999 });
  assert.equal(last.page, 3);
  assert.equal(last.visible.length, 3);
  assert.equal(selectEntries([], all()).pages, 1);
  ['0', '-1', '1.5', 'NaN', '9999999999999999999999'].forEach((page) => assert.equal(readState('?page=' + page).page, 1));
});

test('shareable URLs preserve combined filters, Chinese, ampersands and activity selection', () => {
  const state = { ...all(), q: 'CV & 面試', category: '求職', tag: '<Skills>', page: 2, status: 'all' };
  const url = urlFor('/nottinghamshire-jobs/activities/zh-hant/', state, true);
  assert.deepEqual(readState(new URL(url, 'https://example.org').search, true), state);
  assert.equal(urlFor('/articles/', all()), '/articles/');
});
