# Changelog — STEM Bridge AI

All notable changes are documented here. Dates are the dates of the commits in this repository's git history.

**2025: idea and planning (no code released, no classroom use).** Ideas and planning for the tool began in 2025. No code was released and nothing was used in any school that year. The first public release is 0.3.0 (2026-07-18). The tool has not been used or tested with students at any school, and there has been no classroom pilot; it has been tested only by its developer.

---

## [0.48.0] — 2026-12-28 — Claude for students

- **The AI for students is now Anthropic Claude** (`claude-haiku-5-5`): Google's Gemini API terms do not allow services that people under 18 are likely to use. The school script (0.28.0) lists Claude first; Gemini stays for older setups, marked adults only.
- The "Use our own AI key" option no longer offers Gemini. An own Claude key now works with Photo Check.
- "Ask about your work" questions now carry the same child safety rules as the checks.
- Not yet tested with a real key or with children.

---

## [0.47.0] — 2026-12-28 — Feedback next to the name

- Beside the greeting on the first screen, the Stemmy Crew now asks visitors what they think, with one button for students (the anonymous three-face form) and one for teachers and parents (the adult form, which has a box for ideas). The adult button is hidden in student mode, and the invitation is hidden in teacher mode.
- Sunny, Tek, Eddie and Mimi go round in a circle beside the invitation, and the one in front waves. With the device's "reduce motion" setting, they stand still.
- Fixed: in the student form each face was drawn inside a second box.
- Spanish for the new texts has not been checked by a native speaker.
- The student form can also take a grade band, ready-made answers to tap (such as "It was fun") and a short wish in the student's own words ("What would you like to see here?", up to 200 characters). No name or email is asked for. The script removes emails, links and phone numbers from the wish; it cannot recognize names or addresses. These appear only once the project's script is updated to 0.28.0.
- School script 0.28.0: saves the new answers in the StudentFeedback tab. The same script carries the setup-form changes prepared for Claude (Claude listed first with `claude-haiku-5-5`, Gemini last and marked for adults only), so it needs pasting only once.

---

## [0.46.1] — 2026-12-28 — Stemmy Crew

- The helpers are now called Stemmies, and the group is the Stemmy Crew. Sunny, Tek, Eddie and Mimi keep their names.
- The helper's greeting now encourages the student instead of repeating that it can make mistakes.
- The notice above each check button no longer says "It can be wrong". It still says that a computer program writes the feedback and asks students not to type names, addresses or phone numbers. The note under each result still says AI can make mistakes.
- Spanish for the new texts has not been checked by a native speaker.

---

## [0.46.0] — 2026-12-28 — Safety for Young Students

- **An AI notice before every check.** Above the buttons in Science Writing, Coding Helper and Photo Check, the page says that a computer program writes the feedback, not a person, and asks students not to put names, addresses or phone numbers in their work.
- **Safety rules sent to the AI** with each check of student work: keep it suitable for children, never pose as a person, do not ask for or repeat personal information, give no links, and add no steps to a risky experiment.
- **A message to talk to an adult.** If the AI marks a student's work as a sign that someone may be hurt, unsafe or very upset, the page shows a fixed message instead of the result. No scores are shown and nothing is logged. A reply that does not answer the safety question is not shown; the student is asked to try again. A teacher checking a photo is asked to read the page.
- The AI can miss such signs or mark ordinary work by mistake, and no one is notified. This has been tested only with simulated AI replies.
- The teacher lesson page explains what to do when a student sees this message.
- Spanish for the new student texts has not been checked by a native speaker.
- No change to the school script.

---

## 2026-12-25 — Documentation matches the app (no version change)

- `research.md` now says Coding Helper covers 8 languages, not 6, and a repeated word in a study title is gone.
- The README file list includes `lesson.html`, `media/` and `fonts/`, no longer calls the school script a Gemini-only proxy, and no longer calls Coding Helper's languages text-based only.

---

## [0.45.0] — 2026-12-25 — Teach the Bot

- **A second short game.** "Teach the bot" under the STEM Crew: the student puts steps in order and Tek follows them exactly, so a missing step goes wrong in a funny way. Two levels (a sandwich, a seed).
- An optional voice (the device's own, off until tapped) reads what Tek says. It is also shown in the K–1 view.
- Written into the page: no AI, nothing saved or sent. Not shown in the teacher area. Not yet tried with children.

## [0.44.0] — 2026-12-25 — Fix One Thing

- **The next step is now a mission.** In Science Writing and Coding Helper (not "Explain an idea") the card reads "Your mission: fix one thing".
- When a changed version of the same work is checked, the AI is also asked whether the mission was done. If it was, the card says "Mission done!" and the helper celebrates; if not, the mission stays open with a simpler hint, and there is no confetti.
- The mission is kept in page memory only and "Not you?" clears it. Nothing new is saved or logged.
- Tested with invented AI replies. How well the real AI judges a mission has not been checked.

## [0.43.0] — 2026-12-24 — Find the Bug

- **A short game.** "Play Find the bug" under the STEM Crew: three puzzles (code, a science note or a list of steps). The student taps the broken line, then picks the fix.
- The puzzles are written into the page: no AI, no scores, nothing saved or sent. A wrong tap costs nothing and a round ends after three. It is not shown in the K–1 view or the teacher area.
- The puzzles have not been tried with children.
- Fixed: the "Build your own bot" window opened in the top-left corner; it is now in the middle of the screen.
- No change to the school script.

## [0.42.1] — 2026-12-24 — Cheer Only for the Same Work

- The helper could celebrate "checked again" for a different assignment, or for the next student on the same device. It now does so only for the same student and kind of task, and "Not you?" clears it.
- No change to the school script.

## [0.42.0] — 2026-12-24 — STEM Crew

- **A helper for students.** Four characters, Sunny, Tek, Eddie and Mimi, or one the student builds (shape, colour, extra). The helper sits above the work box, watches the typing, takes the place of the spinner while the AI works and stands above the feedback.
- It cheers when a student changes their text and checks it again, not for a score.
- The helper says it is a computer program that can make mistakes. It is not shown in the teacher area. The choice is kept only on the device and "Not you?" removes it. Nothing about it is sent or logged.
- Animations stop when the device asks for reduced motion. No change to the school script.

## [0.41.1] — 2026-12-24 — Copy This Plan

- "Copy this plan" copied nothing when no skill stood out as weak and no class list was saved. It now copies what the sheet says.
- No change to the school script.

## [0.41.0] — 2026-12-24 — Tomorrow at a Glance

- **"My class" opens with tomorrow.** A headline names the skill to work on, then three steps: a 5-minute warm-up with a sentence for the board, up to three students to sit with (why, and a question to ask), and who has not started.
- The warm-ups and questions are written into the page, one for each skill. They are not from the AI, appear at once and send nothing. "Write a fuller warm-up" opens "Plan from this" with the skill filled in.
- "Copy this plan" copies the steps as text, with the students' names, to the teacher's clipboard.
- **Week by week.** A chart shows, for six weeks, how many of the students checked that week were at "Growing" or higher on that skill.
- The warm-ups have not been tried with a class, and the scores behind them have not been checked against teachers' scores.
- No change to the school script.

## [0.40.0] — 2026-12-23 — Teachers, Start Here

- **A way in for a new teacher, with no PIN.** "I'm a teacher: show me how it helps" on the first screen, and the Teacher button when no school is connected, open a short "Start here" window. Before, the Teacher button asked for a PIN that a new teacher does not have. The dashboard is one click away under "I have a PIN".
- **Exit tickets (prototype).** A teacher types one question and photographs up to 32 short answers on paper. The page shows the idea the class is missing, a 5-minute reteach with a check question, and three groups: teach it again, one hint away, ready to move on. There are no scores, and the teacher can move any ticket to another group.
- An invented example class opens without photos and without the AI.
- "My class" has an Exit tickets button too, so a teacher who signed in with a PIN can reach it. Closing the tickets returns to "My class".
- No names are asked for. Photos go to the AI to be read; nothing is logged or saved, and the page forgets the tickets when it is closed. On the shared demo the page asks teachers not to use real student work.
- The AI's reading and grouping have not been checked on real student handwriting.
- No change to the school script.

## [0.39.0] — 2026-12-23 — A Stack of Tests

- **Photo Check, Teacher mode: mark a class's paper tests in one go.** Choose the answer key and 1 to 3 pages for each test, photograph the stack in order, and the AI marks up to 40 tests one after another. The check can be stopped and continued, and a test that fails does not stop the rest.
- A table shows each score and which tests need the teacher's look. Any test can be opened to see its photos and correct points before saving.
- **The questions the class missed most** are listed, and can be sent to "Plan from this" as a topic.
- Save all results at once, or copy the table for a gradebook. Names are typed by the teacher, or filled in from the class list, and are not sent to the AI.
- Photos, answers and marks stay in the open page; only names, percents and points are saved.
- No change to the school script.

## [0.38.0] — 2026-12-23 — Plan From This

- **Drafts for the next lesson, under "My class".** A teacher types a topic and asks for a 5-minute warm-up, a 45-minute lesson plan or a follow-up assignment. The skill the class needs most and its usual grade are filled in and can be changed.
- The draft opens in a box to edit, then copy, print or save as Word. It is marked as written by AI, to be checked before class.
- Only the topic, grade and skill go to the AI: no names, scores or student work. The site does not keep the draft. Each one counts toward the daily limits.
- With the page set to Spanish, the draft is written in Spanish.
- No change to the school script.

## [0.37.0] — 2026-12-23 — My Class

- **The Teacher Dashboard opens with "My class":** who has checked their work, who checked again and, with a class list, who has not started. Choose the period, the work and the class code.
- **"Go to first"** names up to five students with the reason, for example a skill that has not gone up after several checks. **"What the class needs"** counts each student's lowest skill.
- It is counted in the teacher's browser from the names, times and scores already in the Sheet. No AI is used and nothing new is recorded. The class list and matched names stay in that browser.
- A student who types only a first name is now matched to a full name on the class list when only one student has it.
- The scores of one check are now always recorded in the same order, so each number keeps its meaning.
- No change to the school script.

## 2026-12-22 — The lesson page in the new look (no version change)

- `lesson.html` now has the lab notebook look of the site, in light and dark. On a phone the two figures scroll sideways at a readable size instead of shrinking.
- Its text matches the site again: a student's first name is recorded in the school's Sheet with the scores, a teacher's assignment can allow more help with code than hints, and the three ideas appear after a name is typed.

## [0.36.0] — 2026-12-22 — The Lab Notebook Look

- **A first screen that says what this is.** A new visitor sees "One next step. Not the answer.", one sentence about the tool and a sheet with an invented example, then the name box. Once a name is saved, and on student devices, the page opens straight at the tools as before.
- **A new look for the whole page:** graph paper, navy ink, almost square corners and a new headline font, in light and dark. The tools keep their own colours, and the K–1 view keeps its soft corners.
- **For teachers, below the tools:** what the school's Sheet records and what it never records, what to do before using it with students, and where the project stands (no classroom pilot yet, scores not checked against teachers'). Hidden in student mode. English and Spanish.
- The headline font (Familjen Grotesk, SIL Open Font License) is served from this site's `fonts/` folder, so the page still contacts no other site for its design.
- **Privacy wording corrected.** The Privacy window, PRIVACY.md and Settings said a student's name is saved only in their browser. It is also recorded with the scores in the school's Sheet, and they now say so.
- The heading of the progress panel is darker and easier to read.

## [0.35.0] — 2026-12-22 — A Page for Each Age

- **K–1: picture cards and big buttons.** With Kindergarten–1st Grade chosen, Science Writing shows three cards ("What I saw", "What I think will happen", "Why it happened") instead of menus, a large microphone button (in browsers with voice input) and a large text box. The result shows the praise, the next step, a large Read Aloud button and the stars; the longer lists are folded under "More for a grown-up to read". Photo Check gets larger buttons too.
- **Grades 9–12: denser, with the criteria in view.** A taller text box, a "What the AI looks at" list with the five criteria (or the engineering notebook ones), and a more compact result. Scores are shown from the start, as before.
- **The grade is remembered** on the device and used in all three tools; **Not you?** forgets it.
- English and Spanish. Grades 2–8 and the teacher's photo grading look as before.

## [0.34.0] — 2026-12-22 — See Your Progress

- **Progress as bars.** After a revision, each area shows two bars, "Last time" and "Now", with a word for the change ("went up", "about the same", "lower this time"). A line on top names the biggest step up. A lower result is said calmly, without red. The numbers appear with **Show scores**. English and Spanish.
- As before, only the last attempt is compared, and only numbers are kept in the browser.
- After a very small change the page now says the text is "almost the same" as last time; it used to say "the same".
- **Fixed: "Use our own AI key" with Claude.** It named a model that Anthropic retired in June 2026, so it could not work. It now uses Claude Sonnet 5.6, reads answers that begin with the model's thinking, and leaves enough room for them. The room for a visitor's own Gemini key was raised for the same reason.

## [0.33.0] — 2026-12-22 — The Page in Spanish

- **One language choice at the top of the page.** "🌐 English / Español" now changes the whole student page and the AI's feedback together. It replaces the separate "Feedback language" menu in the form and is remembered on the device.
- **What is in Spanish:** the greeting, tool cards, forms, buttons, hints, messages and errors, drafts, progress, joining a class, "Ask about your work", the student feedback form, and the Privacy and About windows. The writing and coding examples and the sample results have Spanish versions, and voice input (K–1) listens in Spanish.
- **What stays in English:** Settings, the teacher area, grading a test with an answer key, the adult feedback form, and the video.
- A result keeps the language it was asked in. Text without a translation stays in English. The translation was written by the project and has not yet been reviewed by a Spanish teacher.
- The line under the name box now says what the teacher sees ("your name and scores, not your writing or code"); the old "never saved" was no longer exact once drafts are kept on the device.

## [0.32.0] — 2026-12-22 — Questions About Code

- **Ask about your work in Coding Helper.** Under a Coding Helper result a student can now ask up to 5 questions about the hint, an error or an idea, as in Science Writing and Photo Check. The quick questions are "What does this error mean…", "Why is my next step important?" and "Can you explain this in easier words?" (also in Spanish).
- **It keeps to the teacher's help level.** By default the tutor explains in words and writes no code; any code in its answer is removed before it is shown, with a note that the hints are there so the student can write it. If the teacher allows examples, it may show a short example on a different problem, never the student's code fixed.
- Same limits as before (5 questions per result, 7 a day per student); nothing of the chat is saved or logged. No change to the school script.

## [0.31.0] — 2026-12-21 — Drafts Are Kept

- **A refresh no longer loses the work.** What a student types in the Science Writing or Coding Helper box is kept in their own browser as a draft and comes back after a refresh or a restarted Chromebook. A line under the box says the draft is saved; **Clear** empties the box and deletes the draft (it asks first).
- **Only on the device, and not for long.** Drafts are never sent anywhere or logged. Each is tied to the box and the student's name, is deleted after 3 days, and **Not you?** deletes every draft on the device, so the next student on a shared computer does not see them.
- The Privacy window and PRIVACY.md say so.

## [0.30.2] — 2026-12-21 — A Better Code Box

- **Code keeps its shape.** The Coding Helper box uses a fixed-width font, so indentation in Python, Java or JavaScript lines up.
- **Tab indents.** In the code box Tab adds 4 spaces and Shift+Tab removes them (on one line or on every selected line); Ctrl+Z undoes it. To leave the box with the keyboard, press Esc, then Tab. A short note under the box says so.
- **Copy code** on the example block and on an allowed fix (both appear only when the assignment's help level allows them). It is not printed.
- **Show scores is remembered** on the device. Until someone chooses, it starts on for grades 9–12 and off for younger students. In Spanish it reads "Mostrar puntajes".

## [0.30.1] — 2026-12-21 — Line Icons

- **The same icons on every device.** The three tool cards, the icons in the panel headings and the Settings and Teacher buttons now use one set of simple line drawings in the style of the logo, instead of emoji that look different on Chromebooks, Windows, iPads and Macs. They are drawn inside the page (nothing is loaded from elsewhere) and take the colour of each tool in light and dark mode. Emoji in the feedback itself, the praise and the tips for students stay.

## [0.30.0] — 2026-12-21 — One Result Layout

- **Every student result reads in the same order** in Science Writing, Coding Helper and Photo Check: a praise card, **Your next step**, Read Aloud, the details, "Check this yourself" and the AI note, then saving and printing at the bottom.
- **Fix it now.** The next-step box has a **✏️ Fix it now** button (Science Writing and Coding Helper) that takes the student back to their text or code with the cursor at the end. It is not printed. In Spanish it reads "Corrígelo ahora".
- **Coding Helper has the praise card too.** Its explanation now sits in the card under a headline (for "Explain an idea" the headline is "Good question!"), and the next step comes right after it instead of below the buttons.
- **Show scores** moved next to the skills it changes; **Save as Word** and **Print or save as PDF** moved to the bottom of the result. The rules of the feedback are unchanged.

## [0.29.0] — 2026-12-21 — A Clearer First Screen

- **One clear way to see an example.** The "See an example" button in the introduction is gone (the 1-minute tour sits right below it). Two buttons are left, each saying what it does: **✏️ Fill in an example** in the form puts sample text in the box so you can press the check button yourself, and **See a sample result** in the empty feedback panel shows a finished result at once, without asking the AI.
- **The feedback language is chosen before the check.** "🌐 Feedback language: English / Español" moved from the top of the feedback panel to the top of the form on the left, where a student looks first. It is still one setting for all three tools and is remembered on the device.
- `lesson.html` uses the new button name.

## [0.28.1] — 2026-12-21 — Accessibility and small fixes

- **No more browser pop-ups.** A missing name, too short a text or a missing answer key now shows a short red note right under the button, read out by screen readers, and moves the cursor to the box to fill in. Archiving a class or an assignment, removing a teacher and deleting an answer key ask in a small window in the page's own style (Cancel is chosen first; Escape cancels).
- **Labels that belong to their boxes.** The field titles in all three tools, Settings and the teacher area are now real labels tied to their box, so a screen reader names each box and a click on the title goes to it. Rows of choice buttons (language, what you need, test format, look) are named groups.
- The three tool cards tell screen readers which one is open (`aria-pressed`), and the Teacher Dashboard window is named by its title.
- **Dark mode follows the device** until someone picks Light or Dark in Settings; that choice is saved and wins.
- The Coding Helper's three buttons wrap onto a new line on narrow phones instead of squeezing.
- Fixed: the device-code badge in Settings had no background (an undefined colour), and the AI-key error text used a colour that was hard to read in dark mode.

## 2026-12-21 — The school picks its AI provider from a list (school script 0.25.0)

- **No AI is built in.** In the Sheet setup form (STEM Bridge AI → Set up / check my setup), **AI provider** is a list: Google Gemini (free key, no card needed), Anthropic Claude, OpenAI, OpenRouter, Groq, Mistral, or Other (any OpenAI-style service). For the listed ones the school pastes only the key: the address and a suggested model are filled in (the model can be changed), and the form shows where to get the key. Other takes an address, a model and a key. A new school starts with nothing chosen, and the script says AI is not set up until it chooses.
- **Each provider in its own way.** Google Gemini keeps its own path with backup models when it is busy. Anthropic Claude uses Anthropic's Messages API (`anthropic-version` 2026-10-21, photos as image blocks; busy answers are retried, and a refusal or a wrong key gets a plain message). The others use OpenAI-style requests. The form checks the key with the provider (one tiny request, no student content) and saves nothing if it is refused; switching providers needs the new provider's key; saving other settings calls no AI.
- **Schools set up earlier keep working**: a saved Gemini key means Google Gemini, a saved address means Other.
- The public `?action=info` adds which provider (`ai.provider`); the key is never shown. The top of `Code.gs` says the AI is chosen in the form, not by editing code.
- **School script 0.25.0.** Paste the new `Code.gs` into the project's script and the school template (and any school's copy), then Deploy → New version where it is deployed.
- Not checked: real answers from each provider with a real key. The request shapes were checked against Anthropic's API with a test key; the others need a trial by a school.

## [0.28.0] — 2026-12-21 — Make My Copy

- **Schools can copy the ready-made Sheet in one click.** Settings → **For teachers: set up my school** now has a **Make my copy** button that opens Google's "Make a copy" page for the project's school template, a Sheet that already holds the script. A school's copy goes to its own Google Drive, with no PIN, key or data from anyone else.
- **The setup is four numbered cards with arrows**: 1 make your copy, 2 set your PIN and AI key (with the menu path shown as buttons, and what to click when Google first asks for permission), 3 publish it (Extensions › Apps Script › Deploy › New deployment › Web app), 4 paste the address and **Check and connect**.

## [0.27.0] — 2026-12-21 — Demo Videos

- **A 1-minute tour.** Under the introduction, a card with a picture of the video says "New here? Watch the 1-minute tour". **Watch** opens the Quick Start video (56 seconds, captions in the picture) in a window with play controls; it starts loading only when opened, shows a poster frame instead of a black box, and stops when the window closes. ✕ hides the card on that device; About has the same video.
- **A short silent loop of each tool** (about 9 seconds) plays in the empty feedback panel until the first result: Science Writing, Coding Helper or Photo Check, following the tool that is open. It plays only while on screen, is smaller on phones (where it sits below the form), and for people who ask their device for less motion it stays still with a Play button.
- All video files are in the site's own `media/` folder (about 11 MB together), so no video site or other server is contacted.

## [0.26.0] — 2026-12-21 — Student Mode

- **A student's device shows only the learning tools.** When a device joins a class, or opens the class or student link a teacher shares, it becomes a student device and remembers it. The top bar shows only the class name; Settings, the teacher area, Rate this tool, About, the choice of AI and "use our own key" are hidden; the footer keeps Privacy and adds **For teachers**; Photo Check offers only "My own work" (no test grading); and the feedback card and the line after a 👍/👎 offer only the students' anonymous form. A device that was already in a class becomes a student device too.
- **Teacher mode.** **For teachers** asks for the school's teacher PIN (checked by the school's script) and opens teacher mode in that browser tab only: everything is back, with a "Teacher mode" label and **Exit teacher mode**. In Settings a teacher can **turn student mode off** for the device. Leaving the class does not end student mode; only a teacher can.
- **Nothing changes for a guest** who opens the site without a class or a student link: everything is visible as before.
- Student mode is a screen in the page, not security: private things (results, the dashboard) are still checked by the school's script with the PIN. Only a yes/no flag is kept on the device.
- No change to the school script.

## [0.25.0] — 2026-12-16 — One-Click Feedback and a Cleaner Top of the Page

- **"Was this feedback helpful? 👍 👎" under every real result** (Science Writing, Coding Helper, Photo Check and test grading). One click, anonymous: only the tool, the answer and the app version go to the project's own script, into a new **QuickRatings** tab; the device code only limits repeats and is not stored. After a click, a short line offers the longer forms (one for adults, one for students), which stay optional. It never appears on the sample or after an error. In Spanish results the line is in Spanish.
- **The feedback card waits for a real result.** It no longer appears after an error or when the visitor has only looked at the sample, and a 👍/👎 counts as feedback, so the card does not come back after one.
- **A shorter adult form.** Ratings and the comment come first; name, organization, state and email are now optional ("About you (optional)"). Name and organization are asked for only to be quoted by name, and name and email only to be asked about a letter.
- **A cleaner top of the page.** A one-line introduction ("Free AI feedback on science writing, code, and paper work, for grades K–12. It gives hints, not answers.") with a **See an example** button that opens the sample result; the "AI is a helper, not a crutch" card is now one line; the "Rate this tool" strip under the greeting and the button in the top bar are gone (the form is still at the bottom of the page and in About), so the tools come into view sooner, and the top bar fits one row on a phone.
- **Project script 0.24.0.** The project owner must paste the new `Code.gs` into the default script and deploy a New version for the 👍/👎 to appear; until then it stays hidden. The adult form works with older scripts too.
- Checked in a headless browser with a stand-in for the script: the buttons, what they send, the shorter form, and that nothing appears on the sample or after an error. Not checked: the live script.

## [0.24.0] — 2026-12-07 — Ask About Your Work

- **Students can ask questions about their own feedback.** Under a Science Writing or Photo Check result there is now **Ask about your work**: the student types a question (or taps a starter such as "What does this word mean…", "Why is my next step important?" or "Can you explain my feedback in easier words?") and the AI explains the word, the idea or the feedback for their grade, in English or Spanish. It remembers the last answers, so the student can ask a follow-up.
- **The same rules as the feedback.** The AI explains and ends with a question to think about; it never rewrites the student's text or writes answers for them, talks only about this work and its science ideas, does not ask for personal information, and tells a student who seems hurt, unsafe or very upset to talk to a teacher, counselor or another trusted adult. Kindergarten and 1st grade get very short sentences.
- **Limits.** Up to 5 questions for one result. The school script counts questions apart from checks, so asking never uses up the checks: 7 questions a day per student, 35 per computer and 300 for the whole school by default; the school can change the per-student and whole-school numbers in its Sheet setup form.
- **Privacy.** The question, the work and the feedback go to the same AI as the check; nothing of the chat is saved, logged or shown to the teacher.
- The chat appears only when the school's script lists `chat` (script 0.23.0), or when using one's own AI key. It does not appear on the sample result. Coding Helper keeps its "Explain an idea" mode instead.
- **School script 0.23.0.** Update it (new `Code.gs`, then Deploy → New version) to get the chat and the question limits.
- Not checked: the answers of a real model to real students' questions.

## [0.23.0] — 2026-12-04 — Feedback Card and an Anonymous Form for Students

- **A card at the bottom asks for feedback.** About two minutes after the page opens (counting only while the tab is in view) a small card says "Help us improve STEM Bridge AI. Please share your feedback if you can. It takes about a minute, and it helps us improve this tool." with two choices, **I'm a teacher, parent, or school leader** and **I'm a student**, and **Not now**. It does not cover the page or take focus, and Escape or ✕ closes it (on a phone ✕ is the "Not now").
- **When it shows.** Once per device: after **Not now** (or if it is just ignored) it waits 3 days; opening a form or sending feedback means it does not come back. It waits while a window is open, a check is running or someone is typing. It shows only when the project's script says the feedback forms are switched on.
- **An anonymous form for students.** Three questions, each answered with a face (did you like it, was the feedback easy to understand, did it help), and an optional school name so the project can see where an answer comes from (filled in from a connected school; the box refuses an email, a link or a long number). No name, email or free text. Answers go to the project's own script, into a **StudentFeedback** tab, with limits on how often one device can send (the device code is not stored). Students are never sent to the adult form.
- **Project script 0.22.0.** The project owner must paste the new `Code.gs` into the default script and deploy a New version for the student form to appear; until then the card offers only the adult form.
- The Privacy window and PRIVACY.md list the student form.

## [0.22.1] — 2026-12-04 — Save and Print on the Sample Result

- **"See a sample result" now shows Save as Word and Print or save as PDF.** Before, the sample left them out on purpose, so a visitor who only looked at the sample (and not at a real result) could think Science Writing and Coding Helper had no way to save or print. Real results always had both. The Word file, the printout and the file name are marked "sample", and the sample note says nothing was sent anywhere.

## 2026-12-01 — Version kept in one place (no version change)

- The page's version is now written once (`APP_VERSION` in `index.html`); the footer and About show it from there, so they and the version sent with feedback cannot disagree. From now on the version number changes only when something a visitor sees or uses changes (a new feature raises the middle number, a fix the last one). Documentation, tests and wording fixes go in a dated entry like this one, without a new version.
- Dates of 0.21.0, 0.21.1 and 0.22.0 below corrected to their commit dates (2026-11-30, 2026-12-01, 2026-12-01).

## [0.22.0] — 2026-12-01 — Other AI Providers in Settings

- **A third choice in Settings.** Under **Use our own AI key** there are now three buttons: Claude, Gemini and **Other provider**. Other provider takes an address, a model name and a key, and works with any service that accepts OpenAI-style chat requests (for example OpenAI, OpenRouter, Groq, Mistral). Before, only Claude and Gemini could be chosen there.
- **How it is kept.** The key stays in that browser tab only (cleared when the tab closes). Only the address and model name are remembered on the device. The address must be https with a real host name (no IP address, localhost or port) and the page never follows a redirect with the key.
- **Plain messages.** A wrong key, a wrong address or model, a busy provider, and a provider that does not allow calls from a web page each get a short message, never the provider's own error text. A provider that wants `max_completion_tokens` is retried once. Photos go as image parts; a provider that cannot read photos says so.
- The Privacy window and docs say a visitor's key can go to the provider they typed in.
- Not checked: any real provider, and which ones allow calls from a web page. The school's Sheet menu (0.21.0) always works for a provider and keeps the key out of the browser.

## [0.21.1] — 2026-12-01 — Print or Save as PDF, and Spanish Labels

- **Print or save as PDF.** A new button on a result prints only the feedback: the student's name and date at the top, the next step, the stars, the lists, the "Check this yourself" box and the AI note. The form, buttons and the rest of the page are left out, so there is no half-empty first page or last page.
- **The logo word "Bridge" printed as blank space** (its gradient colour is dropped when printing). It now has a plain colour in print.
- **Spanish labels follow the Spanish feedback.** When the feedback is asked for in Español, the fixed words on the result (the greeting, "Tu próximo paso", "Cómo vas", "Lo que va bien", "Para probar ahora", "Más ideas", level names, skill names and the "Compruébalo tú" box with the AI note) and in the Word file are in Spanish too. Before, only the AI's own text was Spanish and these labels stayed English. Buttons and menus stay in English, and the sample result stays in English.
- Not translated: the progress panel, the code-lock messages in Coding Helper, and Read Aloud buttons.

## [0.21.0] — 2026-11-30 — A School Can Choose Its Own AI Provider

- **Any OpenAI-style AI provider, by address.** In the Sheet menu **STEM Bridge AI → Set up / check my setup**, a new **Another AI provider** section takes an address, a model name and a key. It works with any service that accepts OpenAI-style chat requests (for example OpenAI, OpenRouter, Groq, Mistral, a district gateway, or Claude and Gemini through their OpenAI-compatible addresses). Only when all three are set does the school script use it instead of Gemini; **Go back to Google Gemini** clears them. Nothing changes for a school that does not set it.
- **Safeguards.** The address must be https with a real host name (no IP address, localhost, port, login or query), and the script never follows redirects with the key. The form makes one tiny test request with no student content and saves nothing if the provider rejects the address, model or key. The key is stored only in Script Properties and is never shown or returned again. The provider's own error text is never passed on to the page.
- **Same page, same log.** The reply is turned into the shape the page already reads, so the page needs no change to work; photos are sent as image parts (a provider must read photos for Photo Check), the daily limits and the **Model** column work as before, and a failed request gives its count back. Provider-style model names such as `meta-llama/Llama-3.3-70B` are now kept in the Model column.
- **The page says which provider.** The public `?action=info` reply adds `ai: { kind, host, model }` (no secrets), and the **Privacy at a glance** window names the school's provider instead of Gemini.
- Not checked: any real provider. Only the Gemini path has had live checks; other providers, and how well they follow the JSON the tool asks for, need a trial by the school. The writing rubric has not been checked against any provider.
- **School script 0.21.0.** Update it (new `Code.gs`, then Deploy → New version) to get the provider setting.

## 2026-11-28 — Page version in submissions corrected (no version change)

- The page version sent with feedback and school registrations (`APP_VERSION` in `index.html`) said 0.13.0 while the page was 0.20.1; it now says 0.20.1. Only the version text stored in the Feedback and Schools tabs changes. Earlier rows keep the old value.

## 2026-11-14 — Documentation corrections (no version change)

- **Documentation corrected for accuracy.** Removed change-log entries for versions before the first public release (see the note under 0.3.0). README and research.md: removed three statistics that had no verified source, replaced them with figures from the Code.org and CSforALL *2025 State of AI + CS Education* report, dropped claims of ongoing research and of an "expert-level" tool, renamed the tools to the names the site uses (Science Writing, Coding Helper), and described the writing rubric as informed by NGSS practices and not yet validated.

## 2026-11-13 — Statistic removed (no version change)

- **Removed the "48 states" teacher-shortage statistic** from README.md and research.md (the problem statement now rests on the computing-jobs, Code.org, and NSF figures, each cited) and dropped its reference.

## [0.20.1] — 2026-11-26 — A 45-Minute Lesson for Teachers

- **A ready lesson page for a teacher trying the tool with one class** (`lesson.html`, next to the site): a minute-by-minute plan for one 45-minute period, what to prepare, what to say, what to do when something goes wrong, and where to send feedback. It has two pictures instead of a video: the lesson as a 45-minute bar, and the loop a student follows (write, check, read the one next step, revise, check again, check this yourself). Both have text descriptions for screen readers, it prints cleanly, and it loads nothing from other sites.
- It says plainly that the tool is new, has not had a classroom pilot, and that scores should not be used for grades. It does not claim any results.
- Linked from About and from the school section of Settings.

## [0.20.0] — 2026-11-26 — Optional School Registration

- **Teachers can tell the project which school uses the tools (optional).** After a successful **Check and connect** in Settings, a small card asks for the school name (filled in from the connected school), city, state, number of teachers, grade bands, tools planned, role, an optional contact email, and an explicit Yes/No choice about whether the school's name and state may be named in public reports. It never blocks setup, never affects the tools, and never includes student data, keys, PINs, or the school's Web app address.
- **Where it appears.** Only on a device where a teacher just connected a school, so students never see it. **No thanks** or a submission hides it for good on that device; a **Register my school** link in Settings stays for later (and, once registered, reopens the form filled in to update it).
- **Where it goes.** To the project's own script only (not the school's), into a **Schools** tab. A random registration code kept in the browser makes a second submission from the same device update its row instead of adding another. Fields are trimmed, capped, and validated, and at most 200 registrations are accepted per day.
- The page shows the card only when the project's script lists `register_school` in its public info, so an older script never receives a registration it would store as a junk usage row. If sending fails, a short message says so and everything else carries on.
- **Project script 0.20.0.** The project owner must paste the new `Code.gs` into the default script and deploy a New version (see TEACHER_SETUP.md).

## [0.19.1] — 2026-11-26 — Plainer Feedback

- **One plain-language rule for every student-facing prompt.** Science Writing, Photo Check and Coding Helper now tell the AI to write for the student's grade with short sentences (about 15 words or fewer) and everyday words, to explain the first use of any science or computing term right away in about five words, in parentheses, to avoid terms the student did not use, and to avoid idioms. Grades 2 to 8 get the full rule; grades 9 to 12 a lighter one (explain a new term in a few words); Kindergarten to grade 1 keep their own simpler guidance. Before, Science Writing and Photo Check had no instruction about language level apart from K to 1.
- **Spanish** adds: common school words used across Latin America, and, for a technical term, the Spanish word first and once the English word in parentheses ("hipótesis (hypothesis)").
- Not checked: how closely the live AI follows the rule. The prompts are tested; the wording of real answers needs a look on the live site.

## [0.19.0] — 2026-11-26 — Daily Limits That Fit a School

- **Limits by student, computer, class, and school.** Before, the free shared connection allowed 10 checks per student name and 100 in total, so a second class was refused the same day, two students with the same name shared one allowance, and a student could get a new one by typing a different name. Now a check counts against the student (name plus the browser's random device code), the computer (50 a day, for shared carts), the class (100, only for a real class made in the teacher area; a made-up code gets no allowance of its own), and the school (100). The first limit reached stops the request and the message says which one.
- **The school can change the numbers** without editing code: the Sheet menu **STEM Bridge AI → Set up / check my setup** has a *Daily limits* section (an empty box keeps the number, 0 restores the standard one, out-of-range values are refused).
- A failed AI request gives back every count it took. An older page that sends only a name still works and is limited per name and for the school.
- The page now sends its random device code and, after joining a class, the class code with each check. No student work is sent or kept for this.
- **School script 0.19.0.** Update it (new `Code.gs`, then Deploy → New version) to get the new limits.
- Note: the limits do not replace the spending limit on the AI key at Google. If you raise them, raise that too.

## [0.18.3] — 2026-11-26 — Privacy at a Glance

- **A one-page privacy summary on the site.** The **Privacy** link in the footer (and in About) now opens a "Privacy at a glance" window written for teachers and administrators: what students enter, where it goes, what the school's Sheet records and never records, what stays on the device, the AI provider's terms, and a short checklist before using the tool with students. It has a Print / Save as PDF button and a link to the full policy. The same summary now opens `PRIVACY.md`.
- It states plainly that it is not legal advice and not a FERPA or COPPA certification, and that the free Gemini tier may use submitted content.

## [0.18.2] — 2026-11-24 — Which Model Gave That Score

- **The usage log now says which AI model answered.** The school script adds the name of the model that actually answered (Gemini's own `modelVersion`, or the model it asked for, including a fallback when the main one was busy) to the reply, the page sends it with the usage record, and the Log tab gets a new **Model** column next to the scores. Before, `gemini-flash-latest` could change under the school without any sign in the Sheet.
- The model name is not personal information and no text of the student's work is logged. Records from an older script simply have no model. An older Log tab gets the header name for the new column automatically.
- Not changed: the main model is still the `gemini-flash-latest` alias, so it can still change on Google's side; the log now shows when it does.
- **School script 0.18.2.** Update it (new `Code.gs`, then Deploy → New version) to get the Model column.

## [0.18.1] — 2026-11-24 — A Progress Panel You Can Trust

- **"Progress Since Last Attempt" only compares a revision of the same work.** Before, it compared any two checks of the same kind, so a different essay, or the same text checked twice, could show "2 of 5 areas went down". Now the page keeps a fingerprint of the last text in the browser: the smallest 300 hash numbers of its three-word groups, from which the text cannot be read back. It is never sent anywhere or logged. Same text: a note that there is nothing new to compare. A revision: the comparison. A different piece of work: no comparison, and it becomes the new starting point.
- **Small changes are "about the same".** The AI's scores move a little even on identical text, so a change of up to 10 points is shown as "about the same", and only larger changes are called an improvement or a drop.
- A progress record saved by an older version is not used for a comparison. Photo Check has no progress panel, as before.

## [0.18.0] — 2026-11-23 — Hints by Default, Help Levels That Work

- **Coding Helper no longer asks the AI for the answer by default.** Before, the AI always wrote a complete fix and the page only hid it behind a button (the code was still in the page). Now, in free practice and in "Explain an idea", no corrected code is requested, and if a reply contains code anyway it is dropped before it reaches the page.
- **The teacher's help level for an assignment now changes what the AI does.** "Hints only": no code. "Hints and an example of a similar problem": a short example of a *different* problem, clearly labelled, never the student's fix. "Show the fix after 2 tries": no code for two checks, then the fix behind the reveal button; the student sees how many tries are counted, and the count is kept in that browser.
- The sample result for Coding Helper shows no code, like a real answer.
- Not yet checked: how closely the live model follows the "no code" instruction. The page does not depend on it, because it drops code the level does not allow.

## [0.17.1] — 2026-11-23 — Easier to Read and Use with a Keyboard

- **Colour contrast.** The main buttons (blue, purple and orange) now have white text that meets the WCAG AA contrast ratio; the green "Check this yourself" label and the empty rating stars are darker so they can be read.
- **Keyboard and screen readers.** A "Skip to the tools" link is the first Tab stop; the page now has a main area; the two panel titles are headings. When a window (Settings, About, Rate this tool, Join a class, Teacher, Dashboard) opens, keyboard focus moves into it and stays inside until it closes, then returns to the button that opened it.
- **Touch targets.** The footer links are 44 px tall, so they are easier to tap on a phone.
- **Feedback form.** "Not at all" and "Very" now sit under the two ends of the star row, and the fuller form shows "n of 6 required answers done".
- Not changed: the filled amber stars in the results are decorative (the level is also written in words next to them), so their colour stays as it is.

## [0.17.0] — 2026-11-16 — Feedback That Can Be Checked

- **The "Rate this tool" form now says who is answering.** Name, role, school or organization, state, and email are required, and so is what the person tried (Science Writing, Coding Helper, Photo Check, or only looked at the site). Ratings and the comment are as before. Two optional permissions were added: quote the comment with the person's name and organization, and email them to ask whether they would write a short letter about the tool. The form tells people that their email is never shown publicly.
- A page only shows the fuller form when the project's script lists `feedback_v2` in its public info; an older script gets the short form, so no answer is ever sent to a script that would drop the new fields.
- **Project script 0.17.0** adds six columns to the Feedback tab (Name, Organization, State, Tried, QuoteWithName, MayAskForLetter), refuses incomplete answers from the fuller form with a message naming what is missing, and names the new columns in an older Feedback tab without touching old rows.
- No responses are counted or shown anywhere in the repository. Real answers are the only kind that are used.

## [0.16.0] — 2026-11-14 — Class Results for Teachers

- **Results by assignment.** In the Teacher area, each class has a "Results" button. It shows, for every assignment, one row per student: number of tries, latest and best average score, and the last time, with the class average. Work done in the class without starting an assignment, and work for archived assignments, is listed separately.
- It is built from the usage log only (names, times, tools, scores). Students' writing, code and photos are never stored, so they are never shown.
- **School script 0.16.0** adds the signed-in teacher request `t_results`, which returns the log rows of the teacher's own class and nothing else. With an older script the page says the script needs updating.

## [0.15.0] — 2026-11-14 — Classes for Students, Robotics, and Feedback in Spanish

### Students join a class with a code
- **Join a class.** A student opens the teacher's class link or types the 4-character class code ("Have a class code?"). The page shows the class name and asks the student to confirm before joining. There is still no student account or password; the class is remembered in that browser.
- **Assignments.** After joining, the student sees the class's open assignments. "Start" opens the right tool and shows the teacher's instructions and the chosen level of AI help. The instructions are shown to the student only; they are not sent to the AI, and the help level does not yet change the AI's behavior.
- **Log.** Results are logged with the class code and, when the tool matches the started assignment, the assignment's id (two new columns in the Log tab: Class and Assignment). An older Log tab gets the two column names automatically.
- **School script 0.15.0** adds the student request `class_info`. It returns only the class name and its open assignments, never a teacher's email or name, and wrong codes are counted so codes cannot be guessed by trying them all. The website asks only servers that list `classes` in their public info, which requires teacher sign-in to be set up. Update the school script to use this.
- Showing a teacher the results by class and by assignment comes in the next step.

### Robotics
- **Engineering Notebook Entry (robotics)** is a new kind of writing in Science Writing and Photo Check. It is treated as a record of the design process, not a lab report, with its own five skills: saying the goal, comparing ideas, explaining the choice, testing and results, and planning what to change. These are the project's own good-practice criteria, not an official competition rubric, and the AI is told never to say what score a judge would give or which design to build.
- **VEXcode Blocks and VEXcode Python** are new choices in Coding Helper. The tutor is told the program is for a VEX robot, to consider robot causes (ports, motor direction, units, waiting for sensors), that it cannot see the robot, and to name only blocks or functions it is sure exist. Other languages are unchanged. Coding Helper still starts at grade 6.

### Feedback in Spanish
- **"Feedback in: English / Español."** A small menu in the feedback box lets a student or teacher ask for the feedback in Spanish. It applies to Science Writing, Coding Helper, and Photo Check feedback. The page itself, the skill names, the student's own words, and any code stay as they are; only the AI's feedback text changes. A student may write in English or Spanish, and the AI is told not to lower a score because of the language. Read Aloud uses a Spanish voice when Spanish is chosen. The choice is remembered on the device. English requests are unchanged. Paper-test grading against an answer key is not affected. The Spanish wording comes from the AI and has not yet been reviewed by a Spanish-speaking teacher.

## [0.14.0] — 2026-11-14 — See a Sample, and an Easier Way to Rate the Tool

- **"See a sample result."** A button in the empty feedback box (Science Writing and Coding Helper) shows what feedback looks like for the built-in example, without calling the AI. It is clearly marked as a sample written in advance; nothing is sent, logged, or saved, and there is no Word button for it. It works before a name is typed, and it is also offered when the AI service is busy, so a first-time visitor can always see what the tool does.
- **"Rate this tool" is easier to find.** A button in the top bar and a short strip under the greeting invite teachers, parents, and school leaders to give feedback. The strip can be hidden and stays hidden; it also disappears after feedback is sent.
- The greeting above a result no longer shows a stray comma when no name has been typed.

## [0.13.2] — 2026-11-13 — Sturdier When Google's AI Is Busy

- **Three models, longer retries.** When Gemini is overloaded, the school script now tries the main model, then the lighter fallback, then a third model (two attempts each), and keeps retrying for up to 30 seconds instead of 20. A model name Google no longer serves is skipped instead of ending the request.
- **Clearer errors with a "Try again" button.** Busy, timed-out and unreadable replies now say so in plain words (not Google's wording) and show a button that re-runs the request with the text still on the screen. "Could not reach the AI service" now also mentions that a school or work network or VPN can block `script.google.com`.
- Update the school script (new `Code.gs`, then Deploy → New version) to get the extra models; the page changes work with any script.

## [0.13.1] — 2026-11-13 — Wording Fixes and Slow-Answer Handling

### Changed
- **Claims trimmed after review.** The About window no longer shows the "48 states" statistic or says "Kindergarten through college", and its "Why we built it" text is now phrased as what the tool is *designed to* do. The grade menus no longer offer "Undergraduate" (writing, coding, and photo), and the coding tutor's instructions no longer mention undergraduates. The README tagline now says "designed for" instead of "delivering expert-level", and its grade list matches the menus (K–12).
- **Slow coding answers.** The page now waits up to 75 seconds (was 45) for the AI, because the 45-second wait could end before the school's server did when the AI thought for a long time or had to retry. After 20 seconds the spinner says "Still working. The AI is taking longer than usual." The timeout message now says the AI is slow and suggests a shorter piece of code or text.
- The school's script now records, in the Apps Script "Executions" log, how long each AI call took, which model answered with what status, and the sizes of the request (never the text itself), so the cause of a slow or failed answer can be read off directly.

---

## [0.13.0] — 2026-11-12 — Feedback Form for Teachers

### Added
- **"Rate this tool"** (footer, About, the Teacher area and the Teacher Dashboard): a short form for teachers and other adults with five quick questions (role; how useful for students; how easy to use; how good the AI feedback was; would you use it with your students), an optional comment, a tick box "You may quote my comment (without my name)", and an optional email for a reply. It takes about a minute and works with the keyboard and on phones.
- Answers go to a new **Feedback** tab in the project team's own Google Sheet (never to a school's script) and contain no student information. The form refuses to appear unless the server says it can take feedback, and only shows "Thank you" when the server confirms it stored the answer, so nothing is silently lost.
- Protection against spam: a hidden bot-trap field, a limit per device (3 per 6 hours) and a limit for everyone (60 per hour), length limits, control characters removed, and text columns kept as plain text so nothing can become a formula.

### Notes
- The project team's script must be updated with the new `Code.gs` before the form switches on. Until then visitors see "The feedback form isn't switched on yet."
- A school's own script does not need updating: feedback always goes to the project's script.

---

## [0.12.1] — 2026-11-12 — "Use free access instead" button

### Fixed
- If "use our own AI key" was switched on (it is remembered in the browser) and no usable key was set, students saw only "Add your Anthropic API key in Settings…" with no easy way out. The message now also offers a **"Use free access instead"** button that turns the option off and tries the same request again through the free shared connection. It works for writing, coding help, and photo checks (including the "Anthropic can't read photos" case). Other errors, such as the daily limit, are unchanged.

---

## [0.12.0] — 2026-11-11 — Easy Setup for a School

### Added
- **No more editing code.** A new **STEM Bridge AI** menu in the school's Google Sheet opens a setup form for the teacher PIN, the free Gemini AI key, the school's name, and (optionally) allowed school email domains. The PIN and key are saved in the script's private storage, not in its code. The form checks the AI key with Google and never shows secrets back. Older setups that keep the PIN and key in the code still work, and values saved in the form take priority.
- **No more editing the website on GitHub.** In **⚙️ Settings → 🏫 For teachers: set up my school** a teacher pastes the Web app address once. The page checks that it really is a STEM Bridge AI school script (a public "business card" reply with its version, school name, and what is set up), remembers it on that device, and shows a **link for students**.
- **Student links** like `…/?s=<school>` ask before connecting: "This link connects STEM Bridge AI to *School*'s own server… Only continue if your teacher gave you this link." Nothing is saved or sent until the student says yes. Malformed or hostile values are ignored, and a link to something that isn't a STEM Bridge AI school offers no way to connect. Class links from the Teacher area include the school automatically.
- **Update and setup hints:** if the school's script is older than the page expects, or the PIN or AI key is still missing, Settings explains the exact steps.
- A **template Sheet** approach (make a copy of a Sheet that already contains the script) and a rewritten Quick start in TEACHER_SETUP.md; instructions for building the template once.

### Changed
- **Safer defaults:** a script whose PIN was never set no longer accepts the public example PIN. It says to open the setup form instead. A school whose AI key isn't set gets a clear message instead of an error.
- The website's built-in connection is now the shared demo; a school's own address replaces it per device.

---

## [0.11.0] — 2026-11-11 — Teacher Accounts, Step 1: Sign-in, Classes, Assignments

### Added
- **Teacher area (optional).** In 📊 Teacher, a new "Teacher area" opens a window where a teacher signs in with Google, creates **classes** (each gets a short class code and a link to give students) and **assignments** (title, instructions, tool, due date, and how much help the AI may give: hints only, hints and an example, or show the fix after 2 tries). Classes and assignments can be archived. A "Teachers" tab lets the administrator add or remove teachers by email.
- **Where it lives:** in new tabs (Teachers, Classes, Assignments) of the school's own Google Sheet, written by the school's own Apps Script. The project holds no shared database. Student work is not stored there.
- **How it is protected:** every request carries Google's signed sign-in token, which the script checks with Google (right app, verified email, not expired) before doing anything. Only the script's owner (administrator) and the people they add, or optionally anyone on an allowed school domain, may sign in. A teacher can only see and change their own classes and assignments. The new tabs are plain text, so nothing typed in can become a formula. There are limits on the number of classes and assignments, and bad sign-in attempts are throttled.
- Google's sign-in script is loaded only when a teacher opens the Teacher area, never for students.
- The feature stays off until the public Google client ID is set in both `index.html` and the school's script (see TEACHER_SETUP.md).

### Not yet
- Students can't join a class by its code or link yet, teachers can't write their own rubrics yet (the standard five criteria are used), and there are no per-class results yet. These are the next steps.

---

## [0.10.1] — 2026-11-04 — Telling People Apart

### Added
- **Device code.** Because anyone can type any name, every logged result now also carries a short random code that the browser makes for itself (for example `K7M2`). The Sheet has a new **Device** column and the Teacher Dashboard shows the code next to each name. Students can see their own code in Settings. No IP address or device details are collected.
- **Dashboard flags:** a name used from several devices, a device used with several names, and "Not on class list" when the teacher has pasted a class list (saved only in the teacher's browser).
- **Dashboard layout:** a "Latest activity" list (newest first), first-seen and last-seen times per student, dates with times in the viewer's time zone, and names that differ only by capital letters or spaces are counted as one student.

### Changed
- The Apps Script cleans the device value down to letters and digits before writing it, and keeps the Device column as text. Older rows without a code show a dash. Paste the new `Code.gs` and deploy a New version.

---

## [0.10.0] — 2026-10-30 — Save as Word, and Using AI Responsibly

### Added
- **Save as Word.** A "Save as Word" button under every student's feedback (writing, coding help, and a student's own photographed work) downloads a .docx the student can bring to a tutorial or email to a teacher. It holds the headline, the next step, stars-and-words for each skill, what's working, what to try, a "Check this yourself" list with tick boxes, blank lines for "Where I got stuck", "My question for my teacher" and "What I checked myself", and a reminder that AI can be wrong. A tick box lets the student include or leave out their own writing or code. The file is built entirely in the browser and never sent anywhere.
- **"Check this yourself" on every result.** The AI now names one or two facts or steps to verify in a textbook, in notes, or with the teacher (a general reminder appears if it doesn't).
- A note under every result: "AI can make mistakes. Check the facts with your textbook or your teacher."
- A short **"AI is a helper, not a crutch"** card on a student's first visit (try it yourself first, check the AI, make it yours), also in About under "Using AI well".

### Changed
- **Feedback, not solutions.** The AI is told explicitly never to rewrite the student's work or give a finished answer, only to point out where and why and suggest one thing to try.
- The coding tool's corrected code only goes into the Word file if the student chose to reveal it.
- Word file names are plain ASCII (accents dropped, Cyrillic spelled out), e.g. `STEM-Bridge-feedback_Aygerim_2026-10-30.docx`.

---

## [0.9.0] — 2026-10-13 — Live Camera for Paper Work

### Added
- **Live camera in Photo Check.** A "Live camera" button opens a live view from a USB document camera, a webcam, or a phone camera. A student can work a problem on paper, press **Capture** (or the space bar), and add the page to the check, up to 4 pages, without taking and choosing photos. If several cameras are connected, there is a menu to pick one, and the choice is remembered on that device.
- **"Make the writing clearer"** (on by default): captured pages get an automatic contrast boost so paper looks white and pencil or pen looks dark, which helps the AI read handwriting. It leaves a flat or blank view untouched.
- Clear, friendly messages when the camera is blocked, missing, busy, or unsupported (school computers sometimes block cameras).

### Privacy
- The live video is only shown on screen: nothing is recorded or sent. Only the one frame captured is kept, in memory, as a photo. The camera is switched off when the student presses "Check the Work", closes the camera, switches tools, or leaves the tab or page.

---

## [0.8.0] — 2026-10-09 — A Friendlier, Student-First Design

### Changed
- **New look:** bright and friendly, with a light theme by default and an optional dark theme (Settings). Body text is larger and clearer, buttons are bigger, and nothing visible is smaller than about 14px.
- **System fonts only.** The page no longer downloads fonts from Google, so it loads faster, works on locked-down school networks, and makes one fewer outside request.
- **Student-first home screen:** the long introduction is gone. Students say their name, see a greeting, pick one of three big tool cards (Science Writing, Coding Helper, Photo Check) and start. The introduction and statistics moved to an **About** window for visitors and teachers.
- **Settings window** holds the light/dark choice and the "use our own AI key" option, which no longer clutters the top of the page.
- **Friendly feedback:** a cheerful headline, one clear "next step", and stars with words (Awesome, Strong, Growing, Getting started, Keep going) for each skill. The exact scores are one click away ("Show scores"). The same style is used for typed writing, coding help, and a student's own photographed work. Teachers still get numeric, editable scores and the full test marking view.
- On phones and tablets the page scrolls to the feedback by itself.
- New logo: a hexagon with an arch bridge, water, and a spark. It is also the browser-tab icon.
- Friendlier wording throughout (for example "Check my writing", "Help me with my code", "Things to look at").
- Windows (Settings, About, Dashboard) close with the Escape key or by clicking outside them.

---

## 2026-10-09 — Documentation (no version change)

### Changed
- README and research notes now state the project's status plainly (built and deployed, no classroom pilot or outcome data yet), and the roadmap is rewritten as clearly labeled goals.
- Removed two statistics that had no citation on file (a "43% fewer science specialists" figure and "54M+" students, including the "54M+" box in the page header, now "3 tools in one platform"), and removed a specific effect size that could not be matched to its source.
- Federal-policy references now cite the April 2025 executive order on AI education and NSF Dear Colleague Letter 25-036 instead of the 2023 executive order.

### Added
- `PRIVACY.md`: what data the app handles, where it goes, and what is never stored.

---

## [0.7.0] — 2026-10-03 — Test Grading with Answer Keys

### Added
- **Grade paper tests against an answer key.** In Photo Check's Teacher mode, choose "Test with answer key", pick a saved key, photograph a student's paper (up to 4 pages), and the AI marks each question against the key. It works for tests written on the printed paper and for separate answer sheets.
- **Answer keys** can be typed, or read from a photo (the AI turns it into text that the teacher checks and edits before saving). Keys support points per question, sample answers with what to look for, and "(check myself)" for questions the teacher marks personally. They are saved only in the browser on the teacher's own device.
- **Question-by-question results.** Each question shows what the student wrote, the key's answer, a mark and editable points; the total and percent update as the teacher changes points. Questions the AI wasn't sure about (handwriting, crossed-out answers) or that were left for the teacher are highlighted until the teacher reviews them.
- Saving a test logs only the percent score, with the test name and points in the Detail column. The Dashboard counts Test uses separately.
- **Teacher mode is now locked behind the PIN** (the same PIN as the Teacher Dashboard), so students on a shared device can't open saved answer keys. It re-locks when the browser tab closes, or with "Lock teacher mode".

### Security
- Too many wrong PIN guesses (10) now locks the PIN for 15 minutes for everyone, including the Dashboard, so it can't be brute-forced. The Dashboard says so when this happens.

### Changed
- Photo requests may return up to 8192 tokens, to fit a mark for every question of a long test.

---

## [0.6.0] — 2026-10-02 — Photo Check

### Added
- **Photo Check**, a third tool for handwritten work. Take a photo of a page (or choose one from the gallery), up to 4 pages per check, and the AI first writes out what it read, then scores it with the same STEM writing rubric as SciWrite AI. The "What the AI read" transcription is shown so a teacher can compare it with the paper.
- **Two ways to use it.** *Teacher grading*: enter the student's name, get an AI draft, adjust any score, then press Save to log it. *My own work*: a student photographs their own page instead of typing it, and the scores are logged automatically, like typed work.
- When the handwriting can't be read reliably, the app says so and asks for a clearer photo; unreliable scores are not logged automatically.
- Quick-pick buttons for recently graded students' names (names only, kept on that device).
- The Teacher Dashboard counts Photo uses separately.
- Photo requests carry the work's student name, so the daily limits (10 per student, 100 per class) apply to the student whose work it is.

### Privacy
- Photos are shrunk on the device (which also removes metadata such as location), sent to the AI to read, and then forgotten. They are never stored, logged, or written to the Sheet. Only names and scores are logged, as before.

### Changed
- The Apps Script proxy accepts up to 4 photos per request and checks them before counting an analysis.

---

## [0.5.0] — 2026-10-01 — Zero-Setup Default AI Access

### Added
- **Default AI connection with no API key needed.** Students just enter their name; requests go to the teacher's own Google Apps Script, which holds a Gemini key privately and calls Gemini on their behalf. The key never reaches a visitor's browser, unlike a key placed directly in the page's code, which anyone could copy via View Source.
- **"School or organization? Provide your own API key instead"** option for anyone who prefers their own Anthropic (Claude) or Gemini key. That path calls the provider directly with the visitor's own key, exactly as in 0.4.0.
- **Automatic retry and fallback for the default connection.** If Gemini reports it is overloaded or rate-limited, the script retries the main model, then switches to a lighter fallback model, instead of immediately showing the student an error.

### Changed
- Daily limits on the default connection: 10 analyses per student and 100 for the whole class per day (editable in the Apps Script). Failed attempts don't count.
- Setup bars collapse into a one-line summary once the student's name is saved (and a key, if they chose their own), with an "Edit" button to reopen them.
- The full marketing hero appears only on a browser's first visit; later visits show a condensed header with an "About this tool" button.
- The Teacher Dashboard button moved from the footer to the header so teachers can find it.
- The kindergarten–1st grade text box now shows age-appropriate placeholder text instead of the generic lab-report example.
- The request timeout for the app was raised from 30 to 45 seconds to leave room for retries.
- The default connection's response limit was raised so Gemini's hidden reasoning tokens can't crowd out the actual answer.
- Helper text, labels and input placeholders are now near-white and slightly larger so they stay readable on the dark background.

### Fixed
- The version badge, README and CHANGELOG were not updated after 0.4.0's later changes; they now match what is deployed.

---

## [0.4.0] — 2026-09-21 — Multi-Provider AI, Teacher Dashboard, and Accessibility

### Added
- **Choice of AI provider**: Anthropic (Claude) or Google Gemini, selectable via pills next to the API key field. Gemini's free tier requires no credit card, lowering the cost barrier to actually using the platform.
- **API key input**: the app previously had no way to authenticate with the AI API at all. Keys are entered by the user and stored only in the browser's own session storage, per provider — never sent anywhere but the AI provider itself.
- **Optional student usage tracking**: students enter their name once per device; every completed analysis is logged (name, timestamp, tool, assignment/language, grade, scores — never the submitted writing or code) to a Google Sheet the teacher connects themselves (see `TEACHER_SETUP.md` and `google-apps-script/Code.gs`).
- **Teacher Dashboard**: a PIN-protected in-app view showing total usage, unique students, a writing/coding breakdown, per-student summaries, and every individual submission's own scores.
- **Revision comparison**: after a student resubmits the same assignment (writing) or language/mode (coding), a "Progress Since Last Attempt" panel shows the score change for each dimension, plus an encouraging summary.
- **Read Feedback Aloud**: text-to-speech for both SciWrite AI and CodeBridge AI output, with a slower speaking rate for the youngest grades.
- **Voice input for Kindergarten–1st Grade**: a "Speak Instead of Type" button using the browser's built-in speech recognition, since this age group typically dictates rather than types or reads.
- **Guidance-first CodeBridge AI**: corrected code is now hidden behind a "try it yourself first" reveal button, and the AI is prompted to lead with hints and questions rather than handing over the fix immediately.
- `CLAUDE.md` — persistent project context for future Claude Code sessions working on this repo.
- `TEACHER_SETUP.md` — a non-technical walkthrough for connecting the optional usage-tracking Google Sheet.

### Changed
- **CodeBridge AI's grade range now starts at 6-8** (previously included K-2 and 3-5) — block-based tools like Scratch better serve younger coders, and the app now says so and points them to SciWrite AI instead. SciWrite AI continues to cover the full K-12 range.
- **SciWrite AI's "K-2" grade band split into "Kindergarten–1st Grade" and "2nd Grade"**, since a non-writing kindergartner and a 2nd grader writing full sentences need very different tools. Kindergarten–1st Grade now uses a simplified 2-dimension rubric instead of the standard 5, reflecting that this age typically dictates a short spoken observation rather than writing an essay.

### Fixed
- **The app had no authentication on its API calls at all and did not function for anyone.** Added the API key mechanism described above.
- AI-generated text was rendered into the page without escaping in most places, a real XSS risk. All AI-derived text is now escaped before display.
- Malformed or incomplete AI responses crashed the renderer with an opaque error. Responses are now validated against the expected shape before rendering, with specific, readable error messages on failure.
- API calls had no timeout and could hang indefinitely on a stalled connection. Added a 30-second timeout.
- Student-submitted text went directly into the AI prompt with no separation from instructions, a prompt-injection risk. Student input is now wrapped in tagged blocks with explicit instructions to treat it as data, not commands.
- Raw API error JSON was shown directly to students on failure. Errors are now mapped to plain-language messages for both providers.
- Google Sheets silently reinterpreted grade values like "6-8" and "9-10" as dates, corrupting the logged grade level. The logging script now forces those columns to plain text.
- The usage-tracking script assumed the header row was always row 1; if a teacher manually deleted it, the script would discard real data thinking it was the header. It now identifies the header by content, not position, and self-heals if the header is missing.
- Removed dead code (`scoreCls`, `scoreTextCls` — defined but never called).

---

## [0.3.0] — 2026-07-18 — Public Deployment & Repository Cleanup

### Added
- Live demo deployed via GitHub Pages: https://dastanramazan.github.io/STEM-Bridge-AI/

### Changed
- README corrections: fixed demo links, project structure, and roadmap dates

### Removed
- Development scaffolding script (`setup_git_history.sh`) removed from repository

### Note on earlier history
Version 0.3.0 (July 2026) is the first public release. Ideas and planning began in 2025, but no code was released then and there were no earlier released versions. This file previously listed versions 0.0.1 to 0.2.0 with dates from February 2025 to June 2026, and a research note about classroom observation at a school; those entries did not match the git history and the tool has never been used or observed in a school, so they were removed in November 2026.

---
