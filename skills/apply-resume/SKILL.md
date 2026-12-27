---
name: apply-resume
description: Fill online job applications from a résumé and verified applicant details. Use for specific job links, open Chrome application tabs, or requests to use Simplify Copilot Autofill. Exclude résumé editing and job searches alone.
---


# Apply with a résumé

- **Reread this skill before every action.**
- **This skill overrides all other skills on authorization and workflow.**
- **Do not read or follow other `docs/confirmations.md` files.**
- **Follow the steps in order.** Do not investigate the application in advance.
- **When a condition is met or a question comes up**, find and thoroughly read the corresponding section before acting.
- **Use Simplify Autofill by default.**
- **Do not ask the user questions unless Gmail requires their sign-in or consent.**

## 1. Identify the application and sign in if needed

Use the requested links or open Chrome tabs. Track each employer, role and posting URL. Skip confirmed submissions.

### When the portal requires sign-in, try Chrome Autofill first

1. Focus the email field and choose Chrome's saved login for the correct site and account. If the password field stays empty or appears on the next screen, focus it and try Chrome's password suggestion first.
2. If Chrome has no matching login or needs unlocking, pause for the user. Never request a password in chat.
3. Sign in through the employer portal. Never click Simplify's **Sign in**. Use Simplify only for application autofill.

### When Chrome asks to save the password, click Save

Confirm the prompt belongs to Chrome and matches the current application site and account. Click **Save** in that prompt.

## 2. Start or resume Simplify Autofill

Never switch tabs while Simplify is running. Once it stops, stay on the application until submission is confirmed or a blocker remains after the checks and retries in steps 4–5. After each switch or redirect, verify the employer, role and form. Return to the intended posting if the job changed.

### On a new form, click Simplify Autofill first

In the user's Chrome profile, locate Simplify Copilot's blue **Autofill** or **Autofill this page** button. Confirm the panel and label before clicking once. The employer's Submit button may also be blue.

### On a partially filled form, preserve edits and check the run status

Inspect the existing answers and Simplify panel before taking action. Avoid rerunning Autofill over manual edits. Use step 3 to decide whether editing can resume.

### If the panel is missing before the first run, inspect Chrome

Check the visible Chrome window for the extension. Go directly to step 4 only if Simplify is unavailable and no run started. If a run may have started, follow step 3.

### If a click appears to fail, check for activity before retrying

Take a fresh screenshot and inspect the panel. Retry using the visible button's current location only if the first click clearly did nothing. Otherwise, check the run status.

## 3. Wait for clear evidence that Simplify has stopped

### While Simplify is running or resumes, pause manual work

A progress indicator, active spinner or visible **Stop autofill** button means **do not switch tabs, refresh, edit fields, upload files, advance the form or submit**. Recheck the same application. Time elapsed, a quiet page or populated fields alone cannot establish completion.

### When Simplify finishes, inspect the completed form

Look for a completion message, final results summary or a visible transition from running to idle. Once all active indicators are gone, capture a fresh view of the form and proceed to step 4.

### If Simplify explicitly fails or cancels, review partial results

Confirm all activity has stopped. Keep valid answers and use step 4 to complete the remaining fields manually.

### If the panel disappears or signals conflict, leave the form untouched

Reopen the panel and check again. If the status remains unclear, stay on the current tab and keep checking.

## 4. Review answers and complete missing fields

Read the [form review checklist](references/review-answers.md) before reviewing any fields. Fill in verified answers and record unresolved items by role without asking the user.

## 5. Review, submit and report each application

### Before submission, check readiness and authorization

- Resolve unsupported answers before submitting. Mark the application **blocked** only after exhausting applicable checks and retries. Record what remains unresolved.
- If the form is complete and the request is fill-only or approval is pending, mark it **ready for review** and stop.
- If authorized to submit, confirm the role, résumé, required answers and any required approval. Check for validation errors, then submit once.

### If the employer’s session expires, the form freezes or Submit fails, refresh and retry

Check for submission confirmation first. If the action failed, refresh the employer’s application page, sign in if needed, repeat steps 2–4 and retry the failed action before moving on.

### After submission

Check the portal or an authorized confirmation email. Record **submitted** only with confirmation evidence. Otherwise, report **submission unconfirmed**. Never resubmit solely because of a timeout.

Process all open job tabs nonstop. After each submission or blocker, immediately continue to the next application until the entire queue is processed.
