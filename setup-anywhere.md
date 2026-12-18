# Run the labs on your own computer

PP-06 No-Code Agentic AI · Setup guide · about 30 minutes, once

> The labs were written for the class workspace. This guide gives you the same thing on your own laptop, so you can do the labs at home, on a trip, or after the course. Do it once. After that, starting Langflow takes two commands.

**Your instructor fills in this section.**

- Langflow version to install: **[VERSION, for example 1.14.1]**
- Model key: **[EACH STUDENT MAKES THEIR OWN / THE CLASS KEY IS …]**
- If you get stuck, ask: **[WHO TO ASK FOR HELP]**

---

## 1. What you need

| Item | Details |
|---|---|
| A computer | Mac, Windows or Linux, with about 3 GB free disk space and 8 GB memory. |
| Python | Version **3.11, 3.12 or 3.13**. Not 3.10 or older, and not 3.14 or newer: the install fails on those. 3.12 is the safest choice. Step 2 shows how to install it. |
| Internet | For the install and for the AI model. |
| An OpenRouter account and a card | Gives you a key so Langflow can use the class AI model. A small credit is enough. Step 3. |
| The course kit | The `CourseKit` folder from your instructor. Unzip it somewhere you can find it, for example your Desktop. |

---

## 2. Install Python

Python is the language Langflow is written in. You need version **3.11, 3.12 or 3.13**. Python 3.12 is the safest choice.

Open a terminal first: on a Mac it is **Terminal** (press Cmd+Space, type Terminal); on Windows it is **PowerShell** (press the Windows key, type PowerShell).

### Mac

Check what you have:

```bash
python3 --version
```

A Mac often shows 3.9, which is **too old**. If you see 3.11, 3.12 or 3.13, go to step 3. Otherwise install 3.12 one of two ways:

1. **Installer (easiest):** go to [python.org/downloads](https://www.python.org/downloads/), open the list of releases, pick the latest **3.12.x**, download the **macOS installer**, open it, and click Continue until it finishes.
2. **Homebrew** (if you already use it): `brew install python@3.12`

Close the terminal, open a new one, and check:

```bash
python3.12 --version
```

It should print `Python 3.12.x`. From here on, type `python3.12` wherever this guide says Python.

### Linux (Ubuntu or Debian)

```bash
sudo apt update
sudo apt install python3.12 python3.12-venv python3-pip
python3.12 --version
```

### Windows

1. Go to [python.org/downloads/windows](https://www.python.org/downloads/windows/) and download the **Windows installer (64-bit)** for the latest **3.12.x**.
2. Open it. On the first screen, **tick "Add python.exe to PATH"**, then click **Install Now**.
3. When it finishes, close PowerShell, open a new one, and check:

```powershell
python --version
```

It should print `Python 3.12.x`.

- If it opens the Microsoft Store instead, or prints an older version, try `py -3.12 --version`. If that works, type `py -3.12` wherever this guide says `python` in the commands that create the virtual environment.
- To stop the Store window opening: Settings ▸ Apps ▸ Advanced app settings ▸ App execution aliases ▸ turn off the two "python" entries.

---

## 3. Get your model key (API key)

An API key is a long secret password that lets a program use an AI model and bills your account. Langflow needs one. The labs use the model `~google/gemini-flash-latest` through OpenRouter.

**Your instructor chooses one:** (a) you make your own key, steps below; or (b) you are given a key. For (b), skip to "Save the key", and use the key you were given.

### Make your own key

1. Go to [openrouter.ai](https://openrouter.ai) and choose **Sign in** ▸ create an account with your email.
2. Open **Settings** ▸ **Credits** and add a small amount of credit with a card. The labs use very little. Credit is what the model uses up: with none, the Agent returns an error.
3. Open **Settings** ▸ **Keys** ▸ **Create API Key**.
4. Fill in the form:
   - **Name:** `pp06`
   - **Credit limit:** a small cap, for example 5 dollars. When the key reaches it, it stops working. This protects you if the key leaks.
   - **Expiry** (if offered): a date after the course ends.
5. Click **Create**. **Copy the key now.** It is shown once and can't be shown again.

### Save the key

- Paste it into a password manager, or a note only you can open. Not into email, chat, a shared document or a screenshot.
- You will paste it into Langflow in step 6.

### Check or change a key later

- See use and remaining limit: openrouter.ai ▸ **Keys**.
- **Lost it, or think it leaked:** on the Keys page, delete it, make a new one, and paste the new one into Langflow (step 6). Deleting the key in Langflow alone does not stop the old key working.
- When the course is over: delete the key.

### Other providers (optional)

Langflow also works with other model providers. The labs are written for the OpenRouter model, so use these only if your instructor says so. Each gives you a key the same way: sign up, add credit, create a key, copy it once.

| Provider | Where |
|---|---|
| Anthropic (Claude) | console.anthropic.com ▸ API Keys |
| OpenAI | platform.openai.com ▸ API keys |
| Google (Gemini) | aistudio.google.com ▸ Get API key |

> **Keep the key private.** Anyone who has it can spend your credit. Don't share an exported flow that has it inside. If it leaks, delete it on the Keys page and make a new one.

---

## 4. Set up a virtual environment and install Langflow

> **What is a virtual environment?** A private folder that holds the add-on packages for one project. Langflow installs hundreds of them. Keeping them in their own folder means they can't clash with anything else on your computer, and you can delete the folder to start over. You create it once, then **switch it on** each time you open a new terminal.

### Mac / Linux

**A. Create it (once)**

```bash
python3.12 -m venv ~/langflow-env
```

This makes a folder called `langflow-env` in your home folder. It takes a few seconds and prints nothing.

**B. Switch it on (every new terminal)**

```bash
source ~/langflow-env/bin/activate
```

Your prompt now starts with `(langflow-env)`. That means it is on.

**C. Check it is the right Python**

```bash
python --version
which python
```

The first line should say 3.11, 3.12 or 3.13, and the second should contain `langflow-env`. If not, run step B again.

**D. Update the installer tool (once)**

```bash
python -m pip install --upgrade pip
```

**E. Install Langflow (once, takes a few minutes)**

```bash
pip install langflow==[VERSION]
```

Use the version your instructor wrote above. Lots of text scrolls past. It has finished when the prompt comes back. Check with `pip show langflow`.

**F. Choose your sign-in (every time)**

```bash
export LANGFLOW_SUPERUSER=admin
export LANGFLOW_SUPERUSER_PASSWORD='choose-a-password'
```

**G. Start Langflow**

```bash
langflow run
```

**Switching off, and starting over**

- Switch it off: `deactivate`.
- Start over if the install went wrong: `deactivate`, then `rm -rf ~/langflow-env`, then repeat A to E.

### Windows (PowerShell)

**A. Create it (once)**

```powershell
python -m venv $HOME\langflow-env
```

This makes a folder called `langflow-env` in your user folder. It takes a few seconds and prints nothing. (If you needed `py -3.12` in step 2, use `py -3.12 -m venv $HOME\langflow-env`.)

**B. Switch it on (every new PowerShell)**

```powershell
$HOME\langflow-env\Scripts\Activate.ps1
```

Your prompt now starts with `(langflow-env)`. That means it is on. If Windows says scripts are disabled, run this once, answer **Y**, then repeat B:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**C. Check it is the right Python**

```powershell
python --version
(Get-Command python).Source
```

The first line should say 3.11, 3.12 or 3.13, and the second should contain `langflow-env`. If not, run step B again.

**D. Update the installer tool (once)**

```powershell
python -m pip install --upgrade pip
```

**E. Install Langflow (once, takes a few minutes)**

```powershell
pip install langflow==[VERSION]
```

Use the version your instructor wrote above. Lots of text scrolls past. It has finished when the prompt comes back. Check with `pip show langflow`.

**F. Choose your sign-in (every time)**

```powershell
$env:LANGFLOW_SUPERUSER = "admin"
$env:LANGFLOW_SUPERUSER_PASSWORD = "choose-a-password"
```

**G. Start Langflow**

```powershell
langflow run
```

**Switching off, and starting over**

- Switch it off: `deactivate`.
- Start over if the install went wrong: `deactivate`, then `Remove-Item -Recurse -Force $HOME\langflow-env`, then repeat A to E.

Wait until the terminal stops scrolling. **Leave this window open.** Langflow stops if you close it.

---

## 5. Open Langflow

1. In your browser, go to `http://127.0.0.1:7860`
2. Sign in with the username `admin` and the password you chose.
3. You see the **Projects** page. Create a project called `PP06`: this is "your class project" in the labs.

---

## 6. Connect the AI model

### Store the key once, as a global variable

1. Click your profile icon (top right) ▸ **Settings** ▸ **Global Variables** ▸ **Add New**.
2. **Name:** `OPENROUTER_API_KEY`
3. **Type:** **Credential** (this hides the value).
4. **Value:** paste your key. Save.

### Use it in a lab

1. On the Agent, open the **Language Model** dropdown and choose `~google/gemini-flash-latest` (OpenRouter).
2. In the key field, click the small globe icon and choose `OPENROUTER_API_KEY`. This beats pasting the key into every flow, and it keeps the key out of flows you export.

If your version has **Settings ▸ Model Providers**, you can enter the OpenRouter key there once instead.

The menus may be named a little differently in your version. If you can't find a setting, look in Settings, or paste the key into the Agent's key field when it asks.

---

## 7. Test it (5 minutes)

1. In the `PP06` project: **New Flow** ▸ **Blank Flow**.
2. From the left list, drag in **Chat Input**, **Agent** and **Chat Output**.
3. Connect **Chat Input** ▸ **Agent** (Input), and **Agent** (Response) ▸ **Chat Output**.
4. Check the Agent's Language Model is set. Open **Playground** and send `Say hello in five words.`

A short reply means you're ready. An error is almost always the key: see the fixes below.

---

## 8. Using the labs at home

| The lab says | At home, do this |
|---|---|
| Open the class Langflow address | Open `http://127.0.0.1:7860`. |
| Sign in with your username and password | Use `admin` and the password you chose. |
| Open your class project | Open your `PP06` project. |
| `Desktop ▸ CourseKit ▸ assets ▸ …` | Browse to wherever you unzipped `CourseKit`, then `assets`. |
| Your instructor imports a flow for you | Drag the `.json` file from `CourseKit/assets` onto the Projects page. |
| Amazon WorkSpaces keyboard and Select All tips | Skip. They only apply to the class computers. |

Open the lab guides in `CourseKit/labs` by double-clicking them (start with `00-intro.html`). Use your own browser.

---

## 9. Every time you come back

1. Open a terminal and switch on the virtual environment (step 4B).
2. Choose your sign-in (step 4F).
3. Run `langflow run` and open `http://127.0.0.1:7860`.
4. To stop: click the terminal and press **Ctrl+C**.

Your flows are saved on your computer between sessions.

---

## 10. If something goes wrong

| You see | Do this |
|---|---|
| `Failed to build 'pandas'`, `pkg_resources`, or "requires a different Python" | Your Python is too new or too old. Install 3.12 (step 2), delete the `langflow-env` folder, and repeat step 4A to 4E. |
| `Username and password must be set` | You skipped the two sign-in lines. Run them, then `langflow run` again. |
| `langflow: command not found` or `pip: command not found` | The virtual environment isn't switched on (no `(langflow-env)` at the start of the prompt). Run step 4B, then try again. |
| `Address already in use` | Another Langflow is running. Close it, or start this one on another port: `langflow run --port 7861` and open that port instead. |
| Can't sign in | Use the username and password you set *this time*. If you changed them, open Settings ▸ account, or ask your instructor how to reset the data. |
| Agent error mentioning 401, "unauthorized" or "key" | The key is missing, mistyped, deleted or expired. Make a new one (step 3) and update the global variable (step 6). |
| Error mentioning 402, "credits" or "limit" | The account has no credit, or the key hit its credit limit. Add credit, or raise the limit on the Keys page. |
| Model not in the list | Type `~google/gemini-flash-latest` exactly, with the `~`. Check the OpenRouter key was saved (step 6). |
| A button or menu isn't where the lab says | Your version may differ from the class one. Look for the same name nearby, and tell your instructor which step. |

---

## 11. Good habits

- Use **made-up data only**. Never put real customer, member or personal information into a flow.
- Keep Langflow on your own computer. Don't make it reachable from the internet.
- Update Langflow only when your instructor says so. A new version can change the steps.
- When you're finished with the course, delete your OpenRouter key if you won't use it (step 3).
