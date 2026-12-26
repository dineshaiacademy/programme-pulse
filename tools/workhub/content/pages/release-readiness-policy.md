# Release readiness policy

Owner: Program Management Office. Status: Approved.

Every programme uses the same three levels.

| Level | Rule |
|---|---|
| Red | A blocking dependency is not done and its due date has passed |
| Amber | A blocking dependency is not done and leaves fewer than 5 working days before the release |
| Green | Neither of the above |

## How to count

- Working days are Monday to Friday. Public holidays are not considered.
- Start counting on the day after the dependency is due. Include the release date itself.
- Exactly 5 working days is enough, so it is Green.
- A dependency due today has not passed its due date.

## What does not count

- Non-blocking dependencies never change the level.
- Finished dependencies never change the level, even if they finished late.

If several rules apply, the most serious level wins, and every reason is listed.
