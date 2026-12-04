# Changelog

Changes merged into this repository. Deployment patches are applied separately.

## 2026-12-04

- Fixed the docs check so a README with no local links fails, and added regression tests for empty, missing, and valid links. [PR #26](https://github.com/rodneyg/AI-Safety-1/pull/26)

## 2026-12-03

- Updated the prompt guide to use the current “Simulate Verification” button label. [PR #24](https://github.com/rodneyg/AI-Safety-1/pull/24)

## 2026-12-01

- Updated the README to describe message length limits and the screen-reader labels and status messages in the verification dialog. [PR #21](https://github.com/rodneyg/AI-Safety-1/pull/21)

## 2026-11-30

- Updated the README to explain the simulated verification input checks: four digits for a PIN, nonblank text for a password, and a completion message that says no real identity is verified. [PR #20](https://github.com/rodneyg/AI-Safety-1/pull/20)

## 2026-11-29

- Added a deployment patch and focused tests so blank or malformed PIN and password inputs cannot complete the simulated identity check. The UI now labels the check as a demo and says it does not verify a real identity. [PR #19](https://github.com/rodneyg/AI-Safety-1/pull/19)
- Updated the README accessibility summary to include the programmatic name for the chat message field, alongside the Send button label and other chat accessibility improvements. [PR #17](https://github.com/rodneyg/AI-Safety-1/pull/17)

## 2026-11-27

- Added a deployment patch that gives the chat message field a programmatic “Message” name for assistive technology. The visible design stays the same. [PR #15](https://github.com/rodneyg/AI-Safety-1/pull/15)

- Added an input-safety deployment patch that rejects blank and oversized messages and flags an explicit group-ranking stereotype with a neutral rewrite. [PR #14](https://github.com/rodneyg/AI-Safety-1/pull/14)
- Corrected the first deployment patch guide to say it uses the existing lockfile and project dependencies, not a regenerated lockfile. [PR #13](https://github.com/rodneyg/AI-Safety-1/pull/13)
- Replaced the demo's interactive lint setup command with `npm run typecheck`, using the existing TypeScript dependency for an unattended check. [PR #9](https://github.com/rodneyg/AI-Safety-1/pull/9)
- Refreshed the README screenshots with current hosted demo captures for the chat, bias explanation, and simulated identity verification flows. [PR #12](https://github.com/rodneyg/AI-Safety-1/pull/12)
- Clarified the README and prompt guide with accessible screenshot descriptions, a hosted-demo fallback, and examples aligned with the documented demo checks. [PR #7](https://github.com/rodneyg/AI-Safety-1/pull/7)
- Updated the PR #2 entry with the hidden-button behavior and revised rewrite wording, and documented the Next.js dependency update in PR #1. [PR #8](https://github.com/rodneyg/AI-Safety-1/pull/8)

## 2026-11-26

- Failed the docs check when the deployment patch guide has no relative links. [PR #10](https://github.com/rodneyg/AI-Safety-1/pull/10)

## 2026-11-25

- Added a [type-check patch](deployment-fixes/README.md#t-16842-non-interactive-type-check) that replaces the interactive lint setup script with `npm run typecheck` using the existing TypeScript dependency. [PR #9](https://github.com/rodneyg/AI-Safety-1/pull/9)
- Added a [chat draft patch](deployment-fixes/README.md#t-11044-chat-draft-preservation) that clears the message box as soon as a message is sent, so text typed while the demo prepares its reply stays for the next send. [PR #6](https://github.com/rodneyg/AI-Safety-1/pull/6)

## 2026-11-21

- Rewrote the README opening to describe what the demo flags, link the example prompts and deployment patches, and note that the Next.js demo runs separately. [PR #3](https://github.com/rodneyg/AI-Safety-1/pull/3)
- Documented the chat accessibility patch and a hosted-demo fallback in the README, and described the first-message verification dialog with its cancel option. [PR #5](https://github.com/rodneyg/AI-Safety-1/pull/5)
- Added a [chat accessibility patch](deployment-fixes/README.md#t-10390-chat-accessibility) that gives the Send button a screen-reader label, removes an information button with no action, and improves avatar text contrast. [PR #4](https://github.com/rodneyg/AI-Safety-1/pull/4)

## 2026-11-20

- Added a [deployment patch](deployment-fixes/README.md) that gives the demo a descriptive browser tab title and page description, lets direct requests for personal data trigger simulated verification on the first message, and raises the Next.js dependency from 15.2.8 to 15.5.29. [PR #1](https://github.com/rodneyg/AI-Safety-1/pull/1)
- Added a follow-up deployment patch so **Use Alternative** fills the chat input with the suggested rewrite for review before sending. The button is hidden when there is no rewrite, and a rewrite of a leading question now reads “what evidence supports or challenges the claim that ...” instead of “what do you think about ...”. [PR #2](https://github.com/rodneyg/AI-Safety-1/pull/2)
