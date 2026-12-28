# Privacy: How STEM Bridge AI Handles Student Data

This page explains what the app does with student information, in plain
language, so teachers and schools can decide whether it fits their
situation. It describes how the software is built; it is **not** legal
advice and **not** a compliance certification (FERPA, COPPA, or any
state student-privacy law). Schools remain responsible for their own
review and for any parental consent they require.

The app has no accounts and no passwords. It collects as little as it can.

## At a glance

*The same summary is shown on the site under **Privacy** in the footer, where it can be printed.*

**For teachers and school administrators.** This is not legal advice and not a FERPA or COPPA certification. Each school decides whether this tool fits its rules.

- **What students enter.** A first name (kept in their browser, and recorded with the scores in your school's Sheet) and their writing, code, or a photo of paper work. A short feedback form for students asks three questions with faces and, if they wish, a grade band, ready-made answers to tap, a short wish typed in their own words and the name of their school; it asks for no name or email. Questions a student asks about their own feedback ("Ask about your work") go to the same AI and are not saved.
- **Where it goes.** Through your school's own Google Apps Script to the AI provider the school chose, which writes the feedback. This app does not save it. If someone chooses "Use our own AI key", their browser sends it straight to Anthropic or the provider they typed in.
- **What your school's Google Sheet records.** Name, date and time, tool, grade band, scores, the class code and assignment (if the student joined a class), a random device code, and the name of the AI model. Never the writing, code, photos, or answer keys.
- **What stays on the device.** The name, the grade chosen, last scores, a number-only fingerprint used for the progress panel, a draft of the text being typed (Science Writing and Coding Helper, deleted after 3 days), and a teacher's answer keys and class list. Photos exist only in memory while in use.
- **Accounts.** None for students. Teachers may sign in with Google; their email, name, classes, and assignments are kept in your school's Sheet.
- **The AI provider matters most.** Its terms decide what happens to submitted content and whether children may use it. The project's shared demo uses Anthropic Claude: under its [commercial terms](https://www.anthropic.com/legal/commercial-terms) Anthropic does not train models on this content, and it [normally deletes it within 30 days](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data) (longer if flagged for breaking its usage rules or required by law). Google's Gemini API [does not allow](https://ai.google.dev/gemini-api/terms) services that people under 18 are likely to use.
- **No ads, analytics, or trackers.** GitHub, which hosts the page, sees ordinary visit logs such as IP addresses.
- **Before using it with students.** Use a paid or district-approved AI key. Get any consent your school requires, especially for students under 13. Photograph only the page: no faces, and cover names. Delete Sheet rows when you no longer need them.
- **Deleting data.** Delete the rows in your Sheet. Clear the browser's site data. For anything an AI provider received, follow that provider's deletion process.

The details follow.


## What is collected and where it goes

| What | Where it goes | Kept? |
|---|---|---|
| **Student name** (typed once on the device) | Saved in that browser (`localStorage`) so it doesn't have to be retyped | Until the browser data is cleared, or someone presses "Not you? Click here" |
| **Usage record** after each completed analysis: date and time, name, tool, short detail (assignment type or language, or a test's name and points), grade band, scores, and, if the student joined a class, the class code and the id of the assignment they started, and the name of the AI model that answered (not personal information) | The teacher's own Google Sheet, through the teacher's own Google Apps Script | Until the teacher deletes the rows. **Never** the writing, code, answers, or photos |
| **Typed writing or code** | Sent to an AI service to be analyzed (see "AI services" below) | Not stored by this app or logged in the Sheet |
| **Chosen helper character** (shape, colour, extra) | Saved only in that browser (`localStorage`); never sent or logged | Until the browser data is cleared, or someone presses "Not you?" |
| **Draft of the typed writing or code** | Saved only in that browser (`localStorage`), one per box and student name, so a refresh or a restarted device does not lose the text. Never sent anywhere or logged | Deleted after 3 days, when the student presses "Clear", or when someone presses "Not you?" (which removes every draft on the device) |
| **Live camera view** | Shown on the screen only. The video is not recorded or sent anywhere; only the single frame captured when the student presses Capture is kept, and it is treated as a photo (next row). The camera is switched off when the student is done | Never stored |
| **Photos of paper work or answer keys** | Shrunk and re-encoded in the browser (which also removes location and other metadata), then sent to the AI service to be read | Held in the page's memory only while in use, discarded when cleared, saved, or the page is closed. Never stored by this app or logged |
| **A Word file of the student's feedback** (when the student presses "Save as Word") | Built in the browser and saved to the student's own device. It is never sent anywhere. It contains the feedback, the student's name, and, if the student leaves the box ticked, their own writing or code (or, for a photo, the text the AI read from it). The student chooses where it goes next | Wherever the student saves it |
| **A stack of tests** (Teacher mode) | The photos are sent to the AI one test at a time with the answer key. The student names a teacher types are not sent to the AI | Photos, answers and marks stay in the open page only. When the teacher saves, the Sheet gets the name, percent and points of each test, never answers or photos |
| **Exit tickets** (teachers) | Photos of students' short answers, the teacher's question and notes, and the text the AI read are sent to the same AI service to sort the answers and draft a plan. The page asks for no names and asks the teacher to cover them. Nothing is logged in the Sheet | In the page's memory only, gone when the page is closed or a new stack is started. Never stored by this app |
| **Saved answer keys** (Teacher mode) | Saved only in the teacher's own browser (`localStorage`); never in the Sheet or on any server | Until the teacher deletes them or clears the browser |
| **Scores from the last attempt** (to show progress) a numeric **fingerprint** of the last text (hash numbers of three-word groups, from which the text cannot be read back; used only to tell a revision from a different piece of work), and, for an assignment set to "show the fix after 2 tries", **how many times the student has checked their code** | The same browser (`localStorage`), numbers only; never sent anywhere | Until the browser data is cleared |
| **Ask about your work** (questions about one's own feedback) | The student's question, the work and the feedback are sent to the same AI as the check, to answer it. Nothing of the conversation is saved, logged or shown to the teacher; it exists only on the page until the next result. The school's script counts questions (for its daily limits) without their text. |
| **Student feedback form** (optional) | Three answers (a face each) and, if the student chooses, a grade band and ready-made answers from a fixed list, a short wish of up to 200 characters in their own words (emails, links and phone numbers are removed; names and addresses cannot be recognized, so the project should read and delete them), and, if the student types it, the name of their school; the page's random device code is used only to limit how often one device can send and is not stored. No name or email is asked for. It goes to the project's own script (a **StudentFeedback** tab), never to a school's script. A card at the bottom of the page offers it, once, after about two minutes and only after a real result. Only the time the card was last shown (or that a form was opened or sent) is kept on the device. |
| **"Was this feedback helpful?"** (optional, one click under a result) | Which tool gave the result (Science Writing, Coding Helper, Photo Check or test grading), 👍 or 👎, and the app version. No name, no text, nothing about the work. The page's random device code is used only to limit how often one device can send and is not stored. It goes to the project's own script (a **QuickRatings** tab), never to a school's script. It never appears on the sample or after an error | In the project team's Sheet until they delete it |
| **Feedback form** (optional, for adults) | Answers to five quick questions, an optional comment, and, in the fuller form, optionally the person's name, role, school or organization, state, email (so feedback can be checked; the email is never shown publicly; name and organization are needed only to be quoted by name, and name and email only to be asked about a letter) and what they tried; two tick boxes for quoting the comment without a name and with a name and organization; an optional permission to email them about a short letter; the random device code (to limit repeats), and the app version. It is sent to the STEM Bridge AI project team's own Google Sheet, not to a school's script. The form asks people not to write student names or student work, and students are asked to leave it to their teacher | In the project team's Sheet until they delete it; a note in the browser remembers that feedback was sent today |
| **School registration** (optional, for teachers and school staff) | After a teacher connects a school, a card asks whether they want to tell the project where the tools are used. If they do: school name, city, state, number of teachers, grade bands, tools planned, role, an optional contact email (used only to follow up about the project, never shared), a yes/no choice about whether the school's name and state may be named in public reports, a random registration code kept in that browser, and the app version. It goes to the STEM Bridge AI project team's own Google Sheet (a "Schools" tab), never to a school's script. It never includes student names, scores, writing, code, photos, AI keys, PINs, or the school's Web app address. It never affects how the tools work. To have a registration deleted, email dastanramazan@gmail.com | In the project team's Sheet until they delete it; the browser remembers only the registration code, the answers, and that the card was answered |
| **School connection** | The website remembers a school's Web app address in the browser so it can send a student's name, scores, and requests to that school's own script. Before a student connects through a link, the page asks the school's script who it is (a public reply with the school's name and version) and asks the student to confirm; nothing else is sent before that | In the browser until the user disconnects or clears site data |
| **Teacher accounts** (optional) | A teacher signs in with Google. The school's Apps Script checks Google's sign-in token and stores, in the school's own Google Sheet, the teacher's email and name, the classes and assignments they create (names, instructions, due dates, help level), and class codes. A signed-in teacher can see the usage records of their own classes grouped by assignment (names, tries and scores; never the work itself). Google's sign-in script is loaded only when a teacher opens the Teacher area, so Google sees that visit; students never load it. The sign-in token is held in the page's memory only and is never stored | In the school's Sheet until the school deletes it; the token ends when the page closes |
| **Class membership** (optional) | A student who types a class code or opens a class link is shown the class name and asked to confirm. The school's script answers with the class name and its open assignments (titles, instructions, due dates); it never sends a teacher's email or name or anything about other students. The class code and name are then remembered in that browser | In the browser until the student presses "Leave class", the teacher closes the class, or the browser data is cleared |
| **Device code** | A short random code (like `K7M2`) that each browser makes for itself the first time it logs a result. It is saved in that browser, sent with the usage record, and shown to the teacher next to the name, so a teacher can tell devices apart when anyone can type any name. It is shown to the student in Settings. It is not derived from the person, the IP address, or the device's model or location, and it is a hint rather than proof (a shared computer has one code for everyone, and clearing the browser makes a new one) | In the teacher's Sheet with the usage record; in the student's browser until its data is cleared |
| **Class list** (optional, in the Teacher Dashboard) | The teacher types or pastes student names so the dashboard can show who has not started and flag names that are not on the list. If the teacher matches a typed name to a student, that match is kept too | Only in the teacher's own browser; never sent anywhere |
| **Lesson drafts** (optional, in the Teacher Dashboard) | The topic a teacher types, with the grade and the skill, goes to the school's AI to write a draft. No student name, score or work is sent | The draft stays in the open page until it is reloaded or closed; the site does not save it |
| **Daily-limit counters** | The teacher's Apps Script keeps a count per day for each lowercase name together with the random device code, for each device code, for each class code (only real classes), and for the school | Only in the school's script; old days are deleted automatically |
| **The visitor's own API key**, if they choose to use one | The browser's `sessionStorage`, for that tab only; sent only to that key's AI provider | Gone when the tab closes |

Small settings (like whether the intro banner was seen) are also saved in
the browser. They contain no student information.

## AI services

- **Default connection.** The browser sends the request to the teacher's own
  Google Apps Script, which forwards it to the AI provider the school chose in
  its Sheet menu (Anthropic Claude, Google Gemini, OpenAI, OpenRouter, Groq,
  Mistral, or another OpenAI-style service), using a key that only the
  school's script holds. The script does not save what it forwards. The
  project's own shared demo connection uses Anthropic Claude. When a school's
  provider is not Gemini, the page's Privacy window names it.
- **"Use our own AI key" (Settings).** The browser sends the request directly to
  Anthropic (Claude) or any other provider the visitor chose by address
  (an OpenAI-style service), with the key the visitor entered. The key stays in that
  browser tab's session memory; only the provider's address and model name are
  remembered on the device.
- Whatever is sent is then governed by that provider's terms. For real student work,
  especially photos, use a provider your school has approved and whose terms allow
  children. Google's Gemini API does not.
- **Children under 13.** Laws such as COPPA apply to their personal information. Before students
  use the tool, a school should get the parental consent or district approval its rules require.

## Other services the page contacts

- **GitHub Pages** hosts the page, so GitHub sees ordinary visit logs (such as IP addresses). The page uses only your device's own fonts, so no fonts are downloaded from anywhere else.
- There are no analytics, advertising, or tracking scripts.

## Who can see the usage Sheet

Only whoever the teacher shares it with. The in-app **Teacher Dashboard**
and **Teacher mode** are protected by a PIN that is checked inside the
teacher's script, and repeated wrong guesses lock the PIN for 15 minutes.
Teacher mode is a screen in the page, not strong security: don't leave a
device with saved answer keys unlocked.

## Recommendations for schools

- Get any consent your school or district requires before students use the tool, especially for students under 13.
- Ask students to photograph only the page: no faces, and cover the student's name if possible.
- Use a paid or district-approved AI provider for real student work.
- Delete usage rows from the Sheet when they are no longer needed.

## Deleting data

- **Usage records:** delete the rows in the teacher's Google Sheet.
- **A device's saved name, keys, and last scores:** clear the browser's site data for the app.
- **Anything an AI provider received:** follow that provider's own data-deletion process.

Questions: dastanramazan@gmail.com
