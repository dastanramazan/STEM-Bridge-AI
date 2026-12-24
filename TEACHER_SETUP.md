# Teacher Setup: Free Default AI Access, Usage Tracking & Dashboard

The same one script does two jobs, both optional but recommended for a
class trial:

1. **Lets the app work with no setup for students** — a default AI
   connection (Google Gemini's free tier) so nobody needs their own API
   key. Your key is only ever stored inside this script, never sent to
   student browsers.
2. **Usage tracking** — keeps track of which students are using the app
   and how they're doing, without ever storing their actual writing or code.

Both are off until you complete this setup. It takes about 10 minutes,
one time, and needs no coding.

## Quick start (about 10 minutes, no code to edit)

You need a Google account. You do **not** need to edit any code or touch GitHub.

**1. Make your own copy of the template Sheet.** Open
[this link](https://docs.google.com/spreadsheets/d/1kGlSMgEycuroARFcetE91p96vbfl7gdmGoeFyMIlStY/copy)
(also the **Make my copy** button in ⚙️ Settings → For teachers: set up my school on the website) and click
**Make a copy**. The copy goes to your own Google Drive and already contains the script, with no PIN, key or data.

**2. Set your PIN and AI key.** In your copy, reload the page. A new menu
**STEM Bridge AI** appears at the top. Click **STEM Bridge AI → Set up / check
my setup**. Google will ask you to approve permissions the first time (click
**Advanced → Go to … (unsafe)**: this is your own copy). In the form:
- type your school's name (students see it when they connect),
- choose a **teacher PIN** (4 or more characters, no spaces),
- choose your **AI provider** from the list (Google Gemini, Anthropic Claude, OpenAI, OpenRouter,
  Groq, Mistral, or Other) and paste its **key**. The form shows where to get the key. Google Gemini
  is the only one with a free key and no credit card: [aistudio.google.com/apikey](https://aistudio.google.com/apikey)
  (sign in, click *Create API key*).

Click **Save**. The form tells you whether the key works. Your PIN and key are
saved privately in the script, not in the code.

**3. Publish it.** In the Sheet click **Extensions → Apps Script**, then
**Deploy → New deployment**, the gear icon, **Web app**. Set **Execute as: Me**
and **Who has access: Anyone**, click **Deploy**, approve the permissions, and
copy the **Web app URL** (it ends in `/exec`).

**4. Connect the website.** Open the STEM Bridge AI website on your computer, click
**⚙️ Settings → 🏫 For teachers: set up my school**, paste the Web app URL, and click
**Check and connect**. It confirms your school's name and checks that everything is set up.

**Want to try it with a class first?** See the [45-minute lesson page](lesson.html) (on the website: `lesson.html`): a lesson plan, two diagrams, and what to do if something goes wrong.

**Optional: tell the project you are using it.** After **Check and connect**, a small card asks if you want to register your school (school, city, state, how many teachers, grades, tools, your role, an optional email, and whether the school's name and state may be named in project reports). It is optional, it never affects how the tools work, and it never includes student information. Click **No thanks** and it will not come back by itself; you can still use **Register my school** in Settings later.

**Student mode.** A device that opens your class or student link, or joins a class with its code,
becomes a *student device*: it shows only the learning tools and the class name, without Settings,
the teacher area or the AI choice. To use your own tools on such a device, click **For teachers** at
the bottom and type your teacher PIN: teacher mode opens in that browser tab only, and **Exit teacher
mode** returns to the student view. To make it an ordinary device again, open teacher mode, then
**⚙️ Settings → Turn off student mode on this device**. This is a convenience, not security; your
results and dashboard are still protected by the PIN in your script.

**5. Give students the link.** After connecting, the same place shows a **link for
your students**. Copy it and share it (on the board, by email, or in Google Classroom).
When a student opens it, they are asked once to confirm they are connecting to your
school. Their names and scores go to your Sheet, and your PIN opens the Teacher Dashboard.

That's it. Later updates: if the website says your script is out of date, open
**Extensions → Apps Script**, replace the code with the newest `Code.gs`, then
**Deploy → Manage deployments → ✏️ → New version → Deploy**. Your PIN, key and data stay.

### For the project owner: the students' feedback form

The website offers a short anonymous feedback form for students (three faces and an optional school
name) and a card at the bottom of the page that asks once, after about two minutes, for feedback from an
adult or a student. The answers go to the **project's own script** (never a school's), into a
**StudentFeedback** tab that the script makes itself. To switch the student form on, paste the newest
`Code.gs` (version 0.22.0 or later) into the project's script and deploy a **New version**; the page then
sees `student_feedback` in `?action=info`. Until then the card offers only the adult form.

### For the project owner: build the template once

1. Create a new Google Sheet named "STEM Bridge AI: school template".
2. **Extensions → Apps Script**, delete the starter code, paste in the whole of
   `google-apps-script/Code.gs`, and save. Do **not** type a PIN or a key anywhere.
3. Set `GOOGLE_CLIENT_ID` near the top of the teacher section to the project's public
   Google client ID if you have created one (see "Optional: teacher sign-in" below).
4. Click **Share → General access → Anyone with the link → Viewer**. Copy the link and
   change the end of it from `/edit…` to `/copy`. That is the template link to give schools.
5. Put the same `/copy` link in `index.html` as `TEMPLATE_COPY_URL` so the website
   can show a "Make your own copy" button.
6. Whenever `Code.gs` changes, paste the new version into the template too.

**Reading the school registrations (project owner).** Schools that register send their answers to *your own* default script (the one the website uses when no school is connected), not to the school's script. For this to work, paste the newest `Code.gs` into that script and deploy a **New version** (Extensions → Apps Script → Deploy → Manage deployments → ✏️ → New version). Until you do, the website does not show the registration card at all, because your script has to say it can take registrations. Registrations appear in a tab called **Schools** in that Sheet (it is created on the first one) with the columns Timestamp, SchoolName, City, State, Teachers, Grades, Tools, Role, ContactEmail, PublicOK, RegistrationId, PageVersion. The same device registering again updates its row (same RegistrationId) instead of adding another. Name a school or state publicly only where **PublicOK** is `yes`. At most 200 registrations are accepted per day. Only real registrations are evidence of use: never add rows yourself to make the list look longer.

## Manual setup (the older method, still works)

If you prefer to paste the code yourself and keep your PIN and key in the script
(or you have no template link), follow these steps.

## What this does

- Students see the app work immediately — no API key required, no signup.
  Under ⚙️ Settings, "Use our own AI key instead of the free shared one"
  lets anyone who prefers to use their own key do so.
- Each student types their name once (remembered on their device after that).
- Every time a student completes an analysis, the app records: their name,
  the date/time, which tool they used, and their scores — nothing else.
  The actual writing or code is never sent here.
- You get a private Google Sheet with every entry as a row.
- A **📊 Teacher Dashboard** button appears in the app, protected by a PIN
  you choose, showing total usage, unique students, and per-student stats.

## Step 1: Create the Google Sheet

1. Go to [sheets.google.com](https://sheets.google.com) and create a new,
   blank spreadsheet. Name it anything you like (e.g. "STEM Bridge AI Usage").

## Step 2: Add the script

1. In your new Sheet, click **Extensions → Apps Script**.
2. Delete any starter code you see in the editor.
3. Open [`google-apps-script/Code.gs`](google-apps-script/Code.gs) from this
   project, copy its entire contents, and paste it into the Apps Script editor.
4. Near the top of the script, find this line:
   ```
   const PIN = 'change-me-1234';
   ```
   Change `'change-me-1234'` to a PIN only you know. This is the PIN you'll
   type into the Teacher Dashboard later — pick something students won't guess.
5. Just below it, find this line:
   ```
   const GEMINI_API_KEY = 'paste-your-gemini-api-key-here';
   ```
   Get a free key from [aistudio.google.com/apikey](https://aistudio.google.com/apikey)
   (no credit card needed — sign in with any Google account, click
   "Create API Key") and paste it in between the quotes. This key stays
   inside the script — it's never sent to student browsers, and students
   never need one of their own to use the app.
6. Click the **Save** icon (or press Ctrl+S / Cmd+S).

### Choosing the AI provider

Nothing in the code ties your school to one AI. In the Sheet menu **STEM Bridge AI → Set up /
check my setup**, the **AI provider** list has Google Gemini, Anthropic Claude, OpenAI,
OpenRouter, Groq and Mistral: pick one and paste its key; the address and a suggested model are
filled in (change the model only if your provider says so). **Other** takes any service that
accepts OpenAI-style chat requests (Azure OpenAI's v1 address, Together, a district gateway…):
fill in its address, model name and key. To switch later, pick another provider and paste its key.

- For **Other**, the address starts with `https://`, has a real host name, no port, and is reachable
  from the internet (your script calls it from Google's servers, so a computer or model
  inside your school network will not work). Example: `https://api.openai.com/v1`.
- The form makes one tiny test request (no student content) and refuses a provider
  that rejects the address, model or key. The key is stored only in the script and is
  never shown again; leave the key box empty to keep it. Choosing **Google Gemini**
  and saving removes the other provider's settings.
- The provider's answers must be JSON when the tool asks for it, and weaker models do
  this less reliably. Photo Check needs a model that can read photos.
- The same kind of provider can also be chosen by any visitor on the website:
  **⚙️ Settings → Use our own AI key → Other provider** (address, model name and key; the key stays
  in that browser tab). That calls the provider straight from the web page, and some providers
  do not allow that; the school Sheet menu above always works.
- Student writing is sent to this provider, so read its terms first. The page's
  Privacy window then names your provider (its host and model) instead of Gemini.
- Results from a different model are not comparable with the project's own checks of
  the writing rubric, which have not been done for any provider yet.

## Step 3: Deploy it as a Web App

1. Click **Deploy → New deployment**.
2. Click the gear icon next to "Select type" and choose **Web app**.
3. Set:
   - **Execute as:** Me
   - **Who has access:** Anyone
4. Click **Deploy**.
5. The first time, Google will ask you to authorize the script — click
   through the permission prompts (you may see an "unverified app"
   warning since this is your own personal script; click **Advanced →
   Go to (your project name)** to proceed).
6. Copy the **Web app URL** it gives you. It looks like:
   `https://script.google.com/macros/s/XXXXXXXXXXXX/exec`

## Step 4: Connect it to STEM Bridge AI

1. Open `index.html` in this project (on GitHub, click the file, then the
   pencil ✏️ "Edit" icon — no need to install anything).
2. Find this line (use Ctrl+F / Cmd+F to search for `LOG_ENDPOINT`):
   ```js
   const LOG_ENDPOINT = ''; // paste your Google Apps Script Web App URL here to enable tracking
   ```
3. Paste your Web App URL between the quotes:
   ```js
   const LOG_ENDPOINT = 'https://script.google.com/macros/s/XXXXXXXXXXXX/exec';
   ```
4. Save/commit the change. If you're using GitHub Pages, the live site
   updates automatically within a minute or two.

## Step 5: Try it out

1. Open the live app, enter a name, and run one analysis (writing or coding)
   — no API key needed, since it now uses your default Gemini connection.
2. Check your Google Sheet — a new row should appear in a tab called "Log".
3. In the app, click **📊 Teacher Dashboard**, enter the PIN you set in
   Step 2, and confirm you see your test entry.

## Optional: teacher sign-in (classes and assignments)

This lets teachers sign in with Google, create classes and assignments, and
(in later steps) use their own rubrics. Everything is stored in your own
Google Sheet. It stays switched off until you do the two parts below.

**Part A: once for the whole project (done by the project owner).** Create
the project's public Google sign-in "client ID". Google's menus change names
from time to time, so look for the closest match.
1. Go to [console.cloud.google.com](https://console.cloud.google.com), sign in,
   and create a project (for example "STEM Bridge AI").
2. Open **APIs & Services → OAuth consent screen** (it may be called "Google
   Auth Platform"). Choose **External**, give the app a name and your support
   email, keep the basic scopes (email, profile, openid), and **publish** the
   app so any Google account can sign in.
3. Open **Credentials → Create credentials → OAuth client ID**. Choose
   **Web application**. Under **Authorized JavaScript origins** add the
   address of the web page, for example `https://dastanramazan.github.io`
   (only the address, no path). Leave redirect addresses empty. Create it
   and copy the **Client ID** (it ends in `.apps.googleusercontent.com`).
4. Put the Client ID in `index.html` (the `GOOGLE_CLIENT_ID` line) and
   publish. The Client ID is not a secret; it is also visible in the page.

**Part B: for each school or teacher's own script.**
1. In your Apps Script, set `GOOGLE_CLIENT_ID` (near the top of the teacher
   section) to the same Client ID.
2. Optional: to let everyone with a school Google account sign in as a
   teacher, set `ALLOWED_TEACHER_DOMAINS` to your school's domain, for
   example `['myschool.org']`. Otherwise only people you add by email can sign in.
3. Save, then **Deploy → Manage deployments → ✏️ → New version → Deploy**.
   Google may ask you to approve one more permission (to see your email
   address). That is expected.
4. Open the app, click **📊 Teacher → Open the teacher area**, and sign in
   with the Google account that owns the script. You become the
   **administrator**. Use the **Teachers** tab to add colleagues by email.
5. Create a class. You get a class code and a link to share with students.

A Google account that is not on your list is refused. Teachers see only
their own classes and assignments. The Sheet gains three tabs (Teachers,
Classes, Assignments); never put student work in them.

## Reading the feedback people send (project owner)

When teachers or other adults use **💬 Rate this tool** on the website (at the bottom of the page, in About,
or after a 👍/👎 under a result), their answers
arrive in a **Feedback** tab of the Sheet that belongs to the project's own script
(the one the website uses by default). Columns: Timestamp, Role, Useful, Easy, AIQuality
(1 to 5), WouldUse (yes, maybe, no), Comment, MayQuote (whether the comment may be quoted
without a name), Contact (email, only if they gave one), Device, PageVersion. The ratings
are numbers, so you can average them with `=AVERAGE(C2:C)`. This needs the latest
`Code.gs` in that script (paste it in, keep your PIN and key, and deploy a New version).
Only quote a comment where MayQuote is `yes`, and keep the original rows with their dates.
Name, organization, state and email are optional in the form, so many rows will have them empty.

The one-click **Was this feedback helpful?** under each real result goes to a **QuickRatings** tab of the
same Sheet: Timestamp, Tool (writing, coding, photo or test), Helpful (1 for 👍, 0 for 👎) and PageVersion.
`=AVERAGE(C2:C)` gives the share of 👍. It needs `Code.gs` 0.24.0 or later in the project's script
(deploy a **New version**); until then the buttons stay hidden.
Schools with their own script do not need to do anything for this.

## If answers are slow or "time out"

The AI sometimes takes a while, especially for code, and Google's free AI tier can be
busy. The website waits up to 75 seconds and says "Still working" after 20. To see what
happened, open your Sheet, then **Extensions → Apps Script → Executions** (the list icon),
click the run that matches the time, and look at its log. For each answer it records
`totalMs` (how long in all), `attempts` (each model tried, the status Google returned,
and how many milliseconds it took) and the size of the request. A 503 means Google was
overloaded; a long `ms` on a status 200 means the AI thought for a long time (a shorter
question is faster). It never records what the student wrote.

## Good to know

- **No submitted writing or code is ever stored** — only names,
  timestamps, tool used, and scores are logged. (Details of what goes
  where are in [PRIVACY.md](PRIVACY.md).)
- **Your AI key never reaches a student's browser.** It lives only
  inside the Apps Script; the app talks to your script, and your script
  talks to Gemini. This is meaningfully safer than putting a key directly
  in the app's code, where anyone could view the page source and copy it.
- The Web App URL itself is still not secret (like a Google Form link —
  anyone with it could technically submit requests through it, using your
  free Gemini quota), but they can't extract your actual key from it to
  use anywhere else, and you can always add stricter checks in the script
  or just regenerate your key if you ever see unexpected usage. The
  **Dashboard's PIN check happens inside the script itself**, not in the
  page's visible code, so a student can't bypass it by viewing the page
  source.
- **Busy signals are handled for you.** Google's free Gemini tier is
  sometimes overloaded. When that happens, your script quietly retries,
  then switches to a lighter backup model, before ever showing a student
  an error. During a busy spell a response can take a few seconds longer.
  If the backup model is busy too, the student sees a plain "AI service
  is busy, try again" message.
- **Photo Check and student privacy.** Photo Check sends a photo of a
  student's page to Google's Gemini to be read. The app never stores or
  logs the photo (only the name and scores go to your Sheet), but the
  photo does pass through Google. As far as we know, Google's free Gemini
  tier may use submitted content to improve its products and the paid tier
  does not — check Google's current Gemini API terms yourself. **Before
  photographing real student work, switch your Gemini key to a paid
  billing plan** (aistudio.google.com/apikey → set up billing) and set a
  budget alert. Ask people to photograph only the page, with no faces, and
  to cover the student's name when possible, and check your school's
  student-privacy policy first.
- **A stack of tests.** In Photo Check's Teacher mode choose **A stack of
  tests**, the answer key and the pages in each test (1 to 3). Photograph
  the tests one after another, or choose all the photos at once, in the
  order of your stack, and type each student's name (or fill them in from
  your class list). The AI marks the tests one by one. Open every test
  marked 👀, correct any points, then save all the results or copy the
  table for your gradebook. You also see which questions the class missed
  most. Up to 40 tests fit in a stack. Keep the tab open until you save:
  nothing is kept after you close it. **Each test uses one check** of the
  daily limits (by default 50 for a computer and 100 for a school); you can
  change them in the Set up form.
- **Teacher mode and answer keys.** Photo Check's Teacher mode asks for
  the same PIN as your Dashboard. Answer keys you save are stored only in
  that browser on your device, never in the Sheet or on a server. The PIN
  screen keeps students from wandering into Teacher mode on a shared
  device; it isn't strong security, so don't leave a device with saved
  keys logged in. After 10 wrong PIN guesses the PIN stops working for 15
  minutes (for you too) to prevent guessing. Only a test's percent score
  is logged, with its name and points in the Detail column — never the
  answers.
- **Live camera and document cameras.** Photo Check's "Live camera"
  button shows a live view from any camera the computer can see. A USB
  document camera (the kind on a flexible arm that looks down at the desk)
  shows up as an ordinary webcam, so just plug it in, open Live camera, and
  allow the camera when the browser asks. If several cameras are connected
  there is a menu to pick one. The student presses **Capture** (or the
  space bar) for each page; the camera switches off when they press
  "Check the Work", leave the tool, or switch tabs. On school-managed
  Chromebooks an administrator can block cameras; if the browser says the
  camera is blocked, ask your tech helper to allow it for this site.
- **My class.** The Teacher Dashboard opens with this view. At the top is
  a plan for tomorrow: a 5-minute warm-up for the skill to work on, up to
  three students to sit with and a question to ask each, and who has not
  started. The warm-ups and questions are written into the page, not by the
  AI. Below it, the view counts from the usage log who has checked their
  work and who checked again, which skill is lowest for most students, and
  how that skill has gone over the last six weeks. Choose
  the period, the work and, if students joined with a class code, the class.
  Paste your class list there to see who has not started; a first name is
  matched to the list when only one student has it, and you can match the
  rest by hand. The scores come from the AI and have not been checked
  against teachers' scores: use them to decide whom to talk to, not as grades.
- **Plan from this.** Under "My class", type a topic and choose a 5-minute
  warm-up, a 45-minute lesson plan or a follow-up assignment. The AI writes
  a draft for the skill the class needs most (you can change it); edit it,
  then copy, print or save it as Word. Check the facts and materials before
  class. Only the topic, grade and skill are sent to the AI, so do not type
  student names. Each draft counts toward the daily limits.
- **Telling people apart (device codes).** Anyone can type any name, so
  each logged result also carries a **device code**: a short random code
  (like `K7M2`) made by that browser. It appears in the Sheet's **Device**
  column (column K; type `Device` in K1 if you want a heading) and in the
  Teacher Dashboard next to each name. The dashboard flags a name used from
  several devices, a device used with several names, and, if you paste your
  class list under "Class list" in the dashboard, names that are not on it.
  It is a hint, not proof: a shared school computer has one code for all
  its users, and clearing the browser's data makes a new code. Students can
  see their own code in ⚙️ Settings. The class list is saved only in your
  browser. This needs the latest `Code.gs` (paste it in and deploy a New
  version); older rows simply show a dash.
- **Photo Check needs the updated script.** After updating the app, paste
  the latest `Code.gs` into Apps Script (keeping your PIN and key) and
  deploy a **New version**, otherwise photos are ignored by the old script.
- **Daily limits protect your free quota.** On the default connection, by
  default, each student can run 10 checks a day (a student is a name on a
  device, so two students called Maria on different computers do not share
  one allowance), one computer 50, one class 100 (a class is a code made in
  the teacher area), and the whole school 100. The first limit reached stops
  the request, and the message says which one. Change the four numbers in
  the Sheet menu **STEM Bridge AI → Set up / check my setup**, under *Daily
  limits* (an empty box keeps the saved number, 0 restores the standard
  one). Your AI key also has its own spending limit at Google, which still
  applies: if you raise the numbers, raise that limit too. Only successful
  checks count, and counters reset every midnight in the script's time
  zone. Anyone using their own API key is not limited.
- **Questions have their own limit.** Under a result, students can ask up to 5
  questions about their own feedback (*Ask about your work*). These are counted
  apart from checks, so they never use up a student's checks: by default 7 a day
  per student, 35 per computer and 300 for the whole school. Change the
  per-student and whole-school numbers in the same *Daily limits* section. Nothing
  of the conversation is saved, and you will not see the questions. This needs
  script 0.23.0 or later.
- **The website no longer needs editing.** The older method asked you to change `LOG_ENDPOINT` in `index.html` on GitHub. With the Quick start you paste your Web app URL in ⚙️ Settings instead, and the website remembers it on that device. Students get a link that carries your school's address.
- If `LOG_ENDPOINT` is left blank, both the default AI connection and
  usage tracking are disabled — students would need to provide their own
  API key in ⚙️ Settings to use the app at all.
- Leaving "Use our own AI key instead of the free shared one" (in ⚙️ Settings)
  unchecked always uses your default Gemini connection —
  checking it switches to whatever provider/key the visitor enters.
- You can reset a student's remembered name from their device using the
  "Not you? Click here." link next to the name field (useful for shared
  devices).
