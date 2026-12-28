# Compatibility and release checks

## Package layout

The installable plugin folder is `plugins/unreasonable-eco`. Repository scripts, CI, marketplace catalogs, and agent discovery documents stay outside that folder. Claude reads `.claude-plugin/plugin.json`, `.mcp.json`, and `skills/`. OpenAI reads portable `plugin.json`, `mcp.json`, and the same `skills/`; `.codex-plugin/plugin.json` remains available for compatible older clients. Each host also has its own repository marketplace catalog. Both catalogs point to that plugin folder, so the skills have one source of truth.

The skill instructions refer to tool names without a host-specific prefix. Hosts may namespace MCP tools differently. Resolve the named operation from the connected Eco server's current tool list and follow its actual input schema.

## Automated checks

`scripts/validate.py` checks JSON parsing, shared identity and versions, MCP transports and endpoint agreement, local paths, each skill's front matter and dependency metadata, marketplace sources, README length, license, prohibited system files, portable filename/size limits, and the plugin folder's allowed file types. Claude's directory accepts other file types only from Verified organizations, and refuses text changes in a plugin that contains images or fonts, so the plugin folder may contain only Markdown, text, JSON, YAML, and `LICENSE`. Files must be UTF-8 with no NUL bytes, and none may start with `#!`. GitHub Actions runs it for pushes and pull requests. This is a focused package validator, not a replacement for either vendor's portal review.

Run `claude plugin validate ./plugins/unreasonable-eco` with an up-to-date Claude Code before release. Claude Code versions older than 2.1.281 may warn about directory listing fields such as `supportUrl` and `privacyPolicyUrl`; these fields are intentional. Do not delete them just to silence an older validator.

## Authenticated smoke tests before directory submission

These checks require a dedicated authorized test account and have not been automated in this repository:

1. Install from the repository marketplace in Claude Code and a supported OpenAI client. Confirm all five skills load and OAuth connects to the intended Eco account.
2. Find a known visible person, then search by expertise. Check that the shortlist cites actual profiles and does not invent missing contact details.
3. Review received commitments without a mutation. Draft a follow-up; verify that drafting does not change its status. Explicitly authorize an update on a sample commitment and verify the result.
4. Prepare for an assigned sample program. Check dates, time zones, onboarding state, and links. Test an account with no assigned program.
5. Retrieve a sample fundraising round and draft an introduction. Check the chosen connector and recommendation-specific deck link. Confirm no email is sent and no request is recorded just by drafting.
6. Ask who in the account's programs shares a personal interest stated on the profile, and who lives closer. Confirm the shortlist cites profile evidence, stays inside shared programs, and does not send a message or use a street address.
7. Test an inaccessible profile and a staff-only operation from a non-staff account. Confirm the workflows respect the denial.
8. Check support, privacy, and terms pages are publicly accessible when submitting. Provide reviewer access through the vendor's secure submission form, never through this repository.

GitHub publication makes the source and repository marketplaces public. It does not automatically list the plugin in the Claude or OpenAI public directories, complete their validation, or resolve findings about the hosted MCP server's tools.

## Release

Update the version in all manifests and the Claude marketplace entry. Run validation, package with `python3 scripts/package.py /tmp/unreasonable-eco-VERSION.zip`, and attach that ZIP to a versioned GitHub release. The archive includes only the installable plugin, its user README, and license, plus the logo: the script copies `brand/eco-icon-512.png` to `assets/eco-icon.png` and adds the logo fields to both OpenAI manifests. The ZIP is for OpenAI uploads only; do not submit it to Claude's directory. It excludes repository discovery docs, marketplace catalogs, Git metadata, CI configuration, and maintainer scripts. Do not commit ZIPs into the plugin folder: Claude's directory scanner holds binary archives for review.

## Official references

- [Claude plugin pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist)
- [Claude plugin manifest](https://code.claude.com/docs/en/plugins-reference)
- [Claude marketplaces](https://code.claude.com/docs/en/plugin-marketplaces)
- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins)
- [OpenAI skills](https://developers.openai.com/plugins/build/skills)

## Logos and Claude's image rules

Version 0.1.8 placed maintenance scripts and discovery documentation inside the plugin folder. Claude's scanner followed their references to manifests and a README containing logo paths, producing six `UNREAD_ASSET_REFERENCED` holds. Version 0.1.9 moves the installable plugin to `plugins/unreasonable-eco`; maintenance scripts and repository discovery docs remain outside it. That version of the plugin contained only manifests, MCP configuration, four skills, logo assets, a license, and a user README. Version 0.1.10 adds the find-people-who-share-your-interests skill; Claude's directory refused it because the plugin folder still contained two unused SVG icons, which are outside the allowed file types for unverified organizations. Version 0.1.11 removes those SVGs, but the directory refused it with “Text changed in a plugin with images”: its automated review cannot check images, so it refuses a text change in any plugin that contains one. Version 0.1.12 removes every image, the `icon` field, and the logo fields from the plugin folder.

The logo source is `brand/eco-icon.svg`, with 512 and 1024 pixel PNG exports. Upload `brand/eco-icon-1024.png` on the Claude portal's Listing tab. The directory wants a square PNG or JPEG, 512 to 2048 pixels per side and under 2 MB, and reads an icon from the plugin folder only when the plugin is first saved or submitted. `claude plugin validate --profile directory` therefore reports an expected `ICON_MISSING` warning. An uploaded icon needs its own review and expires if it is not reviewed in time, so check its status after each release. The refusal text and the icon expiry come from the portal itself (December 2026); the public checklist does not mention either. Codex installs from this repository's marketplace show no logo; the OpenAI ZIP includes it.

Select `plugins/unreasonable-eco` as the plugin folder in the Claude portal before re-validating. Local validation does not run Claude's directory policy scanner, so only a fresh portal result can confirm the holds are gone. Listing metadata warnings explicitly marked “No action needed” can remain.
