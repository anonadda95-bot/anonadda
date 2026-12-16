# Anon Adda website files

| File | What it is |
|---|---|
| `index.html` | The whole site: debate rooms, chat, trending, politics and party rooms, Ludo |
| `firebase-config.js` | **You fill this in** with your Firebase settings |
| `firestore.rules` | Security rules. Paste into Firebase > Firestore > Rules |
| `mod.html` | Moderator page (open `yoursite/mod.html`) |
| `privacy.html` | Privacy and rules page. Fill in the date and your contact email |
| `topics.json` | Today's trending and party debates. Updated every morning by the scheduled task |
| `manifest.webmanifest`, `sw.js`, `icon-*.png` | Let people "Add to Home Screen" like an app |

## Setup in short
1. Firebase console: create project > add Web app > copy config into `firebase-config.js`.
2. Build > Authentication > Get started > enable **Anonymous** and **Google**.
3. Build > Firestore Database > Create database (production mode, region asia-south1 or nearest) > Rules tab > paste `firestore.rules` > Publish.
4. GitHub: new public repository `anonadda` > upload all these files > Settings > Pages > Deploy from branch `main` / root.
5. Firebase > Authentication > Settings > Authorized domains > add `YOURNAME.github.io`.
6. Open `https://YOURNAME.github.io/anonadda/mod.html`, sign in with Google, copy your user ID, then in Firestore create collection `mods` > document ID = that ID > any field. Reload: you are a moderator.
7. **Spam-bot protection (App Check):** Firebase > App Check > Apps > your web app > register with **reCAPTCHA v3** (it gives you a site key for `YOURNAME.github.io`). Paste the site key into `appCheckSiteKey` in `firebase-config.js` and upload it again. Test the site, then in App Check > APIs > Cloud Firestore, click **Enforce**. Only enforce after testing: from then on, anything not coming from your real website is blocked.
8. **Two database indexes:** the first time someone opens Stranger Chat, and the first time the "here" counter loads, the browser console shows a Firebase link to create an index. Click each link once.
9. Test with friends on different phones.

Data is never deleted automatically. Moderators can still delete single messages, captions, clues or chats from `mod.html`.

The full step-by-step guide is in the Anon Adda launch guide doc.

## Publishing a change

After editing the site files, run `python3 bump-version.py`, then commit and push. Anyone with the site open sees a bar asking them to refresh. The daily topics update does not need this: topics refresh on their own every 30 minutes.
