# Spark and My Routes

December 18, 2026 · Product decisions, patron walkthrough and voice specification

A visitor can choose every stop in [Saved](https://artsouthwest.com/saved#saved) or ask [Spark](https://artsouthwest.com/routes) to make a schedule. Both routes appear in [My Routes](https://artsouthwest.com/saved#routes). [Discover](https://artsouthwest.com/discover) helps people decide what to save. Swiping alone never puts a commitment on the calendar.

## Who is visiting?

These are design scenarios for testing, not claims about actual customers. The [outreach personas](../outreach/01-Personas-and-Decision-Roles.md) cover a separate audience.

| Patron and moment | First useful action | Successful outcome |
|---|---|---|
| A weekend visitor at home | Bookmark a performance with a fixed start, a gallery and a restaurant. | Arrange the stops in Saved, check their dates and send the route to a companion. |
| A visitor already on the plaza | Give Spark a starting point, two hours and an interest. | See what fits, open directions and change a stop without starting over. |
| A local with an open evening | Open What’s On in Discover and choose a date. | See the venue, start time, cost and description together. Save a possibility or add it to a route. |
| A returning art buyer | Save an artist and a work, then reopen them in Art & Artists. | Reach the public listing and its appropriate inquiry or purchase option without disclosing a private studio address. |
| A collector | Use My Collection for owned work. | Keep records private, selectively share an artwork and discuss an offer without sharing purchase notes. |

## Walkthrough

1. Open [My ArtSouthwest](https://artsouthwest.com/saved). Overview brings the visitor back to their choices. The header’s bookmark opens Saved directly. Account holds preferences. A signed-in visitor can sign out in one step.
2. Browse or swipe in [Discover](https://artsouthwest.com/discover). The category order matches the catalog and Saved. Art & Artists includes artists and individual works. Galleries, Experiences, What’s On, Dining and Lodging each have their own deck. Pass and Save work by touch, keyboard and button. Review past decisions beside the city selector. Open the full calendar to compare dates.
3. In [Saved](https://artsouthwest.com/saved#saved), enter a route name and date. Add a stop. The first stop saves the route. Use the same selector for another route or another date. Drag a stop within its day or use Move up and Move down. Changing the visit length changes the total. Removing a stop leaves the bookmark intact. Select a category a second time to see all saved items.
4. For a suggested route, open [Spark](https://artsouthwest.com/routes). Pick a city, date, start time, landmark or current location, duration, travel mode and one or more interests. Try “include lunch.” Check the date, available time and estimated travel. Open a stop to swap it, move it to the next day or start there. Rebuild after editing the form. Save the result to My Routes.
5. Open [My Routes](https://artsouthwest.com/saved#routes). Compare both sources in visit-date order. Each day groups numbered stops, photos, times or durations and addresses. Open a manual route in Saved to add stops. Reopen a generated route in Spark to recompute times. Rebuilding an existing route and choosing Update route keeps one record.
6. Choose Share. Review the dated preview before handing off to the device share sheet, email, text message or clipboard. The share sheet can attach a public photo when supported and loaded. Plain-text options include the route name, daily headings, stops and available public links. No private account URL is needed. Anyone receiving the message can read it. Editing a route later will not change a message already sent.
7. Open [My Collection](https://artsouthwest.com/saved#collection) for owned artwork and [Account](https://artsouthwest.com/saved#account) for personal settings. Saved favorites and owned works have different meanings. On a device-only site, clearing browser storage also clears the visitor’s choices. Rehearsal offers account sync. Production sign-in remains a separate release decision.

### Manual visit estimates

| Stop | Default visit |
|---|---|
| Dining or gallery | 60 minutes |
| Museum or experience | 120 minutes |
| What’s On | Published duration when available, otherwise 120 minutes |
| Art, artist or lodging | 60 minutes for planning purposes |

A manual total adds visit lengths. It excludes travel and does not check venue hours or reserve tickets. A lodging stop represents time at the property. An artwork or artist without a public address can remain a reference in a route. Only public locations go to directions.

## What Spark does

The earlier form searched a short, fixed list, allowed three stops and could end the day at 5 p.m. Its free-text preference depended on the optional model. The microphone dialog used browser dictation, a small set of commands and synthesized speech. It had no dependable way to reconcile a spoken correction with the form.

The current planner uses a local schedule of public venues and landmarks in Taos and Santa Fe plus published calendar entries. It considers up to eight stops. Each candidate needs a usable location, duration and visiting window. Some gallery hours are secondary estimates. Check the venue before leaving. A new or removed listing must be reconciled with the planner’s venue hours and location data. New performances at known addresses can enter the schedule through the calendar. Entries at unknown addresses remain available manually until mapped.

- The server uses Mountain Time, a starting point and a budget of one to eight hours in half-hour steps. It estimates travel by distance and mode. It accounts for opening times, fixed event starts and waiting. It keeps public dates and addresses tied to the catalog. Art & Artists favors public art venues. There is no inferred studio access.
- The scheduler recognizes requests for lunch, exclusions such as “skip lunch” and history preferences. If lunch fits, each route submitted for ranking contains lunch. If it cannot fit, explain the gap. A time budget is a limit. Free minutes are preferable to a visit outside opening hours. Natural-language requests beyond the supported rules may be missed.
- In catalog mode, the planner scores possible routes locally. The optional OpenAI Responses integration can rank up to eight distinct feasible schedules. It can choose only a supplied identifier. Failed, timed-out or invalid requests fall back to the catalog result. The UI labels an AI-assisted result only when the model actually selected it. A single feasible choice requires no model.
- A server project key enables ranking. Personal ChatGPT or CLI credentials stay off the public service. [OpenAI billing](https://help.openai.com/en/articles/9039756-billing-settings-in-chatgpt-vs-platform) and [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) describe the separation and output controls. Keep notes free of personal information. Only the selected interests, notes, time budget, travel mode and public candidates are sent for ranking. The server requests no stored response. No raw GPS, profile, account, private notes from My Collection or full bookmark history goes into the model request.
- Public street previews use [OpenStreetMap](https://www.openstreetmap.org/copyright) tiles and numbered pins where coordinates are available. The line indicates order. It does not trace a road. A restricted [Maps Embed](https://developers.google.com/maps/documentation/embed/embedding-map) browser key enables embedded Google directions. [Google Maps links](https://developers.google.com/maps/documentation/urls/get-started) open the app or browser. Longer routes split into overlapping legs so mobile browsers can retain the stops. A current-location preview requires a separate click. Saved and shared routes omit the private starting point and planning request.
- Existing bookmarks for the old planner and saved routes resolve to the new pages. Old records keep their IDs. The public vocabulary is “route.” Storage keys and compatible API aliases remain readable. Reordering, route snapshots and discovery choices belong to the patron. Staff see aggregate counts and artwork the owner has elected to share.

## Naming

Keep **Spark**. “Build with Spark” names an action and leaves room for a useful catalog-only result. Reserve “AI-assisted” for the route that used it. **SparkAI** makes a promise that would be inaccurate whenever the model is offline.

| Alternative | How it would read |
|---|---|
| Scout | Scout a route |
| Rove | Explore with Rove |
| Arroyo | Build with Arroyo |
| Waypoint | Plan with Waypoint |
| Daymark | Build a day with Daymark |
| Luma | Ask Luma |
| Switchback | Take a different route with Switchback |
| Ramble | Start a Ramble |
| Mesa | Plan with Mesa |
| Sunline | Follow a Sunline route |

These are naming candidates. Trademark and domain availability have not been assessed.

## Voice specification and release decision

**Defer conversational voice to version 3.** Device keyboard dictation can already put words in the text box. The earlier prototype demonstrated speech input and playback. It did not reliably understand a second request, handle interruptions or apply edits to a validated schedule. Capturing sound is relatively straightforward. Safely revising an active trip while someone walks, loses connectivity or changes their mind is the larger engineering and testing task.

### Version 2 prerequisite

Enable text ranking on rehearsal with a project key, spending limits and usage monitoring. Check the result label and measure unmet requests in a test set without storing visitor text. Before expanding voice, support structured changes to city, date, start, available time, travel mode, included or excluded stops and meal windows. The server must validate each change and explain what could not fit. Keep the last valid route intact when an edit fails.

### Version 3 interaction

1. Offer a microphone only in Spark, alongside typing. Explain the audio service and request permission on the first deliberate press. No recording on page load. Denial leaves the form fully usable.
2. Show listening, elapsed time, a live transcript, Stop and Cancel. End listening on cancel, navigation, sign-out, tab backgrounding or permission loss. Stop after 30 seconds of speech or an extended silence. A canceled request makes no change.
3. Display the interpreted date, start, duration and requested edits in the same form. Ask one short question for a missing city, ambiguous landmark or competing constraints. Show the interpreted spelling of local names. Never infer consent to share GPS from a spoken location.
4. Turn “Have lunch first, then a gallery” into constraints. Resolve places against the current city catalog. Run the same scheduler used for typed requests. “Make it three hours” changes the duration and retains the starting point, date and lunch. Display inserted, removed and moved stops. Allow Undo and explicit acceptance before overwriting a saved route.
5. Default to text and silent playback. Offer a voice preview, subdued starting volume, adjustable speed, captions, mute and immediate interruption. A short response summarizes the change and any unmet request. No autoplay on return visits. Voice cannot authorize a booking, sale, inquiry, payment, public post, deletion, email or text.
6. Show the same photos, day list, directions and Save route action as typed Spark. A second planner, a spoken-only result and a second saved format would add avoidable complexity.

### Engineering and acceptance

- Prototype push-to-talk transcription before full duplex. For a later live session, use a server-authorized [WebRTC connection](https://developers.openai.com/api/docs/guides/realtime-webrtc). Keep the durable API key server-side. Limit session duration, concurrent sessions and spend. Stop all media tracks on exit. Never keep audio or transcripts in local storage, analytics or staff screens. Explain provider processing and retention before recording.
- Associate each turn with the current route revision. Reject late replies, invented places and actions outside the planner. On interruption, model timeout, loss of signal or ambiguous speech, keep the existing route and offer an editable transcript and retry. No background recording or automatic retry with audio.
- Run physical iPhone and Android trials with permission denial, weak signal, outdoor noise, Bluetooth, reduced vision, keyboard-only controls and interrupted playback. Check Taos Plaza, Ledoux Street, Fechin House and Santa Fe pronunciations. Verify that a lunch request is honored or explained, a follow-up retains earlier constraints, a user can interrupt playback immediately and a canceled turn never changes the route.
- Require privacy review, route correctness, verified monthly cost controls and a working text fallback before enabling a small rehearsal trial. Compare completed, usable routes against the text form. Keep voice off by default until the trial supports expanding it.
