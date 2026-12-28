# CLAUDE.md

Working notes for AI coding sessions on STEM Bridge AI. For what the
project is, see `README.md`; for version history, `CHANGELOG.md`; for
how student data is handled, `PRIVACY.md`.

## Architecture

- **Single file, no backend build.** `index.html` is the whole app (HTML,
  CSS, JS). No build step, bundler, npm, or framework: keep it that way.
- **Default AI access goes through the teacher's own Apps Script proxy**
  (`LOG_ENDPOINT`, script at `google-apps-script/Code.gs`), which holds the
  school's AI key and calls the provider the school chose (see below), returning Gemini's response shape
  plus one added field, `_stemModel` (the model that answered). With "Use our own AI key" in Settings the browser calls
  Anthropic or "Other provider" (an OpenAI-style address and model the visitor types; checked by
  `cleanProviderUrl`, the same rule as the school script, sent with `redirect: 'error'`) directly with the
  visitor's own key, kept only in `sessionStorage` (only the address and model name go to `localStorage`).
- **Children:** Google's Gemini API and Vertex AI terms forbid services likely used by under-18s (checked 2026-12-25), so
  the page offers no Gemini key and never recommends Gemini; `Code.gs` still runs it for older school setups, marked
  adults only. The default is Anthropic (`claude-haiku-5-5`). Every student check carries `STUDENT_SAFETY_RULE`; "Ask about your work" carries `STUDENT_SAFETY_BASE`
  (the same rules without the `safety` flag, since its reply is plain text).
- **The school picks its AI provider** in the Sheet setup form (`setting_AI_PROVIDER`, list `AI_PROVIDERS` in
  `Code.gs`): Google Gemini (its own path with backup models), Anthropic Claude (Messages API, `x-api-key`,
  `anthropic-version` `ANTHROPIC_VERSION`), OpenAI, OpenRouter, Groq, Mistral (OpenAI-style, preset address and
  model), or `custom` (any OpenAI-style address). No provider is a default: with none chosen the script reports
  not set up. Older setups keep working (`aiChoice_`: a saved address counts as `custom`, a Gemini key alone as
  `gemini`). The key is in `setting_PROVIDER_KEY` (or `setting_GEMINI_API_KEY`), the model in `_MODEL`, the address
  in `_URL` only for `custom`. `cleanProviderUrl_` allows only https, a real host name, no IP, localhost,
  port, login or query, and calls never follow redirects. The reply is turned into Gemini's shape (plus
  `_stemModel`) so the page is unchanged; the provider's own error text is never passed on; the key is never
  echoed (the public info lists only `ai: {kind, host, model}`). The Privacy window names a custom provider.
- **Videos** live in `media/` and are served by the site itself: never embed YouTube or another video host (school
  networks block them and they bring trackers to children). The tour (`#tourOverlay`) sets its `src` only when opened;
  the tool loops (`DEMO_LOOPS`) sit in the empty feedback panel, play only while visible, and stay still under
  `prefers-reduced-motion`. Keep each file small (the set is about 11 MB).
- **Never put a real secret in `index.html`** or any committed file. The
  Dashboard PIN and the Gemini key live only in the deployed script; never
  ask for or guess them.
- Apps Script rejects CORS preflights, so POSTs to `LOG_ENDPOINT` use
  `Content-Type: text/plain;charset=utf-8` (the body is still JSON).
- **Student mode** (`stemBridgeStudentMode` in `localStorage`: '1' on, '0' turned off by a teacher): set by joining a class
  or confirming a `?s=` student link (and for a device already in a class). `isStudentView()` = on and not teacher-unlocked;
  `body.student-view` hides every `.adult-only` element (Settings, Teacher, About, Rate this tool, the adult feedback button,
  Photo Check's role switch). "For teachers" checks the school PIN (`?action=check`) and unlocks teacher mode for the tab
  (`sessionStorage`, the same key as Photo Check's teacher grading); only a teacher turns student mode off. A guest sees
  everything. Mark any new adult control `adult-only`.
- The proxy retries busy responses, enforces daily per-student and total
  limits, validates photo uploads before counting a request, and checks the
  Teacher PIN. Teacher mode in the page is a convenience screen, not strong
  security.

- **Spanish page:** one choice (`#feedbackLang` in the top bar) for the page and the AI's feedback. The page is written in
  English; `ES_PAGE` / `ES_PATTERNS` hold the Spanish for what students see, matched on the whole English text (or sentence
  by sentence) by `translateNode` and a MutationObserver. When you add or change a student-facing text, add or change its key
  there too, or it silently stays English. Adult areas are marked `data-ui-lang="en"`; a result keeps its own language
  (`data-ui-lang` on `#resWrap`, labels through `tx()`). Student, teacher and AI words are never translated (`PAGE_SKIP`).

- **Look ("lab notebook"):** colours, corners (`--r`) and the headline font (`--head`) are tokens in `:root` and
  `[data-theme="dark"]`; use them, not fixed values. Red (`--pen`) is only for the example sheet on the first screen, never
  for a student's own feedback. The font file and its licence are in `fonts/`: never link Google Fonts or another font host.
  `updateHero()` shows the headline only with no saved name and outside student mode.

- **Stemmy Crew** (`/* ── STEM CREW */` in the script; one helper is a Stemmy, not a "bot", in student-facing text): student-side helper drawn as inline SVG, four characters or a built one,
  choice in `stemBridgeBot` (`localStorage`, removed by "Not you?"). It is a program, not a friend: no feelings, no streaks,
  cheers only for checking a changed text. Hidden in teacher mode. Its texts need `ES_PAGE` keys.
- **Fix one thing** (`missionRule`, `missionFor`): the next step of a typed result is the student's mission. A checked revision of
  the same work (same student and task, fingerprint at least `REVISION`, text not identical) adds the old mission to the prompt as data
  and asks for `missionDone`; anything but true/false shows a plain new mission. No confetti while it is still open. Page
  memory only. Not for samples, photos or "Explain an idea".
- **Teach a Stemmy** (`TEACH_LEVELS`, `openTeachGame`): the student orders steps and Tek follows them literally. No AI, no
  storage, no logging, no points; the voice starts off. Every level text needs `ES_PAGE` keys. Shown in the K–1 view too.
- **Find the bug** (`BUG_ROUNDS`, `openBugGame`): hand-written puzzles opened from the crew bar. No AI, no storage, no logging,
  no points or streaks, and a round ends after three. Every puzzle text needs `ES_PAGE` keys.
- **Views by age:** `updateAgeView()` sets `view-k1` / `view-upper` on `<body>` from the grade in the form (not while a teacher
  grades photos); a result keeps `res-k1` / `res-upper`. Mark what K-1 should not see `not-k1`, and K-1-only parts `k1-only`.
  The K-1 result must keep "Check this yourself" and the AI note outside the folded part.

- **Start here and exit tickets:** the Teacher button (`openTeacher`) opens `#startOverlay` when no school is connected, so a new
  teacher never meets a PIN first. Exit tickets (`tickets`, `#ticketOverlay`) need no PIN because they show and save no student
  records: keep it so (no names, no scores, no logging; page memory only). Photos go 4 to a request, then one text request
  writes the plan. A photo the AI does not answer for exactly once is "unreadable", never guessed.

## Privacy rules

- Log only names, timestamps, tool, scores, the random device code (a
  pseudonymous hint, never an IP address or device details), and, for a student
  who joined a class, the class code and assignment id, plus the name of the AI model that answered. Never log student writing,
  code, test answers, or photos, and don't add raw-submission logging
  without an explicit, separate ask.
- Drafts (`stemBridgeDraft::<box>::<name>` in `localStorage`, Science Writing and Coding Helper boxes only) are the one
  place a student's text is stored, and only on their own device: never send or log them; they expire after 3 days and
  "Clear" or "Not you?" deletes them. Do not add drafts for photos, answer keys or chat.
- The progress panel keeps only numbers in the browser (scores and a hash fingerprint of the last
  text); never store or send the text itself for it.
- Photos, live-camera frames, and answer keys stay in the browser (page memory / the teacher's
  `localStorage`); never persist photos or send keys to a server or Sheet.
- Test results log only a percent in the score column; points and the test
  name go in the text "Detail" column (the Dashboard averages score columns).

## Feedback form

- Students have their own anonymous form (`student_feedback`): three face questions, an optional grade band and
  ready-made answers from a fixed list and one short optional wish in their own words, which the owner asked for (only when `?action=info` lists `student_feedback_text`;
  `cleanStudentWish_` removes emails, links and phone numbers), and an optional school name; never ask for a name or email
  (`cleanSchoolName_` drops emails, links, long numbers). It posts to
  `DEFAULT_LOG_ENDPOINT`, is shown only when `?action=info` lists `student_feedback`, and the device code is used
  only to rate-limit, never stored. Never send students to the adult form. A card at the bottom (`#feedbackNudge`)
  asks once after 2 minutes of the tab being visible and only after a real result; "Not now" or ignoring it waits 3 days; opening a form or
  sending feedback ends it; it waits while a window is open, a check is running or someone is typing.
- "Was this feedback helpful?" (`quick_rating`): one-click 👍/👎 under every real result (never the sample or an
  error), shown only when `?action=info` lists `quick_rating`. Posts only tool, 1/0 and page version to
  `DEFAULT_LOG_ENDPOINT` (QuickRatings tab); the device code only rate-limits. The feedback card waits for a real result.
- The "Rate this tool" form is for adults and collects no student information. Its fuller version
  (`feedback_v2`) asks name, role, organization, state, email and what they tried, all optional (name and
  organization needed only to be quoted by name, name and email only for a letter; sent as `v: 2` only when all
  are given), with optional permissions to quote with a name and to ask for a letter; show it only when the project script lists
  `feedback_v2`, and never describe its purpose in public text beyond "so the project can check that
  feedback is real". It
  posts to `DEFAULT_LOG_ENDPOINT` (the project's own script), never to a school's
  script. The page only shows the form when `?action=info` lists the `feedback`
  feature, and only says "Thank you" when the reply has `feedback: true`, so an
  older script (which would log a junk row for an unknown action) is never sent
  feedback. Ratings are stored as numbers in the Feedback tab; text columns are
  plain text. Real answers are evidence only if they are real: never invent or
  seed feedback.

## School connection and setup

- A school's PIN, AI key, name, and allowed domains are saved with the Sheet
  menu form into Script Properties (`setting_*` keys, read via `getSetting_`),
  which win over the constants in `Code.gs`. Never echo secrets back to the form
  or the page. A placeholder or empty PIN/key counts as not set: never accept the
  public example PIN.
- `TEMPLATE_COPY_URL` in the page is the owner's school template Sheet (`/copy` link). The template holds only
  `Code.gs`: never a PIN, key or other `setting_*` property, and no deployment of its own; paste each new `Code.gs`
  into it too.
- `doGet?action=info` is the public, secret-free reply about the school (version,
  school name, what is set up). The only other reply that needs no PIN or sign-in
  is the students' `class_info` (see Teacher accounts). Keep it that way.
- The page's `LOG_ENDPOINT` is a `let`: the shared demo by default, or a school's
  Web app address saved in `localStorage` after the user pasted it or confirmed a
  `?s=` link. Only addresses matching `SCRIPT_URL_RE` (script.google.com Web app
  `/exec`) are accepted, and a `?s=` link must be confirmed by the user before
  anything is saved or sent. `SCRIPT_VERSION` in `Code.gs` is the current
  version; `EXPECTED_SCRIPT_VERSION` in the page is the oldest one it still fully
  supports (raise it only when the page needs a newer school script).

## Teacher accounts

- Teacher sign-in is Google Identity Services: the page gets an ID token, sends it
  with each `t_*` request, and `Code.gs` verifies it with Google's `tokeninfo`
  (audience = `GOOGLE_CLIENT_ID`, verified email, not expired) before anything
  else. Never trust an email sent by the page. Whoever deployed the script
  (`Session.getEffectiveUser()`) is the administrator; others are added in the
  Teachers tab or by an optional `ALLOWED_TEACHER_DOMAINS` list.
- Each school runs its own script and Sheet ("school instance"); the project
  holds no shared database of children's data. Teachers, Classes and
  Assignments live in tabs of that Sheet, formatted as plain text. Every write
  checks ownership, sanitizes text, and respects the limits. Never store
  student work there.
- Google's sign-in script (`accounts.google.com/gsi/client`) loads only when a
  teacher opens the Teacher area. Students must never trigger it.
- `GOOGLE_CLIENT_ID` is public (not a secret) and empty by default, which keeps
  the feature off.
- Students join a class with its 4-character code (`class_info`, no sign-in). That
  reply holds only the class name and its open assignments: never a teacher's
  email or name. Wrong codes are rate-limited. The page asks only servers whose
  `?action=info` lists `classes`, and shows the class name for the student to
  confirm before saving anything. Teacher-written text (titles, instructions) is
  shown escaped and is not sent to the AI.

- **My class** (`openClassView`/`renderClassView`): one view for the PIN dashboard and the teacher area, counted in the
  browser from the log, no AI. Scores have no names in the Sheet: `scoresToLog` keeps them in `writingSkills` order and
  `skillsOf` names them only when the count fits, so never change that order. A reason to visit is never a grade; keep the
  note that AI scores are unchecked. The class list and name matches stay in `localStorage`.
  It opens with a "Tomorrow" sheet: the skill that is lowest and under 60 for most students, a warm-up and question
  from `TOMORROW_TIPS` (hand-written, keyed by `progressLabelEn` names: add one with every new skill), and a
  six-week chart (`skillWeeks`).

- **Plan from this** (`makePlan`, `plan`, in the same view): teacher-only AI drafts (warm-up, lesson plan, assignment). Send only
  the typed topic, grade and skill, never names, scores or student work; keep the "Written by AI" note; the draft stays in page
  memory and is never saved or logged. It is not student feedback, so the feedback contract does not apply to it.

- **A stack of tests** (`stack`, `runStack`, Photo Check teacher mode): `askTest` is the one request for a single test and for each
  test of a stack. Photos, answers and marks live in page memory only (never `localStorage`); names are not sent to the AI
  (`limitName` is "Test paper N"); saving goes one row at a time through `logUsage` (it resolves true only when the script
  answers `ok`). Keep the "Needs you" flags and the AI-draft note.

## School registration (optional)

- After a teacher connects a school the page may offer a small optional card; it posts
  `registerSchool` to `DEFAULT_LOG_ENDPOINT` (the project's own script), never a school's script,
  only when `?action=info` lists `register_school`. It appears only on a device where a teacher has
  connected a school, never to students. Never send or store keys, PINs, the school's Web app
  address, or any student data with it; a failure must never affect setup or the tools. Registrations
  are evidence of use only if they are real: never create or seed rows.

## Feedback contract

- The tool gives feedback, not solutions. Prompts for student-facing feedback
  (`FEEDBACK_CONTRACT`) tell the AI never to rewrite the student's work or
  supply a finished answer, and to return `checkYourself` (one or two things
  to verify in a textbook, notes, or with the teacher). Every student result
  shows the "Check this yourself" box and the "AI can make mistakes" note.
- Student-facing checks also carry `STUDENT_SAFETY_RULE` and return `safety` (`ok` or `adult`). On `adult`
  (`needsAdult`) show only the fixed `safetyNoteHtml` text, never the AI's words, and log nothing. Keep both in any new
  check of student work, and keep the `.ai-before` notice above each check button.
- Student-facing prompts also carry `plainLanguageRule(grade)` (short sentences, a new term explained in
  about five words; full for grades 2-8, lighter for 9-12, none for K-1); keep it in every new prompt.
- "Ask about your work" (`setupChat`/`sendChat`, on Science Writing, Coding Helper and Photo Check results, never on the sample): up to 5
  questions per result, sent with `kind: 'chat'` so the school script counts them apart from checks (`LIMIT_CHAT` 7,
  `LIMIT_CHAT_DEVICE` 35, `LIMIT_CHAT_SCHOOL` 300). The prompt keeps the feedback contract (explain, end with a guiding
  question, never write the work), stays on topic, asks for no personal information, and points a student in distress to a
  trusted adult. In Coding Helper it also follows the help level (`chatCodeRule`): no code at all by default (any code in the
  answer is removed by `cleanChatCode`), at most a short example on a different problem when the teacher allows examples.
  Nothing of the chat is saved or logged. Shown only when `?action=info` lists `chat`, or with one's own key.
- The Word file is built in the browser and never sent anywhere. The coding
  tool gives no corrected code by default: `codeHelpPlan()` allows an example or a fix only for
  an assignment whose teacher chose that help level (and never in "Explain an idea"). Code in a
  reply the level does not allow is dropped before it reaches the page. A fix that is allowed goes
  into the Word file only after the student has revealed it.

## Documentation rules

- `lesson.html` is a static teacher page (plan and two diagrams) beside the app, not part of it: keep it
  self-contained (no outside requests), accurate to what the tool really does, and free of any claim of
  results or outcomes. Update it when the tool's screens or messages change.

- Public docs must not contain statistics without a citation the owner has
  supplied, and must not state classroom-usage numbers, student counts, or
  learning outcomes without documentation. The project has not had a
  classroom pilot yet, and the docs say so.
- The only access figures in public docs are the ones from the Code.org and
  CSforALL *2025 State of AI + CS Education* report that the owner has verified
  (60% of high schools offer CS; 6.1% of students take it). Do not bring back
  "667,000 jobs", "26% / 8%", or "3x less likely".
- CHANGELOG dates are the git commit dates of the version bump; check `git log` before writing one. Never claim the tool was
  used, observed, tested, or piloted in any school or with students (it has not been); the owner teaching at a school is fine to mention,
  use there is not.
- The first public release is v0.3.0 (July 2026). Never add change-log entries
  for earlier versions, and never describe the project as "ongoing research"
  or the feedback as "expert-level"; the rubric is not validated yet.
- Public names of the tools: Science Writing, Coding Helper, Photo Check.
- Do not use the "48 states" teacher-shortage figure (removed from the About
  panel, README, and research.md); don't reintroduce it without a source the
  owner has verified.

## Workflow

- One feature = one branch (`claude/<short-topic>`) = one PR, squash-merged.
  Always branch from fresh `origin/main`, never from another feature branch.
  Open or merge a PR only when asked.
- **Versions:** raise the page version only when something a visitor sees or uses changes (new feature: the
  middle number; fix: the last number). Docs, tests and wording-only changes get a dated CHANGELOG entry
  "(no version change)". The version is written once, `APP_VERSION` in `index.html` (the footer and About fill
  from it); on a release also update README's badge and status line and the CHANGELOG. `SCRIPT_VERSION` in
  `Code.gs` changes only when `Code.gs` changes.
- Test changes in a headless browser (Playwright is installed; run with
  `NODE_PATH=/opt/node22/lib/node_modules node script.js`), not just a
  syntax check. Keep test scripts outside the repo.
- No `alert()` or `confirm()`: use `showFormHint(buttonId, msg, focusId)` for a note under the button and
  `await askConfirm(msg, okLabel, title)` for a yes/no. A field title is a `<label class="fl" for="…">`; a row of
  choice buttons is `role="group"` with `aria-labelledby` its title.
- Don't set `display` on a class that is also toggled with the `hidden`
  attribute without a `:not([hidden])` guard; author CSS overrides the
  browser's default `[hidden]` rule.
- Check third-party API behavior against the real endpoint (a fake key is
  enough for error shapes) rather than trusting memory.
- The sandbox network is allowlisted: the Anthropic and Gemini APIs are
  reachable, `*.github.io` and `script.google.com` are not, so live-site and
  live-script checks, and real handwriting accuracy, must be done by the owner.
