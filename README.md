# Ledger Legends Office

The animated "office" view of Ledger Legends staff. It is a separate project from the bookkeeping app (`treyh651-prog/ledger-legends`) and shares no code with it.

See `docs/OFFICE.md` for the building and floor plan, and `docs/CHARACTERS.md` for the cast and how they behave.

## feed-endpoint/

`business-feed.ts` and its test were taken out of the bookkeeping app. They held the `GET /api/business-feed` route, which gave the office each client's live status: broken, waiting, review, closed, working or idle. Without it, the office runs on demo data.

The code reads the bookkeeping app's Postgres database, so it only runs inside that app. It's kept here for reference in case you ever reconnect the two. To bring it back, restore the route in the app (see commit `0ff34fe` in `ledger-legends`) and set the same `BUSINESS_FEED_TOKEN` on both sides.
