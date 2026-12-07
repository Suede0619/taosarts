# ArtSouthwest account setup and access

The [launch checklist](MVP-LAUNCH.md) lists the remaining owner actions for the mobile concierge, calendar, Mailchimp, and Stripe Connect pilot. The artist intake email setup below is complete.

## Live artist review email

**Tasks 1 and 2 are complete.** The replacement key can read `artsouthwest-web` and its environment settings. Gmail sends the intake receipts and curator alerts. The original recovery steps are available below for credential changes.

## Task 1 · Restore Render access (complete)

The previous key returned HTTP 403. The new key must belong to the workspace that can see `artsouthwest-web`.

1. [Open Render](https://dashboard.render.com/) and sign in with the account you use for ArtSouthwest.
2. Use the workspace switcher to select the workspace that contains **artsouthwest-web**. Open that service and confirm that it lists `artsouthwest.com` under **Settings → Custom Domains**. If you cannot see the service, stop and tell me which workspaces you can see.
3. Click your avatar, select **Account Settings**, and find the **API Keys** section. Click **Create API key**. [Render’s API key instructions](https://render.com/docs/api-keys)
4. Name it `ArtSouthwest release operator`. Select the workspace from step 2. Under services, grant **Read & write** for web services and **Read** for environment variables and secret files. Leave unrelated permissions off. If those choices are unavailable, stop and tell me which permission is missing.
5. Click **Generate API key**, then copy the key. Render shows the full value once. Save the key privately in your password manager before closing the dialog.
6. On your Mac, open **Finder**, press **Command–Shift–G**, and paste `~/Documents/DREAMS/TAOS/ART/ArtSouthwest/artist_webform/`. Press **Return**. If `.env` is hidden, press **Command–Shift–Period** to reveal it.
7. Open `.env` in a plain-text editor. Find the existing `RENDER_API_KEY=` line and replace only the value after `=` with the new key. Save the file under the same name. This is the existing private credential file and is excluded from Git. Keep the key out of chat, screenshots and email.
8. Tell me **“Render key updated.”** I’ll check whether the key can see the service. Keep the previous key until the replacement is verified and you know it has no other users.

## Task 2 · Set up the transactional email sender

**Task 2 complete.** Gmail is enabled on the live service. A fictional submission produced both the curator alert and the artist receipt, and the production queue marked both sent. The setup instructions below are kept for future credential changes. No account action is needed now.

Gmail will send the messages from **artsouthwest1@gmail.com**. The same inbox receives curator alerts and replies. This setup requires no domain verification.

### A. Create a Google App Password

1. [Open your Google Account](https://myaccount.google.com/) and check the account picker in the top right. Select **artsouthwest1@gmail.com** before changing any settings.
2. Open [2-Step Verification](https://myaccount.google.com/signinoptions/two-step-verification). If it is **On**, continue. If it is off, follow Google's prompts to turn it on for this account. [Google's App Password instructions](https://support.google.com/accounts/answer/185833)
3. Open [App Passwords](https://myaccount.google.com/apppasswords). If Google asks you to sign in again, confirm the account is still **artsouthwest1@gmail.com**.
4. Enter **ArtSouthwest website mail** in the app name field. Click **Create**. If Google says App Passwords are unavailable, stop and tell me the exact message. I can evaluate a Google authorization flow as the alternative.
5. Copy the generated App Password into your password manager. When putting it into Render, remove any spaces Google shows between groups. Use the App Password only in Render's secret setting and keep it out of chat.

### B. Add Gmail to your current Render Environment screen

1. Open the [Render Dashboard](https://dashboard.render.com/), select **artsouthwest-web**, and click **Environment**. Under **Environment Variables**, click **Edit**. Use this section above **Secret Files**.
2. Look for `SMTP_URL`. Use **Show more** if needed. If the row is missing, click **Add variable** and enter `SMTP_URL` in **Key**. Paste this template into **Value**:

   ```text
   smtp://artsouthwest1%40gmail.com:APP_PASSWORD@smtp.gmail.com:587
   ```

   Replace only `APP_PASSWORD` with your Google App Password. Remove the spaces between groups. Keep `%40` and the rest of the template exactly as shown. Paste the value without quotes. Keep this row out of chat and screenshots. [Google SMTP settings](https://support.google.com/mail/answer/7104828)
3. Find the existing `REPLY_TO` row and set **Value** to `artsouthwest1@gmail.com` if it differs. Add `REVIEW_NOTIFICATION_EMAIL` with the same value if the row is missing. If it already exists, edit it in place.
4. Confirm `MAIL_FROM` is already `ArtSouthwest <artsouthwest1@gmail.com>` and `MAIL_DISABLED` is still `1`. Leave the existing database and storage settings as they are.
5. In the save dropdown, choose **Save only**. Stop when the settings are saved. Leave **Manual Deploy** for the release test. The live revision `ce2667f` predates curator notifications. [Render save options](https://render.com/docs/configure-environment-variables#in-the-render-dashboard)
6. Tell me **“Gmail settings saved in Render.”** I’ll verify that the settings are present and handle the release and delivery test. [Current release status](SESSION_STATE.md#december-4-curator-email-and-launch-checklist)

### C. Turn on production mail after the curator release is live

1. The Render release for commit `9968984` is **Live**, and the curator screen is verified. Go straight to step 2.
2. Open the [Render Dashboard](https://dashboard.render.com/), select **artsouthwest-web**, and click **Environment**. Under **Environment Variables**, click **Edit** and find the existing `MAIL_DISABLED` row.
3. Change its value from `1` to `0`. Choose **Save and deploy** so Render starts the verified build with the new setting. [Render save options](https://render.com/docs/configure-environment-variables#in-the-render-dashboard)
4. Tell me **“Mail enabled and deploy started.”** I’ll verify the service and test a fictional artist submission before invitations are sent.
