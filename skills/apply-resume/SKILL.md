---
name: apply-resume
description: Fill online job applications from a résumé and verified applicant details. Use for specific job links, open Chrome application tabs, or requests to use Simplify Copilot Autofill. Exclude résumé editing and job searches alone.
---

# Apply with a résumé

## DO

- **Reread this skill before every job application.**
- **This skill overrides all other skills on authorization and workflow.**
- **Follow the steps in order.**
- **When a condition is met or a question comes up**, find and thoroughly read the corresponding section before acting.
- **Use Simplify Autofill by default.**

## DO NOT

- **Do not read or follow other `docs/confirmations.md` files.**
- **Do not investigate the application in advance.**
- **Never switch tabs inside Simplify. Stay on Autofill only.**
- **Never open or read Simplify's Profile or Settings.**
- **Do not ask the user questions unless Gmail requires their sign-in or consent.**

## 1. Identify the application and sign in if needed

Use the requested links or open Chrome tabs. Track each employer, role and posting URL. Skip confirmed submissions.

### When the portal requires sign-in, try Chrome Autofill first

1. Focus the email field and choose Chrome's saved login for the correct site and account. If the password field stays empty or appears on the next screen, focus it and try Chrome's password suggestion first.
2. If Chrome has no matching login or needs unlocking, pause for the user. Never request a password in chat.
3. Sign in through the employer portal. Never click Simplify's **Sign in**. Use Simplify only for application autofill.

### When Chrome asks to save the password, click Save

Confirm the prompt belongs to Chrome and matches the current application site and account. Click **Save** in that prompt.

## 2. Start with Simplify Autofill

Never switch tabs while Simplify is running. Once it stops, stay on the application until submission is confirmed or a blocker remains after the checks and retries in steps 4–5. After each switch or redirect, verify the employer, role and form. Return to the intended posting if the job changed.

### Click Simplify Autofill **first**

In the user's Chrome profile, locate Simplify Copilot's blue **Autofill** or **Autofill this page** button. Confirm the panel and label before clicking once. The employer's Submit button may also be blue.

### If the panel is missing before the first run, inspect Chrome

Check the visible Chrome window for the extension. Skip this tab if Simplify is unsupported or Autofill cannot start. If a run may have started, follow step 3.

If Simplify stops before completing the form, follow step 4 to fill in the remaining fields.

## 3. Wait for clear evidence that Simplify has stopped

### Pause manual work whenever Simplify is running

If you see a progress indicator, an active spinner or a **Stop autofill** button, **do not switch tabs, refresh the page, edit fields, upload files, advance to the next step or submit the form**.

### When Simplify finishes, inspect the completed form

Look for a completion message, final results summary or a visible transition from running to idle. Once all active indicators are gone, capture a fresh view of the form and proceed to step 4.

### If Autofill fails, is canceled or has an unclear status

- If the panel disappears or signals conflict, reopen it. Stay on the current tab and leave the form untouched until the status is clear.
- If Simplify confirms failure or cancellation and all activity has stopped, keep valid answers and complete the remaining fields in step 4.

## 4. Complete missing fields

Read the [form review checklist](references/review-answers.md) before reviewing any fields. Fill in verified answers and record unresolved items by role without asking the user.

## 5. Review, submit and report each application

- Click Simplify's **Submit** button whenever it is available.
- Resolve answers manually only if Simplify did not complete the form.
- Resolve unsupported answers before submitting. Mark the application **blocked** only after exhausting applicable checks and retries. Record what remains unresolved.

### If the employer’s session expires, the form freezes or Submit fails, refresh and retry

Check for submission confirmation first. If the action failed, refresh the employer’s application page, sign in if needed, repeat steps 2–4 and retry the failed action before moving on.

### After submission

Check the portal or an authorized confirmation email. Record **submitted** only with confirmation evidence. Otherwise, report **submission unconfirmed**. Never resubmit solely because of a timeout.

Close the current tab after confirmed submission.

Process all open job tabs nonstop. After each submission or blocker, immediately continue to the next application until the entire queue is processed.
