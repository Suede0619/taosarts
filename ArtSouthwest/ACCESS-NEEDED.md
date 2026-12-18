# ArtSouthwest account setup and access

The [launch checklist](MVP-LAUNCH.md) lists the remaining owner actions for the mobile concierge, calendar, Mailchimp, and Stripe Connect pilot. The artist intake email setup below is complete.

## Patron launch controls

December 18, 2026 · The public site still supports guest saves. Practice supports accounts. These instructions cover the remaining provider decisions. Keep passwords, tokens, API keys and email codes out of chat, issue trackers and Git.

### Give the release operator access to save the session secret

1. Open [Render Account Settings](https://dashboard.render.com/u/settings) and find **API Keys**. Select the gear beside the existing ArtSouthwest release key. [Render explains how to change permissions](https://render.com/docs/api-keys#change-key-permissions).
2. Find **Environment variables and secret files**. The current key reads settings and deploys releases. A production environment write returned HTTP 403. Select **Read & write** for the production service if the dashboard offers that scope. Keep unrelated permissions unchanged. If only broader workspace access is available, stop and review that scope before granting it.
3. Select **Save changes** and tell the operator the permission changed. The key value stays private. Alternatively, keep the key read-only and have an authorized administrator enter the settings in [production Environment](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/env).

### Finish production patron sign-in

1. Approve a dedicated transactional sender or approve the existing ArtSouthwest Gmail account for this additional use. Using the existing account gives Neon Auth access to its SMTP credential. The current artist and curator mail service remains separate. Identify the internal inboxes authorized for a limited code delivery test.
2. The operator has prepared the production [Neon Auth](https://console.neon.tech/) branch with the **ArtSouthwest** name, the exact catalog origin, verification codes and localhost disabled. Keep signup on hold until the approved sender is connected. Under **Settings → Better Auth**, choose a custom email provider and verify delivery to an approved test inbox. See the [Neon production checklist](https://neon.com/docs/auth/production-checklist).
3. The operator generates a new production-only `MOBILE_AUTH_COOKIE_SECRET` and uses the production branch’s `MOBILE_AUTH_URL`. Keep the existing practice values separate. Verify the approved sender and sign-up configuration before activating the public form. Deploy the tested release with the new settings. Restore device-only mode if login fails.
4. On [Account](https://artsouthwest.com/saved#account), request one code and enter it on that device. Sign in from a second browser with a fresh code. Check a test bookmark, a named route, sign-out and isolation of a private photo. Stop on a missing code, another user’s records or a failed logout. Never forward a code.

### Connect Spark and Maps

1. Open [practice Environment](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/env). Select **Edit → Add Environment Variable**. Use an approved provider project and spending limit. Record only the variable names in shared notes. [Render setup](https://render.com/docs/configure-environment-variables)
2. For Spark, use an [OpenAI API project key](https://platform.openai.com/api-keys) authorized for the Responses API. Save it as `ITINERARY_OPENAI_API_KEY`. Check the project’s [API billing](https://platform.openai.com/settings/organization/billing/overview) first. [ChatGPT and API billing are separate](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform). Keep personal CLI sessions off the server.
3. For the embedded map, open [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials). Select a billing-enabled project and enable **Maps Embed API**. Create a browser key. Restrict it to **Websites** with `https://artsouthwest-mvp1-rehearsal.onrender.com/*` and limit the API to **Maps Embed API**. Save as `GOOGLE_MAPS_EMBED_KEY`. This key reaches the browser, so verify both restrictions. [Google setup](https://developers.google.com/maps/documentation/embed/get-api-key)
4. Use **Save only**. Coordinate the practice deployment with the operator. Check [Spark](https://artsouthwest-mvp1-rehearsal.onrender.com/routes) in both cities, including a lunch request, route order, directions, provider failures and the external map link. Confirm a live model response before labeling a route AI-assisted.
5. After practice passes, use separate production keys in [production Environment](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/env). Restrict the map key to `https://artsouthwest.com/*`. Stop if either service asks for a new payment method or an unapproved charge.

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
