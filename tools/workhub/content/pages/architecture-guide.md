# Programme Pulse architecture guide

Owner: Engineering. Status: Approved.

- The browser shows what the API returns. Business rules live on the server.
- Every release leaves the API through `release_view()` in `app/views.py`. Role rules live only there.
- A calculated value is added to the existing release object. We do not add a new endpoint for each screen.
- A calculated status has the shape `{"level": "red", "reasons": [...]}`. Each reason names the dependency `id`, `team`, `title`, `due_date` and a short `message`.
- The current date comes from `app/clock.py`, never from the computer clock.
- New packages need approval from the engineering manager.
