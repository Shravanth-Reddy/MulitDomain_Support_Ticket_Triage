# Corpus Policy Notes: what the 774 articles say about risky situations

Purpose: evidence base for the SAFETY and DECIDE steps. Every rule in Step 3 should point back to an entry here.

## How this was produced

- All 774 Markdown files in `data/` were split into 6 lists and read in full by 6 helper agents (Claude Sonnet), each extracting only triage-relevant statements.
- Two ranges were only keyword-scanned on the first pass (90 articles in list 2, 63 HackerRank `screen` articles in list 5); both were **re-read in full** by fresh helpers, and those notes replace the first-pass notes.
- Coverage was verified by script: every helper reported N of N read, and every note heading was matched to a real file path.
- Result: **464 articles with findings**; the rest had nothing relevant to triage (how-to/feature content).
- Notes are paraphrases by AI helpers. Before a rule goes into code, **check the original article** (path given under each heading).

### Known caveats
- `hackerrank/library/getting-started/6095274436` (2,072-line numeric table): first 400 lines read, rest keyword-searched.
- `hackerrank/screen/.../6693750503-execution-environment`: read to line 578 of 938; remainder is a language/version limits table.
- Some Claude admin articles (9267276, 13930452, 13837433) contain empty tables/sections in the source files.
- Visa `support/consumer.md`, `support/merchant.md`, `checkout-fees-contact-form.md` are near-empty stubs.
- **Contradictions inside the corpus:** HackerRank credit expiry (never vs. one year); HackerRank Community deleted-account recovery (delete-account article vs. FAQ). The agent must not promise either side.

### Finding counts by category
- CANNOT_DO: 208
- REDIRECT: 185
- SENSITIVE: 150
- SELF_SERVE_RISKY: 92
- CONTACT_SUPPORT: 71

Categories: CANNOT_DO = support cannot/will not do it · REDIRECT = who to contact instead · SENSITIVE = guidance on fraud/access/refunds/privacy/outages/safety · CONTACT_SUPPORT = article itself says contact support · SELF_SERVE_RISKY = risky-sounding problem fully solved by steps.


# CLAUDE

## claude/amazon-bedrock

### `claude/amazon-bedrock/7996921-i-use-claude-in-amazon-bedrock-who-do-i-contact-for-customer-support-inquiries.md`
- [REDIRECT] Bedrock users must contact AWS Support (https://aws.amazon.com/contact-us/) or their AWS account manager; community help at AWS re:Post.
- [CANNOT_DO] Claude usage through AWS Bedrock is non-refundable.
- [REDIRECT] Customers with a private offer and direct Anthropic contract for Bedrock can go to their Anthropic relationship manager.

## claude/claude

### `claude/claude/account-management/10310342-how-do-i-log-out-of-all-active-sessions.md`
- [SENSITIVE] Suspected unauthorized access: log out of all sessions in web Settings > Account (not available in mobile apps). Web sessions last 28 days.
- [CONTACT_SUPPORT] Cannot sign in to log out sessions: contact Support via Help Center message icon.

### `claude/claude/account-management/11107691-why-is-a-coupon-or-promotion-not-available-for-my-account.md`
- [CANNOT_DO] Promotions are only for first-time paid users; current/past paid subscribers and App Store subscribers are ineligible.

### `claude/claude/account-management/11408405-claude-4-invite-contest.md`
- [CANNOT_DO] Invite contest eligibility: Free/Pro/Max only, 18+, listed countries; Team, Enterprise, API users ineligible; winners must respond within 72 hours.

### `claude/claude/account-management/12997130-understanding-your-billing-address-and-tax-calculation.md`
- [CONTACT_SUPPORT] Billing address different from payment method: contact Support with VAT certificate (non-US) or incorporation/business license/tax ID (US).
- [SELF_SERVE_RISKY] Normal billing address updates are self-serve in Settings > Billing.

### `claude/claude/account-management/13047024-how-to-get-support-for-claude-for-government.md`
- [REDIRECT] Government support is only for Owners/Primary Owners via "Get help" in the account menu, with a specialized process; page hosted outside the FedRAMP boundary.

### `claude/claude/account-management/13124001-managing-your-active-sessions.md`
- [SENSITIVE] Unrecognized session: terminate it in Settings > Account > Active sessions immediately and consider changing password.

### `claude/claude/account-management/13163631-configuring-session-security-settings.md`
- [REDIRECT] Session length limits are set only by Enterprise Admins/Owners or Console Admins.

### `claude/claude/account-management/13189465-logging-in-to-your-claude-account.md`
- [CANNOT_DO] Claude accounts cannot have a dedicated password; subscription plan auth may not be used to power third-party tools (API key via Console required); violators may be enforced against.
- [SELF_SERVE_RISKY] Missing login email or login failure: spam folder, whitelist @mail.anthropic.com, check status.claude.com, phone number verification article.

### `claude/claude/account-management/13756069-public-sector-faqs.md`
- [REDIRECT] Claude for Government access via Contact Sales (https://claude.com/contact-sales); Bedrock/Vertex pricing via AWS or Google; FedRAMP package via FedRAMP request form.
- [CANNOT_DO] Claude for Government has no Claude Code or Cowork yet; $1 offer only for federal/judicial/legislative agencies; ITAR data only via AWS Bedrock; BAA only for Enterprise and direct API, requires ZDR, not Team/consumer.

### `claude/claude/account-management/14051822-notice-regarding-consumption-tax-jct-for-japanese-customers.md`
- [SENSITIVE] 10% Japanese consumption tax added to all plan prices from April 1, 2026; individuals cannot claim input tax credits; corporate customers should consult a tax representative.

### `claude/claude/account-management/8325621-i-would-like-to-input-sensitive-data-into-my-chats-with-claude-who-can-view-my-conversations.md`
- [SENSITIVE] Chats flagged by safety classifiers may still be used for trust-and-safety models and research, even with model improvement off; incognito chats otherwise not used.
- [SENSITIVE] Advises against sharing SSN, card numbers, bank details, health records, or passwords in chats.

### `claude/claude/account-management/8452276-how-do-i-change-the-email-address-associated-with-my-account.md`
- [CANNOT_DO] The email address on a Claude account cannot be changed; workaround is cancel paid plan, unlink phone, delete old account, create new one.
- [CONTACT_SUPPORT] If email access is lost, contact Support from an accessible email and cc the old address to cancel the subscription and request phone-number unlinking.
- [CONTACT_SUPPORT] If Settings shows "Contact support" instead of "Delete account", Support must handle the deletion. Deletion is permanent.

### `claude/claude/account-management/9015913-how-to-get-support.md`
- [CANNOT_DO] No phone or live chat support; help is via the in-app support messenger (Fin AI bot, then Product Support team replies by email).
- [REDIRECT] Team/Enterprise non-Owners and Console non-Admins get Fin only; their Primary Owner, Owner, or Console Admin must escalate to human specialists on their behalf.
- [REDIRECT] Enterprise Primary Owners/Owners can also use the Enterprise Support form at https://claude.ai/support/enterprise (must be logged in as Owner).
- [SENSITIVE] Users unable to log in can choose "I can't login" in the Help Center messenger for account deletion, data exports, and subscription support.
- [SENSITIVE] For paid subscribers locked out, Support can locate login info, cancel subscriptions, and check refund eligibility, after validating account and payment details.
- [REDIRECT] EU users: DSA single point of contact article; UK users report Online Safety Act non-compliance via a form; Australian users via the DIS Standard article.

### `claude/claude/account-management/9028421-how-can-i-delete-my-claude-account.md`
- [SENSITIVE] Account deletion is permanent and loses saved chats; export data first.
- [SELF_SERVE_RISKY] Paid accounts: cancel subscription, wait until period ends, then delete via Settings > Account.
- [CONTACT_SUPPORT] Some scenarios require contacting the team to delete; this is noted in the account. Specify which account if several share an email.

### `claude/claude/account-management/9450526-how-can-i-export-my-claude-data.md`
- [CANNOT_DO] Data export is not possible from iOS/Android apps, and data cannot be migrated between accounts; only individual Free/Pro/Max users, link expires in 24 hours.

### `claude/claude/conversation-management/10593882-sharing-and-unsharing-chats.md`
- [SELF_SERVE_RISKY] Shared chat links are viewable by anyone with the link; unshare via Share menu or Settings > Privacy. Team/Enterprise can share only within the organization.

### `claude/claude/conversation-management/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context.md`
- [SENSITIVE] Enterprise incognito chats stay available to Owners via export and are retained at least 30 days for safety; org memory-off permanently deletes all users' memory.
- [SELF_SERVE_RISKY] "Reset memory" permanently deletes all memories and cannot be undone; pausing is reversible.

### `claude/claude/conversation-management/12260368-using-incognito-chats.md`
- [SENSITIVE] Incognito chats are still retained 30 days by default (longer under org settings); on Team/Enterprise they appear in Owner exports and the Compliance API.

### `claude/claude/features-and-capabilities/10684626-enabling-and-using-web-search.md`
- [REDIRECT] Web search support questions go to the Online Safety Contacts article; content removal requests go to the Reporting, Blocking, and Removing Content article.

### `claude/claude/features-and-capabilities/12111783-create-and-edit-files-with-claude.md`
- [SENSITIVE] Prompt-injection risk: with network access, Claude could be tricked into leaking data; users should monitor and report issues via thumbs down. Team/Enterprise Owners control network egress.

### `claude/claude/features-and-capabilities/12512180-use-skills-in-claude.md`
- [SENSITIVE] Skills carry prompt-injection and data-exfiltration risk; install only from trusted sources and review before enabling.

### `claude/claude/features-and-capabilities/12650343-use-claude-for-excel.md`
- [CANNOT_DO] Excel add-in is beta, not in audit logs or Compliance API, and not recommended for audit-critical, regulated, or highly sensitive data without controls.
- [SENSITIVE] Prompt injection in untrusted spreadsheets can exfiltrate or modify data; use only trusted files.

### `claude/claude/features-and-capabilities/12864745-using-claude-in-microsoft-foundry.md`
- [REDIRECT] Support for Claude via Microsoft Foundry goes through Azure AI/Foundry support channels and the customer's Foundry agreement, not Anthropic.

### `claude/claude/features-and-capabilities/13345190-get-started-with-claude-cowork.md`
- [CANNOT_DO] Cowork activity is not in Audit Logs, Compliance API, or data exports; do not use for regulated workloads. History is stored locally.
- [SENSITIVE] Cowork can take real actions on local files and has unique risks; review planned actions.

### `claude/claude/features-and-capabilities/13364135-use-claude-cowork-safely.md`
- [REDIRECT] Report suspicious Claude behavior (unexpected topics, resources, or sensitive-data requests) to usersafety@anthropic.com or the in-app feedback button.
- [SENSITIVE] User remains responsible for all actions Claude takes on their behalf, including purchases, messages, and scheduled tasks.

### `claude/claude/features-and-capabilities/13521390-use-claude-for-powerpoint.md`
- [CANNOT_DO] PowerPoint add-in is beta, excluded from audit logs and Compliance API, and not recommended for highly sensitive or regulated data.

### `claude/claude/features-and-capabilities/13851150-install-financial-services-plugins-for-cowork.md`
- [SENSITIVE] AI-generated financial analysis should be reviewed by qualified professionals before use in decisions; third-party data connectors may need separate provider subscriptions.

### `claude/claude/features-and-capabilities/13892150-work-across-excel-powerpoint-and-word.md`
- [CANNOT_DO] Office add-in activity is not in Enterprise audit logs, Compliance API, or data exports, ignores custom retention, and chat history is not saved.

### `claude/claude/features-and-capabilities/13945233-use-claude-for-excel-powerpoint-and-word-with-third-party-platforms.md`
- [REDIRECT] Gateway/cloud credentials for third-party Office add-in paths come from the customer's IT team; Anthropic cannot provide or reset them.
- [SENSITIVE] Warns LiteLLM PyPI versions 1.82.7 and 1.82.8 were compromised with credential-stealing malware; remove and rotate credentials if installed.

### `claude/claude/features-and-capabilities/13947068-assign-tasks-from-anywhere-in-claude-cowork.md`
- [SENSITIVE] Phone-to-desktop agent chain can trigger real, hard-to-undo actions (file deletion, browser, apps); enable only if trusting every app and knowing how to revoke access.

### `claude/claude/features-and-capabilities/14128542-let-claude-use-your-computer-in-cowork.md`
- [SENSITIVE] Advises against computer use for banking, healthcare, government, legal, or others' personal data; trained guardrails (no trading, no sensitive input) are not absolute; screenshots capture on-screen data.
- [CANNOT_DO] Computer use is Pro/Max research preview only; Team and Enterprise have no access. Safety issues go to usersafety@anthropic.com or in-app feedback.

### `claude/claude/features-and-capabilities/14465370-use-claude-for-word.md`
- [CANNOT_DO] Word add-in beta is not recommended for litigation filings, privileged or highly sensitive documents, or replacing legal judgment; excluded from audit logs and Compliance API.
- [SENSITIVE] Prompt injection in untrusted documents can alter terms or exfiltrate data.

### `claude/claude/features-and-capabilities/14604406-claude-design-admin-guide-for-team-and-enterprise-plans.md`
- [CANNOT_DO] Claude Design has no audit logs or usage tracking and no data residency support; available only on claude.ai/design.
- [REDIRECT] Access through a cloud provider agreement: contact your Anthropic contact or Sales at https://claude.com/contact-sales.

### `claude/claude/features-and-capabilities/14661296-claude-security.md`
- [CANNOT_DO] Claude Security may be used only on code the company owns or has rights to scan, not third-party or open-source repos; GitHub-hosted repos only; scans non-deterministic.

### `claude/claude/features-and-capabilities/14667344-claude-design-subscription-usage-and-pricing.md`
- [CANNOT_DO] Claude Design usage is not covered by audit logs or usage tracking; weekly allowances are beta-period limits subject to change.

### `claude/claude/features-and-capabilities/9487310-what-are-artifacts-and-how-do-i-use-them.md`
- [SENSITIVE] Artifacts with shared storage expose entered data to other users; unpublishing permanently deletes stored data. Consider before entering sensitive information.

### `claude/claude/features-and-capabilities/9547008-publishing-and-sharing-artifacts.md`
- [SELF_SERVE_RISKY] Unpublishing is irreversible (cannot republish the same artifact) and deletes its storage; Free/Pro/Max publishing is public to anyone with the link; shared artifacts also expose conversation attachments.

### `claude/claude/get-started-with-claude/12938627-how-to-gift-a-claude-subscription.md`
- [CANNOT_DO] Team and Enterprise members cannot purchase gift subscriptions; gifts expire 365 days after purchase and cannot be stacked.

### `claude/claude/get-started-with-claude/12938695-how-to-redeem-a-claude-gift-subscription.md`
- [CANNOT_DO] Gifts redeem only on the web; users with active iOS/Android subscriptions must wait until it ends; multiple gifts cannot be redeemed at once. Missing email: check spam or ask sender to resend.

### `claude/claude/get-started-with-claude/8114491-get-started-with-claude.md`
- [CANNOT_DO] Claude is available only in supported locations and only to users aged 18 or older.

### `claude/claude/get-started-with-claude/8287232-verifying-your-phone-number.md`
- [CANNOT_DO] Phone verification cannot be skipped; VoIP, Google Voice, landline, or app-generated numbers are rejected; the verified phone number cannot be changed later.
- [REDIRECT] If a phone number is "already in use", log in to the old account and ask Support to unlink it, or use a different number.

### `claude/claude/get-started-with-claude/8461763-where-can-i-access-claude.md`
- [CANNOT_DO] Access (and account creation) only for people physically in the listed supported countries; list is long and includes India, UK, US, Canada, Australia, EU states.

### `claude/claude/troubleshooting/12466728-troubleshoot-claude-error-messages.md`
- [SENSITIVE] Outages: check status.claude.com for confirmed incidents; "capacity constraints" messages are not outages and do not appear on the status page.
- [SELF_SERVE_RISKY] Generic login error: try without VPN, disable extensions, clear cache and cookies, then check status page.

### `claude/claude/troubleshooting/8241188-claude-is-producing-links-that-don-t-work-and-falsely-claiming-that-it-has-sent-emails-or-produced-external-documents-what-s-going-on.md`
- [CANNOT_DO] Claude has no access to email, word processors, or file transfers unless explicitly integrated; claims otherwise are hallucinations.

### `claude/claude/troubleshooting/8525154-claude-is-providing-incorrect-or-misleading-responses-what-s-going-on.md`
- [SENSITIVE] Claude can hallucinate; do not rely on it as sole source of truth and scrutinize high-stakes advice. Feedback via thumbs down or feedback@anthropic.com.

### `claude/claude/usage-and-limits/11647753-how-do-usage-and-length-limits-work.md`
- [CANNOT_DO] Context window size (200K, 500K on some Enterprise models) cannot be increased; no unlimited usage except extra usage (paid) or consumption billing (usage-based Enterprise).

## claude/claude-api-and-console

### `claude/claude-api-and-console/api-faq/10366376-how-can-i-delete-my-claude-console-account.md`
- [SENSITIVE] Only Console Admins can delete an org; deletion affects all members and is irreversible after seven days.
- [CONTACT_SUPPORT] Accidentally deleted org: Support can restore data within seven days. Some orgs show a "contact Support" message and cannot self-serve delete.
- [CANNOT_DO] Outstanding balance must be paid before the org can be deleted.
- [SELF_SERVE_RISKY] Normal deletion has full step-by-step in Settings > Organization.

### `claude/claude-api-and-console/api-faq/9125743-what-is-the-external-researcher-access-program.md`
- [CANNOT_DO] Program participants get no exemption from the Usage Policy; no individual replies to rejected applications; no non-public models or API fine-tuning.
- [REDIRECT] Urgent program issues: researcheraccess@anthropic.com. Red-teaming exemption only via Anthropic collaborator; jailbreak research via Model Safety Bug Bounty.
- [CANNOT_DO] No API access in countries where Claude is unavailable. If no reply after the monthly evaluation, the application was not approved.

### `claude/claude-api-and-console/claude-api-usage-and-best-practices/8241216-violating-anthropic-s-usage-policy.md`
- [REDIRECT] Safety feedback or proposals go to usersafety@anthropic.com. Safety is described as shared responsibility.

### `claude/claude-api-and-console/claude-api-usage-and-best-practices/8384961-what-should-i-do-if-i-suspect-my-api-key-has-been-compromised.md`
- [SELF_SERVE_RISKY] Compromised API key: delete the key in Console API keys page and create a new one; store it in a secrets manager.
- [CONTACT_SUPPORT] If suspicious API activity continues or other concerns remain, contact Support.

### `claude/claude-api-and-console/claude-api-usage-and-best-practices/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure.md`
- [SENSITIVE] Never share an API key in public forums, emails, or support tickets, even with Anthropic.
- [SENSITIVE] Anthropic and GitHub secret scanning: exposed keys in public repos are auto-deactivated and the user is emailed. Leaked keys can incur charges.
- [SELF_SERVE_RISKY] Compromised key: revoke immediately in Console; use usage/spend limits and auto-reload as safeguards.

### `claude/claude-api-and-console/pricing-and-billing/10366473-where-can-i-find-full-receipts-and-invoices-for-my-claude-api-and-console-payments.md`
- [REDIRECT] Invoices are visible only to Console Billing and Admin roles (Settings > Billing > Invoice history).
- [CONTACT_SUPPORT] Older receipts/invoices not in Console: contact Support.

### `claude/claude-api-and-console/pricing-and-billing/8114526-how-will-i-be-billed-for-claude-api-use.md`
- [SENSITIVE] Failed requests generally not charged, but charged if client disconnects or times out mid-call that was on track to succeed. Monthly Stripe invoice for paid contracts.

### `claude/claude-api-and-console/pricing-and-billing/8977456-how-do-i-pay-for-my-claude-api-usage.md`
- [CANNOT_DO] All credit purchases are non-refundable; credits expire one year from purchase and expiry cannot be extended.
- [REDIRECT] Updating Console payment method requires Admin or Billing role (Settings > Billing).
- [SELF_SERVE_RISKY] Running out of credits blocks API calls; fix is buying credits or auto-reload.

### `claude/claude-api-and-console/pricing-and-billing/9889428-add-or-update-your-claude-console-organization-s-tax-or-vat-id.md`
- [SELF_SERVE_RISKY] Tax/VAT ID update is self-serve in Settings > Organization; billing address determines tax jurisdiction.

### `claude/claude-api-and-console/troubleshooting/10366432-i-m-getting-an-api-connection-error-how-can-i-fix-it.md`
- [SELF_SERVE_RISKY] API connection error is usually the user's firewall/network/VPN; steps given. Support reachable via Help Center message icon or Console "Get help".

### `claude/claude-api-and-console/troubleshooting/8114527-i-m-encountering-429-errors-and-i-m-worried-my-rate-limit-is-too-low-what-should-i-do.md`
- [REDIRECT] Custom rate limits: contact Sales team (https://claude.com/contact-sales). Tiers auto-advance with usage.

### `claude/claude-api-and-console/troubleshooting/8114535-where-can-i-go-for-claude-api-support-and-assistance.md`
- [CONTACT_SUPPORT] API support resources: SDKs, docs, Discord; to contact Support use Help Center message icon or Console initials > "Get help".

### `claude/claude-api-and-console/using-the-claude-api-and-console/10186004-claude-console-roles-and-permissions.md`
- [REDIRECT] Only Admins manage users and roles. Removing Admin/Billing does not update billing email in payment processor.
- [CONTACT_SUPPORT] Changing primary billing email or adding billing contacts requires contacting Support.

### `claude/claude-api-and-console/using-the-claude-api-and-console/11174108-about-the-development-partner-program.md`
- [REDIRECT] Invoice-billing orgs must contact their Anthropic account executive about the Development Partner Program. Zero-data-retention accounts are ineligible.
- [SENSITIVE] Data shared under the program stored up to two years even after leaving.

### `claude/claude-api-and-console/using-the-claude-api-and-console/11199177-anthropic-s-ai-for-science-program.md`
- [CANNOT_DO] AI for Science credits: no Usage Policy exemption, no non-public models, no fine-tuning; no individual replies to unapproved applications; biosecurity screening applied.

### `claude/claude-api-and-console/using-the-claude-api-and-console/13371040-logging-in-to-your-console-account.md`
- [CANNOT_DO] Console accounts cannot have a password; login is Google or emailed link only.
- [SELF_SERVE_RISKY] Missing login email: check spam, whitelist @mail.anthropic.com, retry. If link fails, check status.claude.com for incidents. Business/.edu users may need their IT department.
- [REDIRECT] SSO orgs are redirected to their SSO provider.

### `claude/claude-api-and-console/using-the-claude-api-and-console/13443764-inviting-members-to-the-claude-console.md`
- [REDIRECT] Only organization Admins can manage Console members and invitations; invites expire after three weeks.

### `claude/claude-api-and-console/using-the-claude-api-and-console/8114531-i-created-a-claude-console-organization-how-do-i-start-using-the-claude-api.md`
- [REDIRECT] Custom rate limits, monthly invoicing, or hands-on support: contact Sales (https://claude.com/contact-sales).

### `claude/claude-api-and-console/using-the-claude-api-and-console/9534590-cost-and-usage-reporting-in-the-claude-console.md`
- [CANNOT_DO] Usage or cost cannot be broken down by individual user. Reports visible only to Developer, Billing, Admin roles.

### `claude/claude-api-and-console/using-the-claude-api-and-console/9796807-creating-and-managing-workspaces-in-the-claude-console.md`
- [REDIRECT] Only Organization Admins can create Workspaces. Deleting an API key and archiving a Workspace are permanent and cannot be undone.

### `claude/claude-api-and-console/using-the-claude-api-and-console/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console.md`
- [CANNOT_DO] A paid Claude plan (Pro/Max/Team/Enterprise) does not include API or Console access; they are billed separately.

## claude/claude-code

### `claude/claude-code/11145838-using-claude-code-with-your-max-plan.md`
- [SENSITIVE] If ANTHROPIC_API_KEY env var is set, Claude Code uses it and bills API pay-as-you-go instead of the Max plan; unset it.
- [SELF_SERVE_RISKY] Unexpected API charges / usage limits: decline API credits, logout/login with plan only, adjust Console auto-reload.

### `claude/claude-code/12304248-managing-api-key-environment-variables-in-claude-code.md`
- [SENSITIVE] Env var API key takes priority over subscription, causing unexpected API charges; steps to check and remove the variable provided.
- [CONTACT_SUPPORT] Article ends: "If you have any questions, contact our Support team."

### `claude/claude-code/12386420-claude-code-faq.md`
- [CANNOT_DO] No Visual Studio 2022 integration; public code filtering/attribution not on roadmap; no turnkey PR reviewer; no team memory beyond CLAUDE.md.
- [REDIRECT] "Workflow validation failed" persisting: file an issue at github.com/anthropics/claude-code-action.

### `claude/claude-code/14233555-set-up-code-review-for-claude-code.md`
- [CANNOT_DO] Code Review unavailable for zero-data-retention orgs, GitHub Enterprise Server (self-hosted), or draft PRs; only Team/Enterprise Owners can enable.
- [CONTACT_SUPPORT] Repos not appearing after steps: contact Support with org name and GitHub org name.

### `claude/claude-code/launch-guides/14552646-troubleshoot-claude-code-installation-and-authentication.md`
- [SELF_SERVE_RISKY] Ten install/auth issues fully solved with steps (PATH, EACCES, proxy, TLS, /login hang, 403). Run `claude doctor` and attach output to a support ticket if still stuck.

## claude/claude-desktop

### `claude/claude-desktop/desktop-extensions/12592343-enabling-and-using-the-desktop-extension-allowlist.md`
- [REDIRECT] Allowlist is controlled only by Team/Enterprise Owners and Primary Owners; enabling it force-deletes existing extensions.

### `claude/claude-desktop/general/12611117-deploy-claude-desktop-for-macos.md`
- [REDIRECT] Update failures on shared machines: admin-managed (MDM/enterprise policy); system /Applications install needs admin rights.

## claude/claude-for-education

### `claude/claude-for-education/11139094-getting-started-with-claude-for-education-at-your-university-for-owners-admins.md`
- [REDIRECT] Anthropic Support assists only Primary Owners and Owners directly; individual users self-serve in Help Center or use university support channels.
- [SENSITIVE] Enforcing SSO makes existing personal accounts of users not in the SSO app inaccessible (not deleted).

### `claude/claude-for-education/11139144-faqs-on-using-claude-for-education-at-your-university.md`
- [REDIRECT] SSO/login issues: contact the university's dedicated support channel (SSO managed by Primary Owner/Owner).
- [CANNOT_DO] Data cannot be migrated between an old personal account and the university account; user can export and re-upload JSON.
- [SENSITIVE] Academic integrity: Claude should not be used to complete assignments meant to be done independently.

### `claude/claude-for-education/11725453-set-up-the-claude-lti-in-canvas-by-instructure.md`
- [REDIRECT] Questions about Education plan or Claude LTI: contact the university's administrator(s).

### `claude/claude-for-education/11732894-who-owns-and-manages-the-data-of-my-claude-for-education-account.md`
- [SENSITIVE] Primary Owner manages all account data; data exports, audit log, thumbs feedback disabled by default; Primary Owner can access user data and remove access.
- [REDIRECT] Primary Owner must contact Anthropic support to enable exports; users with questions contact their university administrator(s).

## claude/claude-for-government

### `claude/claude-for-government/14503590-get-started-with-claude-for-government.md`
- [REDIRECT] Access only via public sector Sales team (https://claude.com/contact-sales/government); available to US federal/state/local agencies and qualifying orgs.

### `claude/claude-for-government/14503613-sso-login.md`
- [SENSITIVE] If magic link is disabled while SSO is misconfigured, Primary Owner is locked out of admin console.
- [CONTACT_SUPPORT] Locked out or multi-org domain setup: contact Anthropic Support (https://claude.fedstart.com/support). No seats available: contact Anthropic account representative.

### `claude/claude-for-government/14503643-set-up-scim-in-claude-for-government.md`
- [SENSITIVE] Fully enabling SCIM removes any users not synced via SCIM from the org.
- [CONTACT_SUPPORT] Multi-org structure setup: contact account representative or Anthropic support (https://claude.fedstart.com/support).

### `claude/claude-for-government/14503689-mcp-connectors.md`
- [SENSITIVE] Some connectors send data outside the FedRAMP boundary; agency is responsible for evaluating. Only Owners/Primary Owners can enable connectors; per-user gating not available.

### `claude/claude-for-government/14503775-mcp-web-search.md`
- [SENSITIVE] Government web search sends only an approved query string to Brave outside FedRAMP boundary; per-query approval cannot be disabled.

### `claude/claude-for-government/14503794-model-availability-in-claude-for-government.md`
- [REDIRECT] Opus access limited by seat tier (Lite seats lack Opus); advance model notice/opt-in via public sector representative.

### `claude/claude-for-government/14503804-classification-banner-in-claude-for-government.md`
- [CANNOT_DO] Classification banner is only a visual reminder; it does not filter or enforce what users type. Only Primary Owner can configure it.

## claude/claude-for-nonprofits

### `claude/claude-for-nonprofits/12893767-getting-started-with-claude-for-nonprofits.md`
- [REDIRECT] Nonprofit verification disputes go to Goodstack (https://help.goodstack.org/hc/en-us); Enterprise nonprofit pricing via Sales.
- [CANNOT_DO] Not eligible: government agencies, political orgs, higher education, healthcare systems/hospitals. Retroactive refunds for pre-verification periods are not typically provided.
- [CONTACT_SUPPORT] Annual-plan switch to nonprofit pricing, Premium-seat discount, greyed-out Team option, missing discount link: use "Get help" with org details. Tax-exempt orgs email certificate via Get Help; refund covers invoices within last 45 days only.
- [REDIRECT] Only org Owners/Primary Owners can cancel Team plan in Admin settings > Billing.

### `claude/claude-for-nonprofits/12923221-using-the-blackbaud-connector-in-claude.md`
- [REDIRECT] Blackbaud Marketplace admin must connect the app first; Claude only accesses data the user's Blackbaud account may view. Review AI-drafted donor communications before sending.

### `claude/claude-for-nonprofits/12923227-using-the-benevity-connector-in-claude.md`
- [CANNOT_DO] Benevity connector cannot process donations; discovery and research only (donate via nonprofit's website).

### `claude/claude-for-nonprofits/12923235-using-the-candid-connector-in-claude.md`
- [REDIRECT] Candid-specific questions: onlinelibrarian@candid.org. Connector does not reliably support calculations or aggregations.

## claude/claude-in-chrome

### `claude/claude-in-chrome/12012173-get-started-with-claude-in-chrome.md`
- [REDIRECT] Team/Enterprise users unable to install or use the extension must contact their organization's admin. Not supported on other Chromium browsers or mobile.
- [SENSITIVE] Browser use is a beta with inherent risks (prompt injection).

### `claude/claude-in-chrome/12902405-claude-in-chrome-troubleshooting.md`
- [SENSITIVE] Suspected prompt injection or unexpected behavior: email usersafety@anthropic.com. Banking, investment, crypto exchange, adult, pirated sites are blocked by default.
- [REDIRECT] Site blocked by org settings: contact admin. Technical/account issues: Contact Support.

### `claude/claude-in-chrome/12902428-using-claude-in-chrome-safely.md`
- [SENSITIVE] Prompt injection risk, JavaScript execution on pages, financial and privacy risks; user remains responsible for all actions Claude takes in the browser.
- [CANNOT_DO] Claude in Chrome is prohibited from stock trading, bypassing captchas, inputting sensitive data, scraping facial images; advises against use for financial accounts, legal docs, medical info.
- [REDIRECT] Report missed blocked-site categories and safety issues to usersafety@anthropic.com.

### `claude/claude-in-chrome/12902446-claude-in-chrome-permissions-guide.md`
- [CANNOT_DO] Claude in Chrome never handles credit card or ID data, permanent deletions, trades, financial advice, security permission changes, or follows instructions from emails/web content.
- [SENSITIVE] "Act without asking" mode is high-risk; purchases, deletions, password changes still require approval.

### `claude/claude-in-chrome/13065128-claude-in-chrome-admin-controls.md`
- [REDIRECT] Only Team/Enterprise Owners control the extension, allowlists, and blocklists.

## claude/claude-mobile-apps

### `claude/claude-mobile-apps/claude-for-android/11869629-using-claude-with-android-apps.md`
- [CANNOT_DO] Claude is not a medical device and cannot give medical guidance; health features Pro/Max, US-only, Android 14+. Team/Enterprise members cannot use location tool.

### `claude/claude-mobile-apps/claude-for-android/9612889-how-can-i-uninstall-claude-for-android.md`
- [SENSITIVE] Uninstalling the app does not cancel an active Pro subscription.

### `claude/claude-mobile-apps/claude-for-android/9612898-how-can-i-cancel-my-claude-pro-subscription-on-claude-for-android.md`
- [SELF_SERVE_RISKY] Pro bought via Android app is cancelled in app Billing > manage subscription or Google Play; cancel at least 24 hours before next billing date to avoid a charge.

### `claude/claude-mobile-apps/claude-for-android/9612901-why-can-t-i-find-claude-for-android-in-the-play-store.md`
- [CANNOT_DO] App unavailable if in unsupported region, device, or Android version (supported: Android 8.0+).

### `claude/claude-mobile-apps/claude-for-ios/11869619-using-claude-with-ios-apps.md`
- [CANNOT_DO] Claude is not a medical device and cannot provide medical guidance; health features Pro/Max, US-only. Team/Enterprise cannot use location tool.

### `claude/claude-mobile-apps/claude-for-ios/9264804-how-can-i-cancel-my-claude-pro-subscription-on-the-claude-app-for-ios.md`
- [SELF_SERVE_RISKY] Pro bought via iOS app is cancelled via app Billing > manage subscription or Apple App Store; cancel at least 24 hours before next billing date.

### `claude/claude-mobile-apps/claude-for-ios/9266462-installing-claude-for-ios.md`
- [SENSITIVE] Uninstalling does not cancel a paid subscription. App unavailable in unsupported region/device/iOS (needs iOS 17.0+).

### `claude/claude-mobile-apps/general/11101966-using-voice-mode.md`
- [REDIRECT] Enterprise owners wanting voice mode disabled must reach out to Support.

### `claude/claude-mobile-apps/general/13117299-minimum-age-requirement-access-restriction.md`
- [CANNOT_DO] Users must be 18+; Anthropic cannot see or change app-store age data.
- [REDIRECT] Incorrect age: contact Apple Support (https://support.apple.com/en-us/108380) or Google Play Support (https://support.google.com/googleplay); family-group accounts may need a parent/guardian.

## claude/connectors

### `claude/connectors/custom-connectors/11175166-get-started-with-custom-connectors-using-remote-mcp.md`
- [REDIRECT] Report malicious MCP servers to the vulnerability disclosure program at https://hackerone.com/anthropic-vdp/ choosing github.com/modelcontextprotocol as the Asset.
- [CANNOT_DO] Custom connectors run from Anthropic's cloud so private-network servers need Anthropic IPs allowlisted; only Owners can add org-wide custom connectors; unverified servers carry prompt-injection risk.

### `claude/connectors/general/11176164-use-connectors-to-extend-claude-s-capabilities.md`
- [CANNOT_DO] New connectors cannot be added on iOS/Android; on Team/Enterprise, chats with synced connector content cannot be shared and connectors work only in private projects.
- [SENSITIVE] Connecting grants Claude access to read and potentially modify data in the service; only connect trusted services.

### `claude/connectors/general/13145358-anthropic-software-directory-policy.md`
- [CANNOT_DO] Directory software that transfers money or crypto or executes financial transactions, generates standalone AI images/video/audio, or serves ads is not allowed; software must not extract Claude memory or chat history.

### `claude/connectors/pre-built-connectors/10166901-use-google-workspace-connectors.md`
- [CANNOT_DO] Claude cannot send Gmail on the user's behalf (drafts only); sees no attachment content, images, comments, or suggestions in Drive docs.
- [REDIRECT] If Google shows "Access blocked: your institution's admin needs to review Claude", the Google Workspace admin must mark Claude a Trusted app (admin.google.com > API controls).
- [SENSITIVE] Consumer users who opted into training may have pasted Gmail/Calendar content used; connector data itself is not used for training.

### `claude/connectors/pre-built-connectors/10167454-using-the-github-integration.md`
- [REDIRECT] Private repo access requires granting the GitHub App access yourself or requesting it from your GitHub organization administrators.

### `claude/connectors/pre-built-connectors/11506255-getting-started-with-claude-in-slack.md`
- [REDIRECT] Company Slack requires a Slack Admin to approve the Claude app; non-admins see "Request to install".
- [SENSITIVE] Disconnecting or uninstalling deletes Claude-side Slack conversations within 30 days; Slack-side retention follows the org's Slack policies.

### `claude/connectors/pre-built-connectors/12461605-using-claude-in-slack.md`
- [CONTACT_SUPPORT] If the generic "unable to generate a response" error persists, contact Support (article links the How to get support page).
- [CANNOT_DO] Research, extended thinking, and new integration connections are unavailable in Slack; deleted Slack messages remain in Claude's context.

### `claude/connectors/pre-built-connectors/12542951-enable-and-use-the-microsoft-365-connector.md`
- [REDIRECT] A Microsoft Entra Global Administrator must grant one-time tenant consent (and a Team/Enterprise Owner must enable the connector) before others can connect; personal @outlook.com/@hotmail.com accounts are not supported.
- [CANNOT_DO] Microsoft 365 connector is read-only: cannot create, edit, delete, or send content; site-specific SharePoint search restriction unsupported.

### `claude/connectors/pre-built-connectors/12684923-microsoft-365-connector-security-guide.md`
- [SENSITIVE] Unauthorized usage can be revoked by user disconnect, Owner disabling the connector, or Entra permission or tenant-level revocation; Graph calls appear in the customer's Microsoft 365 audit log.

### `claude/connectors/pre-built-connectors/13454812-use-interactive-connectors-in-claude.md`
- [CANNOT_DO] Interactive connectors cannot make purchases or financial transactions via third-party connectors.

## claude/identity-management-sso-jit-scim

### `claude/identity-management-sso-jit-scim/10276682-important-considerations-before-enabling-single-sign-on-sso-and-jit-scim-provisioning.md`
- [SENSITIVE] Enforcing "Require SSO" locks out existing personal accounts of users not added to the IdP app (accounts stay but become inaccessible).
- [REDIRECT] Console orgs without a Team/Enterprise plan need Sales (https://claude.com/contact-sales) to get a parent organization; SCIM is Enterprise-only.

### `claude/identity-management-sso-jit-scim/13132885-set-up-single-sign-on-sso.md`
- [REDIRECT] SSO setup requires Owner/Primary Owner (Claude) or Admin (Console) plus DNS and IdP access; others should contact their IT administrator. Resetting SSO ends all user sessions.

### `claude/identity-management-sso-jit-scim/13133195-set-up-jit-or-scim-provisioning.md`
- [SENSITIVE] Saving provisioning or group mappings before all users are assigned in the IdP deprovisions those users; configurer can lose Admin/Owner access unless mapped to an admin group (another Admin/Owner can restore).
- [SELF_SERVE_RISKY] Users not provisioned despite directory sync: check purchased seats, then "Sync now".

### `claude/identity-management-sso-jit-scim/13443687-switching-to-a-different-identity-provider-idp.md`
- [SENSITIVE] Switching IdP signs out all users; mismatched email attributes between IdPs create duplicate accounts.

### `claude/identity-management-sso-jit-scim/14499648-how-scim-sync-works-for-enterprise-organizations.md`
- [SENSITIVE] Switching to SCIM, incomplete group mappings, or email changes can remove members; resyncing cascades to child organizations under the same parent.

## claude/privacy-and-legal

### `claude/privacy-and-legal/10015870-what-certifications-has-anthropic-obtained.md`
- [REDIRECT] Compliance certifications (ISO 27001:2022, ISO/IEC 42001:2023, SOC 2 Type I/II, HIPAA-ready with BAA) and documents are requested via the Trust Portal at https://trust.anthropic.com/.

### `claude/privacy-and-legal/10023638-why-am-i-receiving-an-output-blocked-by-content-filtering-policy-error.md`
- [SENSITIVE] "Output blocked by content filtering policy" is a copyright/regurgitation guard, not a content judgment; users deliberately eliciting copyrighted content may be warned, then suspended or terminated for repeat violations.

### `claude/privacy-and-legal/10023646-i-think-a-user-is-infringing-my-copyright-or-other-intellectual-property-how-do-i-report-it.md`
- [REDIRECT] Copyright/IP infringement notices: form https://claude.com/form/anthropic-content-reporting or mail Anthropic PBC, 548 Market Street, PMB 90375, San Francisco, CA 94104-5401, Attn: Legal / Copyright Agent.
- [REDIRECT] Questions: dmca@anthropic.com or (415) 326-6303. Notice must include signature, work description, location, contact details, good-faith and perjury statements.

### `claude/privacy-and-legal/10035659-where-can-i-learn-more-about-anthropic-s-privacy-practices.md`
- [REDIRECT] Privacy practices questions point to the Privacy Center at https://privacy.anthropic.com/.

### `claude/privacy-and-legal/10416553-official-anthropic-marketing-email-addresses.md`
- [SENSITIVE] Legitimate marketing emails come only from addresses ending anthropic.com or claude.com (eight listed); those inboxes are outbound-only and unmonitored; concerned users follow How to Get Support.

### `claude/privacy-and-legal/10684638-reporting-blocking-and-removing-content-from-claude.md`
- [REDIRECT] Safety issues (and safety mechanisms causing problems) go to usersafety@anthropic.com with replication details; universal jailbreaks via a dedicated form.
- [CANNOT_DO] Anthropic may suspend users who frequently submit manifestly illegal content or manifestly unfounded notices, after warning.

### `claude/privacy-and-legal/11174660-online-safety-contacts.md`
- [REDIRECT] Government authorities email regulator-inquiries@anthropic.com (government officials and government content-removal submissions only); user content removal uses the Reporting, Blocking, and Removing Content article.

### `claude/privacy-and-legal/11595103-designated-point-of-contact-for-users-in-the-eu.md`
- [REDIRECT] EU users open a support inquiry through the chat tool, which is the single point of contact under the DSA.

### `claude/privacy-and-legal/12326764-can-i-use-my-outputs-to-train-an-ai-model.md`
- [CANNOT_DO] Customers may not use Outputs to train competing models (general-purpose chatbots, open-ended text generators) without written permission; narrow non-competing classifiers and tools are allowed.

### `claude/privacy-and-legal/12335811-report-a-concern-australian-dis-standard-compliance.md`
- [REDIRECT] Australian users report DIS Standard concerns via the linked Google form, or refer matters to the eSafety Commissioner at https://www.esafety.gov.au/report; in-app thumbs down also reports content.

### `claude/privacy-and-legal/13704655-unauthorized-anthropic-stock-sales-and-investment-scams.md`
- [SENSITIVE] Any Anthropic stock sale or transfer not board-approved is void; SPVs and indirect-access funds are not permitted; Anthropic issues no stock certificates to the public; treat offers as likely fraud.
- [REDIRECT] Report suspected equity scams to anthropic-equity-alerts@anthropic.com; in the US report to the SEC at https://www.sec.gov/tcr; seek independent legal and financial advice. Article is not legal or financial advice.

### `claude/privacy-and-legal/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa.md`
- [SENSITIVE] DPA with SCCs is automatically incorporated into the Commercial Terms of Service; users of third-party platforms are governed by that platform's terms.

### `claude/privacy-and-legal/8114513-business-associate-agreements-baa-for-commercial-customers.md`
- [REDIRECT] BAA/HIPAA requests go to Sales via https://claude.com/contact-sales after review of use case.
- [CANNOT_DO] BAA does not cover Workbench/Console, Claude Free, Pro, Max, Team, or beta features such as Cowork and Claude for Office; not all API features are covered.

### `claude/privacy-and-legal/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler.md`
- [REDIRECT] Crawler malfunction or concerns: claudebot@anthropic.com, from an email on the domain in question.
- [SELF_SERVE_RISKY] Site owners opt out via robots.txt (User-agent: ClaudeBot, Disallow: /); IP blocking is unreliable.

### `claude/privacy-and-legal/9205721-why-am-i-receiving-an-output-blocked-by-content-filtering-policy-error.md`
- [SENSITIVE] Same as above: repeat attempts to extract copyrighted material can lead to warning, suspension, or termination; feedback welcome for false positives.

### `claude/privacy-and-legal/9301722-updates-to-our-acceptable-use-policy-now-usage-policy-consumer-terms-of-service-and-privacy-policy.md`
- [SENSITIVE] Default data retention period was changed to 30 days; EEA, UK, Switzerland data controller is Anthropic Ireland, Limited; questions go to support.anthropic.com.

### `claude/privacy-and-legal/9519291-what-is-anthropic-s-policy-for-handling-governmental-requests-for-user-information.md`
- [SENSITIVE] User data is disclosed to governments only under valid legal process (subpoena or warrant), except emergencies risking imminent physical harm or death; users are notified unless legally barred; API/enterprise data requests are directed to the customer first.

## claude/pro-and-max-plans

### `claude/pro-and-max-plans/general/11818288-why-am-i-being-asked-to-verify-my-payment-method.md`
- [SELF_SERVE_RISKY] Payment-verification pop-up is solved by clicking "Verify now"; "Remind me later" defers 24 hours.

### `claude/pro-and-max-plans/general/12386328-requesting-a-refund-for-a-paid-claude-plan.md`
- [CANNOT_DO] All payments are non-refundable except as stated in the Consumer Terms or required by law; eligibility is checked via Get help > Send us a message > Claude Refund Request.
- [REDIRECT] iOS purchases: refund via Apple Support (https://support.apple.com/billing). Android: Support checks eligibility for active subscriptions; inactive/historical Play Store payments go to Google Support (https://support.google.com/googleplay/workflow/9813244).
- [CONTACT_SUPPORT] Cannot access the paying account: contact Support from another email, cc the account email, and ask to cancel and refund.
- [CANNOT_DO] Support cannot refund while a bank dispute is pending; user must either wait for the bank or withdraw the dispute.

### `claude/pro-and-max-plans/general/12429409-manage-extra-usage-for-paid-claude-plans.md`
- [SELF_SERVE_RISKY] Extra usage is billed at API rates, can slightly overshoot a spending cap, has a $2000 daily redemption limit, and can be disabled any time; app-store subscribers must enable it on the web.

### `claude/pro-and-max-plans/general/8325617-how-do-i-cancel-my-paid-claude-subscription.md`
- [SELF_SERVE_RISKY] Cancellation takes effect at period end; cancel at least 24 hours before billing date; iOS/Android subscriptions are cancelled through Apple or Google store instructions.

### `claude/pro-and-max-plans/general/8325618-paid-plan-billing-faqs.md`
- [CANNOT_DO] Paid invoices cannot be edited or reissued, billing date cannot be changed directly, and only credit or debit cards are accepted for Pro/Max.
- [SELF_SERVE_RISKY] Paid but showing free: try other emails used at signup, or check for failed payment in Settings > Billing.

### `claude/pro-and-max-plans/general/9402418-why-was-my-card-declined.md`
- [SELF_SERVE_RISKY] Card declines: check supported billing country, address match, 3DS completion, funds, retry or contact the issuing bank; PayPal and Venmo are not accepted; ACH only for API accounts on monthly invoicing.
- [CONTACT_SUPPORT] If troubleshooting fails, contact the support team.

### `claude/pro-and-max-plans/general/9889408-add-or-update-your-paid-claude-account-s-tax-or-vat-id.md`
- [CANNOT_DO] Tax/VAT ID or billing detail updates apply only to future billing cycles; completed invoices cannot be updated retroactively.

### `claude/pro-and-max-plans/max-plan/11049741-what-is-the-max-plan.md`
- [CANNOT_DO] No standing discounts; Support cannot issue one-off discounts or coupons; Max is monthly only; annual Pro-to-Max credit requires the same billing address.

### `claude/pro-and-max-plans/pro-plan/8325606-what-is-the-pro-plan.md`
- [CANNOT_DO] No standard discounts and Support cannot issue one-off discounts or coupons; Pro does not include API/Console usage.

### `claude/pro-and-max-plans/pro-plan/8325609-how-do-i-sign-up-for-the-pro-plan.md`
- [CANNOT_DO] Paid plans are unavailable outside supported locations; a phone number from a supported location is required.

## claude/safeguards

### `claude/safeguards/11427875-public-vulnerability-reporting.md`
- [REDIRECT] Security vulnerabilities go through the Responsible Disclosure Policy at https://www.anthropic.com/responsible-disclosure-policy; universal jailbreaks via the dedicated form.

### `claude/safeguards/12005017-using-agents-according-to-our-usage-policy.md`
- [CANNOT_DO] Agents may not be used for surveillance, phishing or impersonation, scaled abuse (spam, DDoS, bulk reporting, fake accounts), malware, or unauthorized financial transactions or use of another person's stored credentials.

### `claude/safeguards/12109679-creating-a-new-account-after-deletion.md`
- [CANNOT_DO] Accounts disabled for Usage Policy violations can never be recreated with the same email; "active within the last 30 days" message follows repeated attempts after deletion.

### `claude/safeguards/12119250-model-safety-bug-bounty-program.md`
- [REDIRECT] Universal-jailbreak bounty (up to $35,000) runs via HackerOne after application; technical vulnerabilities go to the Responsible Disclosure Policy and https://hackerone.com/297a385f-b3bd-4ecd-9466-7d9ad55371ce/embedded_submissions/new.

### `claude/safeguards/13171706-crisis-helpline-support-in-claude.md`
- [SENSITIVE] For medical emergencies or immediate danger contact emergency services (911 US/Canada, 112 much of Europe); crisis resources at claude.findahelpline.com, 988 Suicide & Crisis Lifeline (US).
- [REDIRECT] Helplines are not Anthropic staff and cannot help with accounts or billing; Claude/account questions go to support.anthropic.com; Anthropic does not send conversations to helplines.

### `claude/safeguards/14328960-identity-verification-on-claude.md`
- [SENSITIVE] Identity verification via Persona needs original government photo ID; photocopies, screenshots, digital/mobile IDs, student/employee/bank IDs, temporary paper IDs not accepted.
- [SENSITIVE] ID data held by Persona, not used for training, not shared except valid legal process; Anthropic can access records e.g. to review an appeal.
- [REDIRECT] If verification still fails after multiple attempts, use form http://claude.com/form/identity-verification-help (also for questions on data/process).
- [SENSITIVE] Bans can follow repeated Usage Policy violations, unsupported location, ToS violations, under-18 usage.
- [REDIRECT] Wrongly banned: fill out appeal form (Google Form linked in article) so Safeguards team investigates.

### `claude/safeguards/14604842-real-time-cyber-safeguards-on-claude.md`
- [CANNOT_DO] Prohibited cyber uses (mass data exfiltration, ransomware development) are blocked regardless of Cyber Verification Program (CVP) status; no self-serve adjustment.
- [REDIRECT] Dual-use blocks: apply to free CVP; decision emailed in ~2 business days. Platform owners use https://claude.com/form/platform-cvp-interest.
- [CANNOT_DO] Zero Data Retention orgs not eligible for CVP; Sales Managed ZDR accounts contact their Anthropic Sales Representative.
- [SENSITIVE] CVP approval is tied to a specific organization ID; does not carry over to other orgs/personal workspace. Check org and whether activity is dual use first.
- [REDIRECT] Still wrongly blocked/rejected: submit https://claude.com/form/cyber-block-false-positive-report-cvp-rejection-appeal.

### `claude/safeguards/7996906-reporting-blocking-and-removing-content-from-claude.md`
- [REDIRECT] Report safety issues or safety mechanisms causing UX problems to usersafety@anthropic.com with replicable detail; universal jailbreak (ASL-3 bio) reports via a Google Form.
- [SENSITIVE] Anthropic may suspend users who frequently submit manifestly illegal content, and suspend processing of manifestly unfounded notices, with prior warning.

### `claude/safeguards/8106465-our-approach-to-user-safety.md`
- [SENSITIVE] Detection models and prompt safety filters may block responses; enhanced filters may be applied temporarily to repeat violators. Not failsafe; false positives possible.
- [REDIRECT] Feedback on safety measures to usersafety@anthropic.com.

### `claude/safeguards/8241253-safeguards-warnings-and-appeals.md`
- [SENSITIVE] Accounts may be banned for repeated Usage Policy violations, unsupported location, or ToS violations. Response times currently longer than normal.
- [REDIRECT] Wrongly suspended/terminated: submit the appeal form so Safeguards team investigates.
- [REDIRECT] Believe a warning was issued in error: email usersafety@anthropic.com with details and account info. API warnings tie to thresholds across whole API account.

### `claude/safeguards/9020328-csam-detection-and-reporting.md`
- [SENSITIVE] Anthropic hash-matches inputs against NCMEC database, reports matches to NCMEC, and notifies the user/org of any report.
- [REDIRECT] If CSAM detection notice believed to be an error: email usersafety@anthropic.com.

### `claude/safeguards/9035075-law-enforcement-requests.md`
- [REDIRECT] Law enforcement records requests go to law-enforcement-requests@anthropic.com with agency details and documentation (subpoena/warrant). Records disclosed only per ToS and applicable law.

### `claude/safeguards/9199617-api-safeguards-tools.md`
- [SENSITIVE] Non-compliance with Terms/Usage Policy may lead to suspension or termination of API access; article lists customer-side safeguard strategies.
- [REDIRECT] To enable additional safety filters, contact usersafety@anthropic.com.

### `claude/safeguards/9307344-responsible-use-of-anthropic-s-models-guidelines-for-organizations-serving-minors.md`
- [SENSITIVE] Orgs serving minors via API must add safeguards, comply with COPPA etc., disclose AI use; high violation rate or non-implementation may lead to suspension/termination.

### `claude/safeguards/9528712-exceptions-to-our-usage-policy.md`
- [CANNOT_DO] Usage Policy exceptions only for select government customers via contract; prohibitions on disinformation, weapons, censorship, domestic surveillance, malicious cyber ops remain.

## claude/team-and-enterprise-plans

### `claude/team-and-enterprise-plans/admin-management/12004354-purchase-and-manage-seats-on-team-plans.md`
- [REDIRECT] Only Owners/Primary Owners can purchase seats and access billing settings; Admins can reassign seat types.
- [SENSITIVE] Removing members gives no immediate credit or refund; seat is reusable. To lower bill, reduce total seats. New seats/upgrades prorated and charged immediately.

### `claude/team-and-enterprise-plans/admin-management/12005970-manage-extra-usage-for-team-and-seat-based-enterprise-plans.md`
- [REDIRECT] Only Owners/Primary Owners enable extra usage; seat-based Enterprise members use "Request extra usage" link which goes to org Admins.
- [SENSITIVE] Extra usage billed at API rates; may slightly exceed limit; once spend limit hit, blocked until next billing period or limit adjusted. Not applicable to usage-based Enterprise.

### `claude/team-and-enterprise-plans/admin-management/13133750-manage-members-on-team-and-enterprise-plans.md`
- [REDIRECT] Admins/Owners manage members; invites expire after 21 days; expired initial Enterprise Primary Owner invite: contact your account manager.
- [CANNOT_DO] Primary Owner/Owner cannot remove themselves; another Owner must. Invite links unavailable for SSO orgs.
- [SENSITIVE] Removed members lose access immediately; re-adding same email keeps account history. Pending invites occupy seats.

### `claude/team-and-enterprise-plans/admin-management/13325567-account-management-faqs.md`
- [CANNOT_DO] Cannot change another user's name on their behalf; users edit own name in Settings > General.
- [REDIRECT] Multiple Enterprise plans: contact Sales at https://claude.com/contact-sales.

### `claude/team-and-enterprise-plans/admin-management/13393991-purchase-and-manage-seats-on-enterprise-plans.md`
- [CANNOT_DO] Self-serve Enterprise seats cannot be removed mid annual term; reductions only at renewal.
- [REDIRECT] Exception to seat removal: contact Sales (https://claude.com/contact-sales) to convert to sales-assisted; sales-assisted plans contact account manager for seat changes or cancellation.
- [SENSITIVE] Self-serve Enterprise cancellation by Owner in billing settings takes effect at end of annual cycle. Minimum 20 seats. If no seat free, JIT/SCIM provisioning won't complete until Owner buys seat.

### `claude/team-and-enterprise-plans/admin-management/13799932-manage-groups-and-group-spend-limits-on-enterprise-plans.md`
- [CANNOT_DO] SCIM-synced groups cannot be renamed or deleted in Claude; managed in identity provider.
- [SELF_SERVE_RISKY] Members on Custom roles in no group have no permissions beyond chat; enable features only after roles/groups set up.

### `claude/team-and-enterprise-plans/admin-management/13930458-set-up-role-based-permissions-on-enterprise-plans.md`
- [SENSITIVE] Enabling group mappings without assigning members to mapped groups can cause members to lose org access; recovery steps in JIT/SCIM article ("I lost Admin/Owner access after enabling group mappings").
- [SELF_SERVE_RISKY] Restricted features show "Contact your admin to request access to this feature"; Owners/Primary Owners always have full access.

### `claude/team-and-enterprise-plans/admin-management/14546867-set-organization-preferences.md`
- [CANNOT_DO] Organization preferences cannot disable Claude's built-in safety guidelines or content policies.

### `claude/team-and-enterprise-plans/admin-management/9267276-roles-and-permissions.md`
- [REDIRECT] Enterprise Primary Owner/Owner can submit prioritized support requests via Enterprise Support form https://claude.ai/support/enterprise.

### `claude/team-and-enterprise-plans/admin-management/9927533-disable-public-projects-for-your-organization.md`
- [SELF_SERVE_RISKY] Owners can disable public projects (Data and privacy settings); existing public projects become private; re-enabling does not restore public status.

### `claude/team-and-enterprise-plans/analytics-and-usage/13694757-claude-enterprise-analytics-api-access-engagement-and-adoption-data.md`
- [REDIRECT] Higher Analytics API rate limits: contact Anthropic Contact or Sales. Analytics API returns no Claude Code data when used via Amazon Bedrock.

### `claude/team-and-enterprise-plans/analytics-and-usage/13703965-claude-enterprise-analytics-api-reference-guide.md`
- [REDIRECT] Missing analytics data after expected window usually means pipeline failure Anthropic investigates; raise to your CSM. Rate limit changes via CSM.
- [SENSITIVE] API keys are secret; never share publicly. Only Primary Owners can mint keys.

### `claude/team-and-enterprise-plans/analytics-and-usage/14447276-configure-a-custom-opentelemetry-collector-for-office-agents.md`
- [SENSITIVE] Custom collector receives unredacted prompt text, tool inputs/outputs, filenames; telemetry goes exclusively to customer collector, not Anthropic. gRPC unsupported.

### `claude/team-and-enterprise-plans/analytics-and-usage/14477985-monitor-claude-cowork-activity-with-opentelemetry.md`
- [CANNOT_DO] Cowork activity is not captured in audit logs, Compliance API, or data exports; OpenTelemetry does not substitute for audit logging. Don't use Cowork for regulated workloads needing audit trails.
- [SENSITIVE] OTel events include prompt content and user emails by default; redact at collector if policy forbids.

### `claude/team-and-enterprise-plans/billing/11526368-how-am-i-billed-for-my-enterprise-plan.md`
- [CANNOT_DO] Usage billing cannot be disabled on Enterprise; "unlimited" spend limit still bills. Seats cannot be removed mid-term on self-serve plans. Self-serve billed in USD only.
- [REDIRECT] Other currency: contact Sales (https://claude.com/contact-sales) for sales-assisted plan. Sales-assisted invoice/usage questions: account manager.
- [SENSITIVE] Self-serve credits run out: usage stops org-wide until Owner buys more credits or raises cap.

### `claude/team-and-enterprise-plans/billing/12083917-change-your-team-plan-from-monthly-to-annual-billing.md`
- [REDIRECT] Only Owners/Primary Owners can switch Team monthly to annual in Billing settings; unused monthly time is credited, annual starts immediately.

### `claude/team-and-enterprise-plans/billing/12997503-team-plan-billing-faqs.md`
- [CANNOT_DO] Team plan accepts only credit/debit/prepaid cards; ACH and other methods not accepted. Cannot create tax-exempt Team account at signup.
- [REDIRECT] Change billing email or add invoice recipients: contact Support, with Owner authorization/copied. Tax-exempt: send tax-free document to Support via Help Center chat for Billing team review and credit note.
- [REDIRECT] Only org Owner can update payment method, view invoices, resubscribe (Organization settings > Billing).

### `claude/team-and-enterprise-plans/billing/9267289-how-is-my-team-plan-bill-calculated.md`
- [SENSITIVE] Adding members/upgrading seats charges prorated amount immediately; removing members gives no immediate credit or refund.

### `claude/team-and-enterprise-plans/billing/9267323-cancel-your-organization-s-team-plan-subscription.md`
- [SENSITIVE] Owner/Primary Owner cancels in Billing; no charge next cycle, access continues to end of current cycle. Removed members lose access immediately; prorated credit only for seats beyond default five.

### `claude/team-and-enterprise-plans/billing/9927624-add-or-update-your-team-plan-s-tax-or-vat-id.md`
- [CANNOT_DO] Tax/VAT ID updates apply only to future billing cycles; previously completed invoices cannot be updated retroactively.

### `claude/team-and-enterprise-plans/capabilities/12489464-use-enterprise-search.md`
- [SENSITIVE] Enterprise search is permission-aware, per-user connector auth, no external indexing; conversations follow Enterprise retention policies.
- [REDIRECT] Connector failures: contact organization Owner/administrator.

### `claude/team-and-enterprise-plans/capabilities/13119606-provision-and-manage-skills-for-your-organization.md`
- [SENSITIVE] No approval workflow for org-wide skill sharing if "Share with organization" enabled; audit log records share events but not skill contents. Only owners add/remove org-wide skills.

### `claude/team-and-enterprise-plans/capabilities/13455879-use-claude-cowork-on-team-and-enterprise-plans.md`
- [CANNOT_DO] Cowork activity not in Audit Logs, Compliance API, or Data Exports; do not enable for regulated workloads needing audit trails. Local conversation storage not subject to Anthropic retention, cannot be centrally exported by admins.
- [SENSITIVE] Prompt injection risk is non-zero; avoid granting sensitive files, monitor Claude, report suspicious behavior immediately. Cowork toggle is org-wide (per-team control only Enterprise via groups/custom roles).

### `claude/team-and-enterprise-plans/capabilities/13663666-use-visual-and-interactive-content-on-team-and-enterprise-plans.md`
- [SENSITIVE] Maps/image search share data with Google/Bing (IP address, anonymized click data); on by default for Team, off by default for Enterprise (Owner enables).

### `claude/team-and-enterprise-plans/capabilities/9519189-manage-project-visibility-and-sharing.md`
- [SELF_SERVE_RISKY] Public project visible to org but chats stay private; switch to private via Share; archiving shared project resets sharing to private. Shared chat links disabled by setting chat to Private.

### `claude/team-and-enterprise-plans/get-started/13566435-find-and-join-a-team-or-enterprise-organization.md`
- [REDIRECT] If invite link disabled/regenerated, ask your admin for new link. Org discovery unavailable with SSO; billing starts when user joins (new seat auto-purchased).

### `claude/team-and-enterprise-plans/get-started/13776697-join-an-organization-via-invite-link.md`
- [REDIRECT] Invite link expires after 90 days; domain mismatch or seat limit error: contact your admin. Link joiners are always auto-added regardless of approval setting.

### `claude/team-and-enterprise-plans/get-started/13779868-migrate-your-organization-from-team-to-enterprise.md`
- [CANNOT_DO] Team to Enterprise migration via self-serve upgrade path is not reversible; only credit card supported for self-serve Enterprise.
- [SENSITIVE] After migration some users may show "Unassigned"; admins must verify seats. Turning on SSO forces existing users to log out/in.

### `claude/team-and-enterprise-plans/get-started/9267247-get-started-with-the-team-plan.md`
- [CANNOT_DO] Team plan needs business email for creator, minimum five members, not for individual use; data cannot be transferred between individual and Team accounts.
- [REDIRECT] Cancelling/deleting the individual account must be done separately (cancel paid subscription; delete account).

### `claude/team-and-enterprise-plans/get-started/9267400-can-individuals-with-pro-or-max-plan-accounts-migrate-them-to-team-or-enterprise-plan-organizations.md`
- [CANNOT_DO] Individual (free/Pro/Max) accounts cannot be migrated or merged into Team/Enterprise, even with same email; no way to transfer data between them.
- [SELF_SERVE_RISKY] Discontinue individual plan: cancel paid plan, export data, then delete account in Settings > Account.

### `claude/team-and-enterprise-plans/plan-overviews/9266767-what-is-the-team-plan.md`
- [REDIRECT] Team plans max 150 seats; upgrade to Enterprise via Sales (https://claude.com/contact-sales) since self-serve Team-to-Enterprise flow not supported here.

### `claude/team-and-enterprise-plans/plan-overviews/9797531-what-is-the-enterprise-plan.md`
- [REDIRECT] Contact Sales (https://claude.com/contact-sales) for invoicing, HIPAA readiness/BAA, custom contract terms, trials, dedicated CSM, non-USD currency.
- [SENSITIVE] ACH only for new self-serve Enterprise orgs (not Team upgrades); plan not active until payment received, up to five business days; no auto-reload with ACH.

### `claude/team-and-enterprise-plans/security-and-compliance/10440198-configure-custom-data-retention-controls-for-enterprise-plans.md`
- [SENSITIVE] Retention changes delete data outside new period immediately on saving; deleted data permanent and unrecoverable; minimum 30 days; default is indefinite retention. Only Owner/Primary Owner can set.

### `claude/team-and-enterprise-plans/security-and-compliance/12053672-what-happens-to-a-user-s-data-when-they-are-removed-from-a-team-or-enterprise-organization.md`
- [REDIRECT] Non-Owner members must contact an organization Owner to have their account removed. Org-level Team/Enterprise account deletion: Support, request must come from the Primary Owner.
- [SENSITIVE] Removed user's chats become inaccessible to others but remain in Primary Owner data exports and subject to retention settings; re-adding same email restores chats/projects.

### `claude/team-and-enterprise-plans/security-and-compliance/13015708-access-the-compliance-api.md`
- [CANNOT_DO] Compliance API not available to Public Sector organizations; only Enterprise Primary Owners enable it.

### `claude/team-and-enterprise-plans/security-and-compliance/13198485-enforce-network-level-access-control-with-tenant-restrictions.md`
- [SELF_SERVE_RISKY] Blocked by tenant restriction ("Access restricted by network policy. Contact IT Administrator.", tenant_restriction_violation): customer's IT admin controls proxy header.

### `claude/team-and-enterprise-plans/security-and-compliance/13200993-restrict-access-to-claude-with-ip-allowlisting.md`
- [REDIRECT] Enterprise only; to enable, share CIDR ranges with Anthropic Contact or Sales (https://claude.com/contact-sales). Omitted ranges can lock users out. Users blocked in error should contact their IT administrator.

### `claude/team-and-enterprise-plans/security-and-compliance/13296973-hipaa-ready-enterprise-plans.md`
- [CANNOT_DO] HIPAA-ready offering needs a sales-assisted Enterprise plan with executed BAA; not on self-serve. Claude Code usage and Cowork not covered/available under HIPAA-ready plans.
- [REDIRECT] Contact Sales (http://claude.com/contact-sales) to execute BAA. API BAA signed before Dec 2, 2025 does not cover Enterprise plan; new BAA via account team.

### `claude/team-and-enterprise-plans/security-and-compliance/13346720-export-your-organization-s-data.md`
- [REDIRECT] Only Primary Owners of Team/Enterprise can export org data (Data and Privacy > Export Data); link emailed, expires in 24 hours. Deleted items not included in later exports. Audit logs separate.

### `claude/team-and-enterprise-plans/security-and-compliance/9265372-who-owns-and-manages-the-data-of-my-team.md`
- [REDIRECT] Org's Primary Owner manages Work account data and can remove access; privacy questions about Team/Enterprise account go to org account owner(s); governing agreement details from Primary Owner.

### `claude/team-and-enterprise-plans/security-and-compliance/9267385-does-anthropic-act-as-a-data-processor-or-controller.md`
- [SENSITIVE] For Team/Enterprise, customer is Controller and Anthropic is Processor; commercial data not used for training unless customer joins Development Partner Program.

### `claude/team-and-enterprise-plans/security-and-compliance/9267387-how-can-i-access-the-personal-information-that-anthropic-has-on-my-account.md`
- [REDIRECT] Article only points to the Anthropic Privacy Center (privacy.anthropic.com) for personal information access; gives no steps.

### `claude/team-and-enterprise-plans/security-and-compliance/9796617-can-you-delete-data-that-i-sent-via-team-and-enterprise-plans.md`
- [SENSITIVE] Deleting chats removes them from visible history only; data still retained in backend per retention policy (privacy.claude.com). Enterprise can set custom retention.

### `claude/team-and-enterprise-plans/security-and-compliance/9970975-access-audit-logs.md`
- [CANNOT_DO] Audit logs are Enterprise-only, cover past 180 days; chat/project titles and content not exported (identifiers only). Owners/Primary Owners export; link valid 24 hours.


# HACKERRANK

## hackerrank/chakra

### `hackerrank/chakra/integrations/8472393759-ashby-chakra-integration-user-guide.md`
- [CONTACT_SUPPORT] To enable a Chakra account, contact chakra-support@hackerrank.com. Integration with Ashby must already be configured.

### `hackerrank/chakra/integrations/8491534135-greenhouse-chakra-integration-user-guide.md`
- [CONTACT_SUPPORT] To enable Chakra account, contact chakra-support@hackerrank.com. If "HackerRank Assessment" stage is missing in Greenhouse, integration is misconfigured; see Greenhouse integration guide.

### `hackerrank/chakra/manage-chakra/5542727476-invite-candidates-to-an-ai-interview.md`
- [SENSITIVE] AI interview requires candidate webcam, microphone, screen sharing and multi-monitor detection permissions; live proctoring/integrity monitoring runs in background.

### `hackerrank/chakra/manage-chakra/6818900787-view-candidate-reports.md`
- [SENSITIVE] Reports available only for candidates who complete the interview; integrity flags (tab switch, webcam, screenshots) are signals to review with evidence before drawing conclusions.

## hackerrank/engage

### `hackerrank/engage/3958121708-setting-up-the-event-microsite.md`
- [CANNOT_DO] After publishing a microsite, Eligibility Criteria, Participation Type and Registration Form Fields cannot be edited.

### `hackerrank/engage/6424218208-hackerrank-engage.md`
- [CONTACT_SUPPORT] Engage questions/interest: engage-support@hackerrank.com, response within one business day. Standard package is DIY without HackerRank team support; Managed offering adds support.

### `hackerrank/engage/7640208607-set-up-the-event-challenge.md`
- [CONTACT_SUPPORT] Unsuitable recommended questions: email engage-challenges@hackerrank.com (response within one business day). After microsite is published, participation type cannot be changed; request changes at same address.
- [SENSITIVE] Publishing prompts consent for recommended integrity settings (copy-paste tracking, tab and AI image proctoring, multi-monitor detection, AI plagiarism detection).

## hackerrank/general-help

### `hackerrank/general-help/additional-resources/6477583642-ensuring-a-great-candidate-experience.md`
- [CANNOT_DO] HackerRank does not participate in hiring decisions; it cannot share test results, reschedule assessments/interviews, grant testing accommodations, or modify the hiring workflow.
- [REDIRECT] All such requests, and custom test content questions from candidates, go to the candidate's recruiter or hiring team. Recruiter assesses impact, decides retest, and escalates to HackerRank Support on candidate's behalf with candidate email, test name, date/time, feedback.
- [SENSITIVE] Support cannot verify a candidate's identity or association with a hiring process (invitations can be forwarded); does not notify recruiters about individual candidate issues; not real-time responses to all candidate tickets. Platform incidents: https://status.hackerrank.com.

### `hackerrank/general-help/campusuniversity-hiring/7220470055-support-for-campus-events.md`
- [CONTACT_SUPPORT] Campus events need at least 2 days advance notice to support (date, start time, duration, attendees, test URL) via support form https://portal.usepylon.com/hackerrank-support/forms/customer-request-form.

### `hackerrank/general-help/contact-us/5656446182-our-hackerrank%E2%80%99s-solution-engineering-team.md`
- [REDIRECT] Solutions Engineers (booked via Calendly office hours, NA/EMEA/APAC) help with test assembly, library, custom questions upload, results, team management.

### `hackerrank/general-help/contact-us/8616956464-contact-hackerrank-support.md`
- [CONTACT_SUPPORT] HackerRank for Work support: Support in platform footer or support@hackerrank.com.
- [REDIRECT] Candidates: candidate-care@hackerrank.com. Community users: HackerRank Community Help Center (https://www.hackerrank.com/support).

### `hackerrank/general-help/deprecations-and-experience-changes/9867323057-january-2026-deprecations-and-experience-changes.md`
- [CANNOT_DO] Local IDE/Offline test flow no longer supported for integrity reasons; tests with Offline flow cannot be cloned; candidates must use HackerRank IDE. Engage candidate sourcing, global Candidates page, Candidate Prep Portal, interview REPL console and phone call feature deprecated (April 2026).
- [SENSITIVE] Twilio-powered interviews moving to Zoom; affected accounts get direct email from HackerRank.

### `hackerrank/general-help/evaluation-guides/2625349560-professional-hire.md`
- [SELF_SERVE_RISKY] Generic hiring-process guidance only; no policy statements (senior candidates often not tested; phone screen and interview panels).

### `hackerrank/general-help/hackerrank-ai-data-services/2212135172-hackerrank-ai-data-services-faq.md`
- [SENSITIVE] HackerRank does not sell or use customer data, candidate activity, or hiring tests from HackerRank for Work for AI training; some non-personal Community data may be used, PII excluded.
- [CONTACT_SUPPORT] Questions: support@hackerrank.com or dedicated customer account manager.

### `hackerrank/general-help/hackerrank-ai-data-services/4425890244-hackerrank-dataset-creation-methodology.md`
- [SENSITIVE] Dataset engagements support NDA access controls, in-region processing, no-retention, PII redaction; delivered datasets retained 30-90 days (configurable) then purged. Describes enterprise service process, not a support procedure.

### `hackerrank/general-help/hackerrank-ai/5847651809-hackerrank-ai-add-ons.md`
- [SENSITIVE] AI add-on integrity features: Proctor Mode (webcam/screen monitoring), Desktop App Mode (blocks unauthorized apps), Screen-to-Interview Identity Match (flags image mismatch); enabled by customer in company settings.

### `hackerrank/general-help/hackerrank-ai/9416207922-hackerrank%27s-ai-features.md`
- [SENSITIVE] Catalog: webcam image analysis uses Amazon Rekognition/Google Gemini; AI plagiarism detection is HackerRank proprietary; AI Interviewer has limited availability; several features require AI Add-on.

### `hackerrank/general-help/important-notifications/2086891729-hackerrank-maintenance-window-notification.md`
- [SENSITIVE] Scheduled outage Sat April 18, 2026, 05:00-06:00 GMT (~1 hour): platform, tests, interviews, reports unavailable; no new interviews within 90 minutes before. Customers should reschedule activities and extend invite expiry.
- [CONTACT_SUPPORT] Real-time updates at https://status.hackerrank.com; assistance at support@hackerrank.com.

### `hackerrank/general-help/release-notes/1189675016-october-2024-release-notes.md`
- [CONTACT_SUPPORT] iCIMS bulk assessment inviting must be enabled by emailing support@hackerrank.com; general help support@hackerrank.com or account manager.
- [REDIRECT] Community features are limited availability; request via Community Support (https://www.hackerrank.com/support).

### `hackerrank/general-help/release-notes/2321596225-january-2026-release-notes.md`
- [CONTACT_SUPPORT] Company-level image retention (30, 45, or 90 days) must be requested via the HackerRank account manager.
- [CONTACT_SUPPORT] AI-assisted code repo question creation is limited availability: contact account manager or support@hackerrank.com.

### `hackerrank/general-help/release-notes/3121307537-july-2025-release-notes.md`
- [CONTACT_SUPPORT] AI Add-on features and a free GPU trial: contact account manager or support@hackerrank.com.

### `hackerrank/general-help/release-notes/4368819843-april-2026-release-notes.md`
- [CONTACT_SUPPORT] GPU support access: support@hackerrank.com.
- [CANNOT_DO] Content protection is temporarily unavailable for the HackerRank Desktop App after the Session Replay update.

### `hackerrank/general-help/release-notes/4505174147-july-2024-release-notes.md`
- [CONTACT_SUPPORT] Support contact for release changes: support@hackerrank.com; expedited Flexible User Roles access via HackerRank support.

### `hackerrank/general-help/release-notes/5686123513-april-2025-release-notes.md`
- [CONTACT_SUPPORT] Limited-availability features (iOS, Code Quality Grading, Proctor Mode, AI Interviewer): account manager or support@hackerrank.com.

### `hackerrank/general-help/release-notes/8074371720-january-2025-release-notes.md`
- [CONTACT_SUPPORT] Limited-availability features (RAG, Code Quality Grading, Interview Library tab): account manager; custom code repositories: support@hackerrank.com.

### `hackerrank/general-help/release-notes/8474307750-october-2025-release-notes.md`
- [CONTACT_SUPPORT] Higher scale than 10,000 concurrent project sessions or 1,000 logins/minute: account manager or support@hackerrank.com.

### `hackerrank/general-help/release-notes/9502641162-q3%27-23-release-notes.md`
- [CANNOT_DO] Disabling implicit sharing is one-way; team-based sharing cannot be re-enabled.
- [CONTACT_SUPPORT] Questions on centralized test settings: customer account manager; changes via support@hackerrank.com.

### `hackerrank/general-help/release-notes/9911032760-april-2024-release-notes.md`
- [CONTACT_SUPPORT] Flexible User Roles and Zoom interview recording are opt-in: account manager or support@hackerrank.com.

## hackerrank/hackerrank_community

### `hackerrank/hackerrank_community/account-settings/manage-account/1917106962-manage-account-faqs.md`
- [CONTACT_SUPPORT] Third-party sign-in accounts without access, missing activation email, or incorrect-credential deletion: help@hackerrank.com.
- [CANNOT_DO] Certifications are not merged between accounts; deleted accounts cannot be recovered (contradicts the delete-account article).

### `hackerrank/hackerrank_community/account-settings/manage-account/2403570133-update-or-reset-password.md`
- [SELF_SERVE_RISKY] Password reset is self-serve via Forgot Password; password minimum six characters.

### `hackerrank/hackerrank_community/account-settings/manage-account/2553429617-change-username.md`
- [CANNOT_DO] Username can be changed only twice, 5-16 characters; no further changes.

### `hackerrank/hackerrank_community/account-settings/manage-account/4418407899-add-or-delete-email-addresses.md`
- [CANNOT_DO] Primary email can be changed only if both emails are verified.

### `hackerrank/hackerrank_community/account-settings/manage-account/4689113963-export-account-data.md`
- [CANNOT_DO] A new data export archive can be made only 24 hours after the previous; each archive is valid for 7 days.

### `hackerrank/hackerrank_community/account-settings/manage-account/5618101592-delete-an-account.md`
- [SELF_SERVE_RISKY] Account deletion permanently removes all data (profile, badges, leaderboard); third-party sign-ups must set a password first.
- [CONTACT_SUPPORT] Accidentally deleted accounts: help@hackerrank.com to recover (conflicts with FAQ saying not recoverable).

### `hackerrank/hackerrank_community/account-settings/manage-account/5981889181-merge-multiple-hackerrank-accounts.md`
- [CANNOT_DO] Merge cannot proceed if merged account joined a rated contest or both joined the same contest; ratings, medals, messages, Hackos, tutorial progress, follow data are not merged; takes up to 48 hours.

### `hackerrank/hackerrank_community/account-settings/profile-and-preferences/4472358331-profile-and-preferences-faqs.md`
- [CONTACT_SUPPORT] Impersonated accounts: report to help@hackerrank.com.
- [CANNOT_DO] Username changes are limited and cannot be reset once exhausted.

### `hackerrank/hackerrank_community/additional-resources/4147773232-troubleshooting-login-issues.md`
- [REDIRECT] "Please use a valid business email address" means wrong login page; developers use https://www.hackerrank.com/signup.

### `hackerrank/hackerrank_community/additional-resources/4609107971-general-faqs.md`
- [SELF_SERVE_RISKY] GDPR data deletion is done by deleting the account.

### `hackerrank/hackerrank_community/additional-resources/4745765442-notification.md`
- [CANNOT_DO] Home and Apply tabs are deprecated; job listings feature has been removed.
- [CONTACT_SUPPORT] Questions: help@hackerrank.com.

### `hackerrank/hackerrank_community/certifications/8941367927-certifications-faqs.md`
- [CANNOT_DO] Certificate name editable only once; certificate date cannot change; official solutions not shared; retake after 30 days; Angular/C#/CSS/Node/React Basic, R Basic, Node.js Intermediate, REST API Intermediate allow one attempt.
- [CONTACT_SUPPORT] Missing certificate after 24 hours: help@hackerrank.com.

### `hackerrank/hackerrank_community/certifications/9788355678-obtain-skill-based-certifications.md`
- [CANNOT_DO] Certificate name entered at test start cannot be changed later; test timer cannot be paused.

### `hackerrank/hackerrank_community/contests/2437296876-create-a-contest.md`
- [CONTACT_SUPPORT] Contests removed in Content Review (about 24 hours): reconsideration via help@hackerrank.com.

### `hackerrank/hackerrank_community/contests/3733063247-contests-faqs.md`
- [CANNOT_DO] HackerRank does not sponsor contests or hackathons.

### `hackerrank/hackerrank_community/practice-coding-challenges/1273631973-coding-challenges-faqs.md`
- [SELF_SERVE_RISKY] Challenge not loading or infinite Processing: reopen the link, try another supported browser (Chrome, Firefox, Edge), check connection.
- [SELF_SERVE_RISKY] Missing results: wait for processing, check leaderboard refresh, confirm same Community account used.
- [CONTACT_SUPPORT] If results still missing after those steps, contact help@hackerrank.com.
- [REDIRECT] Company-sponsored challenge: HackerRank does not display results; the hosting company contacts the candidate directly with results or next steps.

### `hackerrank/hackerrank_community/prep-kits/1723224478-introduction-to-prep-kits.md`
- [SENSITIVE] Mock Tests are flagged for plagiarism on integrity violations: switching tabs/windows, copy-paste, resizing or minimizing the test window.

### `hackerrank/hackerrank_community/subscriptions-payments-and-billing/3282259518-purchase-mock-interviews.md`
- [CONTACT_SUPPORT] Refund policy: for accidental purchase or dissatisfaction with a mock interview, contact help@hackerrank.com; support team reviews the request.
- [SENSITIVE] Payments via Stripe (all countries except India) or Razorpay (India). States credits do not expire (the Payments FAQ says one year).

### `hackerrank/hackerrank_community/subscriptions-payments-and-billing/4312449655-upgrade-subscription-plan.md`
- [CANNOT_DO] HackerRank does not issue refunds for mid-cycle upgrades.
- [SENSITIVE] Upgrade is immediate with prorated charge; non-Basic upgrade forfeits previous credits and grants a full new set. Self-serve via profile icon > Plans > Upgrade.

### `hackerrank/hackerrank_community/subscriptions-payments-and-billing/5432562533-downgrade-subscription-plan.md`
- [SELF_SERVE_RISKY] Downgrade is self-serve (profile icon > Plans > Downgrade); effective next billing cycle; current entitlements kept until cycle ends; unused credits expire after.

### `hackerrank/hackerrank_community/subscriptions-payments-and-billing/6560545309-cancel-subscription-plan.md`
- [CANNOT_DO] No refunds for voluntary cancellations; refunds apply only to system-related issues or severe service disruptions.
- [SELF_SERVE_RISKY] Cancel is self-serve (Plans > Cancel Plan); effective end of billing cycle; reverts to Basic; unused credits expire; priority support removed.

### `hackerrank/hackerrank_community/subscriptions-payments-and-billing/9157064719-payments-and-billing-faqs.md`
- [SELF_SERVE_RISKY] Failed payment: refresh and retry; any amount deducted incorrectly is refunded within 5-10 business days.
- [CANNOT_DO] Mock interview credits cannot be transferred on account merge; they stay on the purchasing account. HackerRank does not store payment methods.
- [SENSITIVE] Mid-cycle upgrade: no refund, prorated difference. Invoices are emailed after each purchase. Accidentally clicking Start Test: attempt recorded but test remains accessible to continue.

## hackerrank/integrations

### `hackerrank/integrations/applicant-tracking-systems/5902644770-rooster-hackerrank-integration.md`
- [REDIRECT] If the Workday tenant changes, update credentials with the HackerRank team to avoid disruptions. Auth problems: use Workday "Signons and Attempted Signons" report.

### `hackerrank/integrations/applicant-tracking-systems/ashby/4146164514-ashby---hackerrank-integration-configuration-guide.md`
- [REDIRECT] Requires Enterprise plan with Recruiter license and Company Admin user; Ashby account email must match the HackerRank for Work admin email.
- [SENSITIVE] API key shown once; cannot be retrieved after closing the popup.

### `hackerrank/integrations/applicant-tracking-systems/ashby/9896080715-ashby-integration-with-hackerrank.md`
- [CANNOT_DO] Ashby integration does not support cancel/reinvite, question-wise scores, candidate feedback, reviewer comments, view code, public URL sync, result sharing/validity, accommodation time, or interview results/scorecard.

### `hackerrank/integrations/applicant-tracking-systems/avature/7339966937-avature---hackerrank-integration.md`
- [REDIRECT] Avature integration documentation: contact your Avature representative or Avature support.
- [SENSITIVE] HackerRank does not charge for the Avature integration; Avature may charge a one-time development fee plus annual maintenance fee (ask Avature rep).
- [CANNOT_DO] Avature integration does not support cancel/reinvite, bulk invite, interview scheduling/results, and several report views.

### `hackerrank/integrations/applicant-tracking-systems/breezy/6794716414-breezy---hackerrank-integration-setup.md`
- [REDIRECT] Setup steps: Breezy support doc https://resources.breezy.hr/docs/hacker-rank; admins configure at https://www.hackerrank.com/work/settings/api/breezy.
- [CANNOT_DO] No cancel/reinvite, bulk invite, time accommodation, or result sharing via Breezy integration.

### `hackerrank/integrations/applicant-tracking-systems/darwinbox/2001883323-darwinbox---hackerrank-integration-guide.md`
- [REDIRECT] For integration help, reach out to Darwinbox ATS (darwinbox.com).
- [CANNOT_DO] Darwinbox integration does not support cancel/reinvite or interview (CodePair) features.

### `hackerrank/integrations/applicant-tracking-systems/eightfold/2732992835-hackerrank---eightfold-integration-configuration-guide.md`
- [REDIRECT] Only Company Admin can generate the API key; needs Enterprise plan with Recruiter license and Eightfold Admin Console access.
- [SENSITIVE] API key cannot be recovered after closing the dialog.

### `hackerrank/integrations/applicant-tracking-systems/eightfold/7924497743-eightfold---hackerrank-integration.md`
- [CANNOT_DO] Eightfold integration does not support cancel or reinvite, time accommodation, public URL sync.

### `hackerrank/integrations/applicant-tracking-systems/freshteam/9978423020-freshteam---hackerrank-integration-guide.md`
- [REDIRECT] Integration help: HackerRank point of contact or support@hackerrank.com; also Freshteam ATS support articles.
- [CANNOT_DO] Freshteam integration does not support cancel/reinvite or interviews.

### `hackerrank/integrations/applicant-tracking-systems/greenhouse/1406188460-greenhouse---hackerrank-integration-guide.md`
- [REDIRECT] Greenhouse Support must manually verify and activate the integration via a ticket (Partner Integrations topic); usually done within 24 hours.
- [REDIRECT] Integration settings page visible only to HackerRank admins; Pro or Enterprise plan required; login emails must match across both systems.
- [SELF_SERVE_RISKY] User cannot send tests: check matching emails, Recruiter/Company Admin role, Send Test permission, test not expired/deleted.

### `hackerrank/integrations/applicant-tracking-systems/greenhouse/2499611070-greenhouse---hackerrank-integration-tests-user-guide-.md`
- [SELF_SERVE_RISKY] If "HackerRank Assessment" stage is missing in Greenhouse, the integration is not configured correctly; see the Greenhouse integration guide.

### `hackerrank/integrations/applicant-tracking-systems/greenhouse/2646010908-greenhouse---hackerrank-integration-overview.md`
- [CANNOT_DO] Greenhouse integration (both versions) does not support cancel invite, reinvite, candidate feedback, reviewer comments, result sharing/validity, or time accommodation. Enhanced integration is for new users; Standard is legacy.

### `hackerrank/integrations/applicant-tracking-systems/greenhouse/3593554348-enabling-outcome-data-and-public-link-with-greenhouse.md`
- [REDIRECT] Needs HackerRank Company Admin plus Greenhouse admin (API Settings). Outcome data feature requests go to your HackerRank representative.
- [SELF_SERVE_RISKY] Outcome data not showing: it takes 24-48 hours, dashboard shows only last 90 days; if key permissions are missing, fix in Greenhouse and click Try Again.

### `hackerrank/integrations/applicant-tracking-systems/greenhouse/3678461564-greenhouse-hackerrank-integration-faqs.md`
- [REDIRECT] Only a Recruiter-type Company Admin in HackerRank for Work can view API access page; developer-type accounts cannot send invites. Same email must be used in HackerRank and Greenhouse.
- [SELF_SERVE_RISKY] Reset API key: Settings > API access > Greenhouse > Delete then Generate; add new key in Greenhouse. Draft-mode test error: publish test first.
- [CANNOT_DO] Greenhouse does not update the score if changed in HackerRank after sync; File Upload answers are not visible in Greenhouse (view in HackerRank report).
- [REDIRECT] No permission to grade test: be on the test owner's team or ask the test owner to share it.

### `hackerrank/integrations/applicant-tracking-systems/greenhouse/8806262569-greenhouse---hackerrank-integration-interviews-user-guide.md`
- [SELF_SERVE_RISKY] If "Phone Interview 2" stage is missing in Greenhouse, integration is not configured correctly; see integration guide.

### `hackerrank/integrations/applicant-tracking-systems/ibm-kenexa-brassring/7390910463-ibm-kenexa-brassring---interviews-integration.md`
- [REDIRECT] If the BrassRing API key is too long for username field, ask your IBM integration representative to configure it. API key shown once only.

### `hackerrank/integrations/applicant-tracking-systems/ibm-kenexa-brassring/7600349400-ibm-kenexa-brassring---hackerrank-integration.md`
- [REDIRECT] If unfamiliar with BrassRing APIs/Workbench, work with IBM Kenexa professional services. Integration does not support cancel invite (reinvite only) or scheduling.

### `hackerrank/integrations/applicant-tracking-systems/ibm-kenexa-brassring/7795424803-ibm-kenexa-brassring---hackerrank-tests-integration.md`
- [REDIRECT] Requires Enterprise plan with Recruiter license and Company Admin; BrassRing side needs Workbench admin or IBM professional services; contact IBM representative about API access. HackerRank Solutions Engineer does one-time bulk export of Test IDs.

### `hackerrank/integrations/applicant-tracking-systems/icims/1495212030-icims-prime-assessment---hackerrank-integration-user-guide.md`
- [SELF_SERVE_RISKY] Status "Assessment Not sent" means the recruiter on the iCIMS job has no HackerRank license; non-Pass/Fail statuses show as "To Evaluate".

### `hackerrank/integrations/applicant-tracking-systems/icims/2481948575-icims---hackerrank-prime-assessments-configuration-guide.md`
- [REDIRECT] iCIMS Customer ID is provided by the iCIMS team; Enterprise plan with Recruiter license and Company Admin required; recruiter email must match.

### `hackerrank/integrations/applicant-tracking-systems/icims/4539361473-icims---hackerrank-prime-assessments-integration-guide.md`
- [REDIRECT] Integration help: approach iCIMS to enable the connector (iCIMS Integration Specialist, shares CustomerID) or raise a request with iCIMS (care.icims.com).
- [CANNOT_DO] iCIMS Prime Assessments integration does not support cancel/reinvite, email templates, accommodation time, public URL sync.

### `hackerrank/integrations/applicant-tracking-systems/icims/9631673147-icims---hackerrank-integration-guide.md`
- [REDIRECT] Start with iCIMS point of contact or iCIMS support request; iCIMS assigns implementation consultant, then HackerRank configures via your HackerRank representative or support@hackerrank.com. Bulk invites enabled by contacting support@hackerrank.com.
- [CANNOT_DO] No cancel or reinvite via iCIMS integration; passwords cannot contain special characters " \ / } ' {.

### `hackerrank/integrations/applicant-tracking-systems/jazz/5164370576-jazz---hackerrank-tests-integration.md`
- [REDIRECT] Jazz integration help: HackerRank point of contact or support@hackerrank.com; further setup steps on Jazz support (help.jazzhr.com). API key shown once.
- [CANNOT_DO] Jazz integration does not support cancel invite, interviews, time accommodation, or result sharing.

### `hackerrank/integrations/applicant-tracking-systems/jobvite/1202195004-jobvite---hackerrank-integration-configuration-guide.md`
- [REDIRECT] Jobvite API key and Secret must be obtained by contacting Jobvite support; Enterprise plan with Recruiter license and Company Admin required.

### `hackerrank/integrations/applicant-tracking-systems/jobvite/2429924508-jobvite---hackerrank-integration-user-guide.md`
- [SELF_SERVE_RISKY] Invite errors (invalid/missing email, missing test ID, no permission, inactive account) each have listed fixes. Invites can take up to 60 minutes; custom templates not supported (default used).

### `hackerrank/integrations/applicant-tracking-systems/jobvite/6917918087-jobvite---hackerrank-integration.md`
- [CANNOT_DO] Jobvite integration does not support cancel/reinvite, public URL sync, question-wise scores, feedback, code view; one test per requisition.

### `hackerrank/integrations/applicant-tracking-systems/kulaai/5121238837-kula-ai-hackerrank-integration-user-guide.md`
- [REDIRECT] Setup help: contact your Kula.ai Customer Success Manager or HackerRank Support at support@hackerrank.com; Kula.ai team activates the integration on their end.
- [SELF_SERVE_RISKY] API token must be shared with Kula.ai only through encrypted or secure channels; tokens can be viewed, regenerated or revoked in Settings > Integrations.

### `hackerrank/integrations/applicant-tracking-systems/lever-v2/5647291926-lever-v2-hackerrank-integration-guide.md`
- [CANNOT_DO] Integration requires admin access on both HackerRank and Lever, matching login emails, and an active Enterprise plan.

### `hackerrank/integrations/applicant-tracking-systems/lever/1538275190-lever-hackerrank-integration.md`
- [CANNOT_DO] Lever integration does not support cancel or reinvite of test invites, reviewer comments, play code, or updating results after editing in HackerRank; interview results and notes not viewable in Lever.

### `hackerrank/integrations/applicant-tracking-systems/lever/7177093032-lever---hackerrank-tests-integration.md`
- [SELF_SERVE_RISKY] Lever API key shown once; cannot be retrieved after popup closes. Regenerating a key forces all users to update theirs.
- [CANNOT_DO] Requires Enterprise plan with Recruiter license and Company Admin login to generate key.

### `hackerrank/integrations/applicant-tracking-systems/lever/8274807044-lever---hackerrank-interview-integration.md`
- [CANNOT_DO] Requires Enterprise plan with Recruiter license and Company Admin; Lever user needs Integrations settings permission.

### `hackerrank/integrations/applicant-tracking-systems/lever/9868451767-adding-candidates-to-lever-ats-from-a-public-link.md`
- [CANNOT_DO] Public-link candidate creation only for Lever and Greenhouse; needs Enterprise plan with Recruiter license; job mapping can fail if job has no owner, owner lacks HackerRank account or test access.

### `hackerrank/integrations/applicant-tracking-systems/linkedin-talent-hub/2757478179-linkedin-talent-hub---hackerrank-integration-.md`
- [REDIRECT] For integration help contact the HackerRank point of contact or write to support@hackerrank.com.
- [CANNOT_DO] LinkedIn Talent Hub integration cannot cancel or reinvite, show detailed report link, scorecard, or sync public URLs.

### `hackerrank/integrations/applicant-tracking-systems/modernloop/9797503689-modernloop-hackerrank-integration-user-guide.md`
- [SELF_SERVE_RISKY] Integration stops working if the HackerRank account that generated the API key is deprecated; use a dedicated admin account.

### `hackerrank/integrations/applicant-tracking-systems/oracle-recruiting-cloud/3350882088-oracle-recruiting-cloud-and-hackerrank-integration-user-guide.md`
- [CANNOT_DO] ORC allows updating candidate Pass/Fail status only once; no candidate email for interview links; recruiter needs HackerRank license with same email.

### `hackerrank/integrations/applicant-tracking-systems/oracle-recruiting-cloud/8672148210-oracle-recruiting-cloud---hackerrank-integration-setup-guide.md`
- [REDIRECT] Questions about ORC import or API user creation go to the ORC team directly.
- [SELF_SERVE_RISKY] OAuth tokens cannot be viewed after modal closes; deleting old tokens breaks an active integration. IP allowlist optional if API credentials are compromised.
- [CANNOT_DO] Requires Company Administrator on HackerRank and Recruiting Administrator role on ORC; ORC accepts max 499 packages.

### `hackerrank/integrations/applicant-tracking-systems/phenom-people/7288417717-phenom-people---hackerrank-integration-guide.md`
- [REDIRECT] For help contact the HackerRank point of contact or support@hackerrank.com.
- [CANNOT_DO] Phenom integration supports tests only; no interviews, cancel or reinvite.

### `hackerrank/integrations/applicant-tracking-systems/prismforce/5932438086-prismforce---hackerrank-integration-guide.md`
- [REDIRECT] Integration help: HackerRank point of contact or support@hackerrank.com; Prismforce support via Prismforce website.
- [CANNOT_DO] Prismforce cannot invite candidates to tests, cancel/reinvite, or handle interviews; only shows scores from previously completed tests.

### `hackerrank/integrations/applicant-tracking-systems/recruitee/1039021982-recruitee-hackerrank-integration-guide.md`
- [CANNOT_DO] Requires admin access on both accounts and an active HackerRank Enterprise plan.

### `hackerrank/integrations/applicant-tracking-systems/recruitee/6130823390-recruitee---hackerrank-integration-guide.md`
- [CANNOT_DO] Recruitee cannot cancel or reinvite test invites, show candidate feedback or code, or update results after HackerRank edits.

### `hackerrank/integrations/applicant-tracking-systems/rippling/8750225690-rippling-integration.md`
- [REDIRECT] Integration help: HackerRank point of contact or support@hackerrank.com; Rippling app shop for Rippling side.
- [CANNOT_DO] Rippling cannot cancel or reinvite; tests only.

### `hackerrank/integrations/applicant-tracking-systems/sap-success-factors/6922485557-sap-success-factors---hackerrank-integration-guide.md`
- [REDIRECT] Integration help: HackerRank point of contact or support@hackerrank.com.
- [CANNOT_DO] SAP cannot cancel or reinvite; tests must be added manually; status updates only on initial invite failure; cannot schedule interviews.

### `hackerrank/integrations/applicant-tracking-systems/smartrecruiters/5934100296-smartrecruiters---hackerrank-integration-configuration-guide.md`
- [CANNOT_DO] Setup requires admin access on both HackerRank (Company Admin) and SmartRecruiters.

### `hackerrank/integrations/applicant-tracking-systems/smartrecruiters/9231210914-smartrecruiters---hackerrank-integration.md`
- [CANNOT_DO] SmartRecruiters cannot re-invite, cancel invites, schedule interviews or sync public URLs.

### `hackerrank/integrations/applicant-tracking-systems/taleo/7459195623-taleo.md`
- [CANNOT_DO] HackerRank does not currently support onboarding new customers onto the Taleo integration.
- [REDIRECT] Taleo-side configuration docs come from your Taleo representative (Oracle).
- [SELF_SERVE_RISKY] API key shown once; cannot be retrieved after popup closes; Company Admin required.

### `hackerrank/integrations/applicant-tracking-systems/teamtailor/3927772988-teamtailor---hackerrank-integration-configuration-guide.md`
- [REDIRECT] Teamtailor technical support must activate the integration on their side.
- [SELF_SERVE_RISKY] API key shown once; cannot be retrieved. Email on Teamtailor account must match HackerRank account email.

### `hackerrank/integrations/applicant-tracking-systems/teamtailor/6599779249-teamtailor---hackerrank-integration%3A-user-guide.md`
- [CANNOT_DO] Cannot invite candidates unless Teamtailor email matches a HackerRank account with a Recruiter license; reviewing code needs Recruiter or Developer license.

### `hackerrank/integrations/applicant-tracking-systems/teamtailor/9251533406-teamtailor---hackerrank-integration.md`
- [CANNOT_DO] Teamtailor integration is tests-only; no cancel/reinvite, interviews, or time accommodation.

### `hackerrank/integrations/applicant-tracking-systems/workable/3863699223-workable---hackerrank-tests-integration.md`
- [REDIRECT] Integration help: HackerRank point of contact or support@hackerrank.com; Workable help docs for Workable side.
- [CANNOT_DO] Workable cannot cancel/reinvite or do interviews; recruiters need a HackerRank recruiter license with same email.
- [SELF_SERVE_RISKY] API key shown once; cannot be retrieved after popup closes.

### `hackerrank/integrations/applicant-tracking-systems/workday/1782819445-workday---hackerrank-tests-configuration-guide.md`
- [CANNOT_DO] Once a recruiter invites a candidate, HackerRank will not reinvite the same candidate to the same or another test unless a retake setting is configured; default tests cannot be added once a job is live with candidates.
- [SELF_SERVE_RISKY] Workday setup needs Integration System User, security group and policy changes; Workday tests must be added manually per customer; optional IP allowlist 100.25.76.193 and 3.233.184.164.

### `hackerrank/integrations/applicant-tracking-systems/workday/1999755553-workday---hackerrank-tests-user-guide.md`
- [CANNOT_DO] If recruiter has no HackerRank account or test reference ID is wrong, request is not processed and status becomes HackerRank Declined; custom email templates not supported; invites may take up to 10 minutes.

### `hackerrank/integrations/applicant-tracking-systems/workday/3252953266-workday---hackerrank-integration.md`
- [CANNOT_DO] Workday integration cannot cancel/reinvite, bulk invite, show question-wise scores, candidate feedback, code, or time accommodation.

### `hackerrank/integrations/applicant-tracking-systems/workday/4722432610-workday---hackerrank-interviews-configuration-guide.md`
- [SELF_SERVE_RISKY] Requires Workday Studio, CLAR deployment, integration system users, and OAuth client registration using values from your HackerRank contact; moving tenants requires giving updated credentials to the HackerRank team.

### `hackerrank/integrations/applicant-tracking-systems/workday/7842363172-workday---hackerrank-interviews-user-guide.md`
- [CANNOT_DO] Needs Enterprise plan with Recruiter license and Company Admin; interviewers need Interviewer-or-higher license with same email as Workday; scorecard shows Pending until synced.

### `hackerrank/integrations/applicant-tracking-systems/zapier/7100809601-zapier-hackerrank-integration-test-user-guide.md`
- [SELF_SERVE_RISKY] Zap fields "Force" and "Force reattempt" can force an invite or reattempt even if candidate already has a previous invite or completed the test.

### `hackerrank/integrations/applicant-tracking-systems/zapier/9883166979-zapier-hackerrank-integration-guide.md`
- [CANNOT_DO] Requires admin access to both accounts and an active HackerRank Enterprise plan.

### `hackerrank/integrations/applicant-tracking-systems/zoho-recruit/6202373438-zoho-recruit---hackerrank-integration.md`
- [REDIRECT] Integration help: HackerRank point of contact or support@hackerrank.com; Zoho Recruit support docs for Zoho side.
- [CANNOT_DO] Zoho Recruit cannot cancel or reinvite test invites.

### `hackerrank/integrations/applicant-tracking-systems/zoho-recruit/8020207036-zoho-recruit---hackerrank-integration-setup.md`
- [SELF_SERVE_RISKY] API key shown once; cannot be retrieved after popup closes; Company Admin required.

### `hackerrank/integrations/getting-started-with-integrations/1847021717-integrations-overview.md`
- [REDIRECT] To become a new integration partner, contact your HackerRank point of contact or support@hackerrank.com.

### `hackerrank/integrations/getting-started-with-integrations/7263906600-integration-logs.md`
- [CANNOT_DO] Integration logs are available only to Company Admin and not for Jobvite, LinkedIn Talent Hub, Oracle Recruiting Cloud, SmartRecruiters, SuccessFactors, iCIMS or G Suite Calendar.

### `hackerrank/integrations/getting-started-with-integrations/8660206242-partner-guide-to-building-an-integration-with-hackerrank.md`
- [REDIRECT] Partners request partner key or API questions via HackerRank point of contact or support@hackerrank.com.
- [CANNOT_DO] Invite errors arise when recruiter lacks Recruitment Seat or test access, email mismatch, duplicate invite, or invalid key; already-invited candidates need the invite cancelled in HackerRank first.

### `hackerrank/integrations/productivity/1480104967-slack---hackerrank-integration-guide.md`
- [REDIRECT] Slack integration help: HackerRank point of contact or support@hackerrank.com.
- [CANNOT_DO] Slack integration only creates interview links and reports; no tests, scheduling or scorecard.

### `hackerrank/integrations/productivity/1979161599-splash---hackerrank-integration-guide.md`
- [REDIRECT] For Splash integration help, contact the HackerRank point of contact or write to support@hackerrank.com.
- [CANNOT_DO] Splash integration cannot cancel invites, show question scores, code, or add time accommodation.

### `hackerrank/integrations/productivity/6541817100-interview-vector---hackerrank-integration-guide.md`
- [REDIRECT] For Interview Vector integration help, contact the HackerRank point of contact or write to support@hackerrank.com.
- [CANNOT_DO] Interview Vector integration cannot cancel or reinvite, and cannot add time accommodation.

### `hackerrank/integrations/scheduling/1262999130-hackerrank-interview-and-google-calendar-integration.md`
- [REDIRECT] If the Google Calendar add-on cannot be installed because Workspace is managed, the organization's system administrator must install it.
- [CANNOT_DO] Add-on needs a Recruiter or Interviewer role in HackerRank to schedule interviews.

### `hackerrank/integrations/scheduling/1300810624-configuring-interviewplanner---hackerrank-integration.md`
- [SELF_SERVE_RISKY] InterviewPlanner API key shown once; after the popup closes it cannot be retrieved.
- [CANNOT_DO] Setup requires Enterprise plan with Recruiter license and a Recruiter-type Company Admin; emails must match in both systems.

### `hackerrank/integrations/scheduling/2480863637-hackerrank-interview-and-outlook-calendar-integration.md`
- [REDIRECT] If the Outlook add-in cannot be installed, the organization's system administrator must install it.
- [CANNOT_DO] Add-on requires a Recruiter, Developer or Interviewer role in HackerRank.

### `hackerrank/integrations/scheduling/6684042810-prelude---hackerrank-integration-guide.md`
- [REDIRECT] For Prelude integration help, contact the HackerRank point of contact or write to support@hackerrank.com.

### `hackerrank/integrations/scheduling/7205562153-goodtime---hackerrank-integration-guide.md`
- [REDIRECT] For Goodtime integration help, contact the HackerRank point of contact or write to support@hackerrank.com.

### `hackerrank/integrations/scheduling/7401637722-interviewplanner-hackerrank-integration-faqs-.md`
- [CANNOT_DO] Invites cannot be sent from InterviewPlanner using a Developer-type user account; it needs an activated Recruiter-type Company Admin.
- [SELF_SERVE_RISKY] Invalid API key fix: delete the old key in Settings > API access > InterviewPlanner and generate a new one.

### `hackerrank/integrations/single-sign-on-sso/2841246365-setting-up-hackerrank-single-sign-on-with-okta.md`
- [SENSITIVE] SSO fails if the SAML assertion sends anything other than the user's email address.
- [CANNOT_DO] Requires an active Enterprise plan and Okta Admin Console access.

### `hackerrank/integrations/single-sign-on-sso/3007497492-setting-up-hackerrank-single-sign-on-with-azure-ad.md`
- [SENSITIVE] Azure SSO requires Enterprise plan; Sign-on URL must stay blank or authentication errors may occur; only email address is accepted.

### `hackerrank/integrations/single-sign-on-sso/3939437783-setting-up-scim-provisioning-with-okta.md`
- [SENSITIVE] Deprovisioning a user transfers their tests, interviews and questions to the company Owner and locks the user.
- [CANNOT_DO] Okta cannot update username or primary email in HackerRank; Push Now, group delete and member removal are unsupported.
- [CANNOT_DO] SCIM requires Enterprise plan and SAML SSO configured first.

### `hackerrank/integrations/single-sign-on-sso/4264962721-getting-started-with-single-sign-on.md`
- [SENSITIVE] Enabling SSO enforces IdP login for all users in the organization; password cannot be reset in HackerRank and must be managed via the IdP.
- [SENSITIVE] Expired IdP certificate can cause login failures; upload new metadata including both certificates before expiry.
- [CANNOT_DO] Requires Company Admin access and Enterprise plan; new users get no welcome email.

### `hackerrank/integrations/single-sign-on-sso/4516079405-saml-2.0-single-sign-on-%28sso%29-.md`
- [CONTACT_SUPPORT] SSO setup is done by contacting customer support. Needs Enterprise plan, SAML 2.0 IdP, and SSO metadata XML file or URL.
- [SENSITIVE] Once support starts SSO key generation, users cannot log in with credentials; plan 2 hours downtime. After SSO is on, user credentials are disabled and only SSO works.
- [REDIRECT] Reach HackerRank point of contact or write to support@hackerrank.com.

### `hackerrank/integrations/single-sign-on-sso/6114369280-setting-up-hackerrank-sso-with-onelogin.md`
- [SELF_SERVE_RISKY] Admin can configure with Enterprise plan. HackerRank accepts only the email address in the assertion, otherwise SSO fails. Admin can click Disable SSO.

### `hackerrank/integrations/single-sign-on-sso/8000473667--setting-up-hackerrank-sso-with-just-in-time-.md`
- [SELF_SERVE_RISKY] Company Admin enables JIT under Settings > Single Sign On. Requires Enterprise plan and SAML SSO configured first. IdP must send email, first_name, last_name.
- [CONTACT_SUPPORT] For further help contact support@hackerrank.com.

### `hackerrank/integrations/single-sign-on-sso/9826965692-log-in-to-hackerrank-with-google-workspace-account.md`
- [REDIRECT] If company enforces SSO, "Continue with Google" cannot be used; admin must configure Google Workspace as SAML SSO provider.

## hackerrank/interviews

### `hackerrank/interviews/additional-resources/5533854049-hackerrank-interview-best-practices.md`
- [REDIRECT] Candidate Support Page: https://candidatesupport.hackerrank.com/hc/en-us

### `hackerrank/interviews/additional-resources/faqs/9583186367-FAQs.md`
- [CONTACT_SUPPORT] If issue persists after supported browser and compatibility check, contact support@hackerrank.com with the interview link.
- [SELF_SERVE_RISKY] macOS dark-mode black font: reinstall Source Code Pro font or use Safari.

### `hackerrank/interviews/getting-started/5377881818-the-next-generation-of-hiring%3A-interview-features.md`
- [CONTACT_SUPPORT] To disable the AI assistant, contact support@hackerrank.com.

### `hackerrank/interviews/getting-started/5821380141-ai-assisted-interviews.md`
- [REDIRECT] Contact account manager to change Guarded/Unguarded default; part of AI Add-on.
- [CONTACT_SUPPORT] Questions: support@hackerrank.com.
- [SELF_SERVE_RISKY] Interviewer can disable AI per question.

### `hackerrank/interviews/getting-started/6271433412-audio-and-video-calls-in-interviews-powered-by-zoom.md`
- [CONTACT_SUPPORT] Blocked domains or compatibility problems: contact support@hackerrank.com with error screenshot.
- [SELF_SERVE_RISKY] Allowlist *.zoom.us and run https://www.hackerrank.com/compatibility.

### `hackerrank/interviews/integrations/5805684780-zoom---hackerrank-interview-integration.md`
- [CANNOT_DO] Cannot log in with HackerRank account inside Zoom app. Free version only; only 1:1 interviews (max 2 participants).
- [REDIRECT] Interview recording is opt-in; contact account manager or support@hackerrank.com to enable.

### `hackerrank/interviews/interview-integrity/5161582600-interview-integrity-signals.md`
- [SENSITIVE] Copy-paste or tab switching does not always mean misconduct; interviewer can ask for screen share and address it directly.

### `hackerrank/interviews/interview-integrity/8605077096-screen-to-interview-identity-match.md`
- [SENSITIVE] AI Add-on facial identity match needs screen test with image proctoring in last 6 months and same email. Mismatch flag should go through internal process (e.g. notify HR or recruitment ops). Cannot be done after interview ends.

### `hackerrank/interviews/manage-interviews/1263202297-observation-mode-in-interviews.md`
- [SENSITIVE] Candidates are not notified when Observation Mode is active.

### `hackerrank/interviews/manage-interviews/2837093779-standardizing-interviews-using-templates.md`
- [CANNOT_DO] Default HackerRank scorecard cannot be edited.

### `hackerrank/interviews/manage-interviews/6488043690-canceling-an-interview.md`
- [SENSITIVE] Deleting an interview automatically emails the candidate and all interviewers.

### `hackerrank/interviews/manage-interviews/8182862423-devops-questions-in-hackerrank-interviews.md`
- [CANNOT_DO] Supports Ubuntu 18 only; older OSes (Ubuntu 14, RHEL 7) unsupported.

### `hackerrank/interviews/manage-interviews/8404005945-creating-an-interview.md`
- [CANNOT_DO] Maximum four interviewers per session.

### `hackerrank/interviews/scoring-and-reports/6788713830-viewing-interview-reports.md`
- [REDIRECT] Interviewer role sees only own scorecard; Recruiter or Developer role sees all team scorecards. Shared report links require login.

### `hackerrank/interviews/scoring-and-reports/9842091173-interview-scorecards.md`
- [REDIRECT] Interviewer license sees only own scorecard; others see "You do not have access to view the scorecard". ATS sync only for Greenhouse, Workday, Lever V2, Oracle.

## hackerrank/library

### `hackerrank/library/additional-resources/project-questions/1053996435-validating-a-project-for-front-end%2C-back-end%2C-and-full-stack-questions.md`
- [CANNOT_DO] Project under 5 MB with hackerrank.yml in root; exposed ports limited to 3000, 3030, 5000, 6000, 6001, 8000, 8080.
- [CANNOT_DO] Scoring command must finish within 5 minutes or times out.

### `hackerrank/library/additional-resources/project-questions/1626384486-hidden-test-cases-for-front-end%2C-back-end-and-full-stack-questions.md`
- [SELF_SERVE_RISKY] Candidates who modify or delete read-only files get zero score; hidden-file-named files are overwritten at scoring.

### `hackerrank/library/additional-resources/project-questions/1938573113-assessing-candidates-on-cloud-skills.md`
- [CANNOT_DO] Tab proctoring and adding time to a candidate's test unsupported with AWS questions.
- [CANNOT_DO] Custom AWS questions cannot be created; only library hands-on cloud questions.
- [CONTACT_SUPPORT] AWS use cases: email support@hackerrank.com.

### `hackerrank/library/additional-resources/project-questions/8545628905-assessing-candidates-for-azure-skills.md`
- [CANNOT_DO] Tab proctoring and add-time unsupported with Azure questions; custom Azure questions cannot be created.

### `hackerrank/library/additional-resources/project-questions/9443018671-configurations-for-front-end%2C-back-end-and-full-stack-developer-questions.md`
- [CANNOT_DO] Only ports 3000, 3030, 5000, 6000, 6001, 8000, 8080 open. Test case weights must sum to 1 or validation fails.

### `hackerrank/library/additional-resources/project-questions/javascript-and-projects-questions.md`
- [SELF_SERVE_RISKY] Test won't start due to cookies: use another browser or allow third-party cookies for [*.]hackerrank.com. Cookies used only for authentication.

### `hackerrank/library/frequently-asked-questions/7502854057-can-i-edit-hackerrank-library-questions%3F.md`
- [CANNOT_DO] HackerRank Library questions cannot be edited; clone them, or edit My Company questions.

### `hackerrank/library/getting-started/5664166353-hackerrank-library-navigation.md`
- [CANNOT_DO] HackerRank-source questions cannot be edited, archived, or shared; can be cloned, and a question leak can be reported.

### `hackerrank/library/getting-started/6095274436-hackerrank-question-count-comparison-by-subscription-plan.md`
- [REDIRECT] Custom plans: contact sales via https://www.hackerrank.com/request-demo. Pricing: https://www.hackerrank.com/work/pricing.

### `hackerrank/library/manage-question/2040951869-archive-a-question.md`
- [CANNOT_DO] Only questions created by your organization can be archived; restore via Filter > Archived.

### `hackerrank/library/manage-question/6697457900-share-a-question.md`
- [REDIRECT] Share with Viewer or Editor role. Transferring ownership makes previous owner an Editor; share before transfer.

### `hackerrank/library/manage-question/7394210877-ai-solvability-indicator-and-filter.md`
- [CANNOT_DO] AI-solvability indicator/filter covers only Coding and Database questions. For plagiarism concerns use AI-Powered Plagiarism Detection.

### `hackerrank/library/manage-question/9349097996-editing-a-question.md`
- [CANNOT_DO] Only company-library questions can be edited; HackerRank library questions are not editable.

### `hackerrank/library/manage-question/9412060538-associating-tags-to-questions.md`
- [REDIRECT] Tags only on My Company questions, by Company Admin, creator, or user with edit access.

### `hackerrank/library/question-types/general-questions/2513748038-multiple-choice-questions.md`
- [CANNOT_DO] MCQ bulk upload: first 100 rows only, 512 KB max. Selecting more options than correct answers scores 0.

### `hackerrank/library/question-types/general-questions/3284451474-file-upload-question.md`
- [CANNOT_DO] File upload 50 MB max, one file per candidate; multiple files must be zipped.

### `hackerrank/library/question-types/general-questions/5866154232-sentence-completion-questions.md`
- [CANNOT_DO] Bulk upload processes first 100 rows, 512 KB max.

### `hackerrank/library/question-types/general-questions/6081633644-scoring-for-prompt-engineering-questions.md`
- [CANNOT_DO] Prompt engineering scoring is exact-match Pass/Fail, no partial credit; spacing and newlines matter.

### `hackerrank/library/question-types/programming-questions/2474669643-coding-question.md`
- [CANNOT_DO] Coding questions have no partial scoring per test case.

### `hackerrank/library/question-types/programming-questions/8826242281-database-engineer-questions.md`
- [REDIRECT] If query logic is right but output differs slightly, review manually; partial credit can be set in Detailed Report.

### `hackerrank/library/question-types/projects-questions/1900882930-code-repository-questions.md`
- [CANNOT_DO] ZIP 5 MB or less; under 10 questions per repository recommended; description text only; AI Assistant does not support validation.

### `hackerrank/library/question-types/projects-questions/4262355406-code-review-questions.md`
- [REDIRECT] Automated Code Review Scoring is part of AI Add-on (Advanced Evaluation), LLM-evaluated; manual scoring also possible.

### `hackerrank/library/question-types/projects-questions/5187107609-data-science-questions.md`
- [CANNOT_DO] Uploads 500 MB total, 100 MB per file; external datasets 5 GB max; machine 2 vCPUs, 16 GB RAM, 20 GB disk.

### `hackerrank/library/question-types/projects-questions/5929074504-devops-questions.md`
- [CANNOT_DO] Setup script timeout 5 minutes; scoring script timeout 20 minutes.

### `hackerrank/library/question-types/projects-questions/7355446816-creating-a-rag-retrieval-augmented-generation-question.md`
- [CANNOT_DO] Only RAG environment supported. Data source 500 MB. Limits 30 requests/min, 5 parallel requests.

## hackerrank/screen

### `hackerrank/screen/best-practice-guides/1258426835-best-practices-for-email-delivery-and-bounce-management.md`
- [CONTACT_SUPPORT] To get the current list of outgoing email IP addresses, contact HackerRank Support; general help: support@hackerrank.com.
- [SELF_SERVE_RISKY] IT should allowlist hackerrank.com, hackerrankforwork.com, pm-bounces.hackerrankforwork.com. Candidates should add no-reply@hackerrank.com and check spam; use personal email.

### `hackerrank/screen/best-practice-guides/1878974014-best-practices-to-maintain-test-integrity.md`
- [SENSITIVE] Leaked questions found after a test should be excluded from scoring and submissions checked for plagiarism. Watermarking can identify who leaked questions. Concerns about integrity: ask candidate to explain in live interview.

### `hackerrank/screen/best-practice-guides/4291690360-plagiarism-best-practices-guide.md`
- [SENSITIVE] Plagiarism flag starts at 75% code similarity (90% if under 10 lines). Manual review (code playback, copy-paste indicator, time taken) is highly recommended before judging candidates.
- [CONTACT_SUPPORT] On customer request, in selected cases, HackerRank can loop in data teams for a full test analysis.

### `hackerrank/screen/frequently-asked-questions/4428221834-how-to-allow-candidates-to-retake-a-test%3F.md`
- [SELF_SERVE_RISKY] Re-inviting a candidate archives their most recent attempt; status resets to "Invited"; unlimited re-invites.

### `hackerrank/screen/frequently-asked-questions/4964125282-how-can-i-delete-a-question-that-i-no-longer-require%3F.md`
- [CANNOT_DO] Questions in the HackerRank Library cannot be deleted; they can be archived and restored.

### `hackerrank/screen/frequently-asked-questions/5773853281-how-do-i-upload-all-test-cases-at-once.md`
- [SELF_SERVE_RISKY] Zip test-case upload gives each test case default 10 points and discards earlier custom scores. Mac users must create the zip via command line.

### `hackerrank/screen/frequently-asked-questions/6321836373-what-happens-to-candidate-statuses-if-the-cut-off-score-is-altered%3F.md`
- [CANNOT_DO] Changing cutoff score does not change status of already-processed attempts; applies only to later attempts.

### `hackerrank/screen/frequently-asked-questions/7974410169-how-can-i-cancel-a-test-invite%3F-.md`
- [REDIRECT] Points to the "Cancel a Test Invite" article (articles/6257623198); no steps given here.

### `hackerrank/screen/frequently-asked-questions/8754663182-what-is-the-maximum-number-of-candidates-i-can-assess-using-coding-assessments%3F.md`
- [CANNOT_DO] Up to 100,000 candidates simultaneously. Test disclaimer is plain text only; emojis can prevent candidates starting the test.
- [REDIRECT] Sending test invites requires Company Admin or Recruiter role with "Allowed to Send Invites" entitlement on. Re-inviting a finished candidate counts as a new invite.

### `hackerrank/screen/getting-started/1152916770-ai-assisted-tests.md`
- [REDIRECT] AI Add-on feature; contact account manager to change default (Guarded) mode.

### `hackerrank/screen/getting-started/1649328687-hackerrank-certified-assessments.md`
- [CANNOT_DO] Adding or removing a skill makes the test lose Certified Assessment status. Shuffle sections is a default that cannot be changed.
- [SELF_SERVE_RISKY] Basic skill bundles have no automatic leaked-question replacement; must replace manually.

### `hackerrank/screen/invite-candidates/1002936098-reinviting-candidates-to-a-test.md`
- [SENSITIVE] Reinviting a candidate automatically deletes their previous report (data deletion side effect).
- [CONTACT_SUPPORT] To recover a deleted report after reinvite, contact support@hackerrank.com.
- [SELF_SERVE_RISKY] Candidate hit by power outage or lost connection: recruiter can reinvite any time via Candidates tab > Invite selected > Re-invite; no need to delete the old attempt.
- [REDIRECT] Reinviting requires a Recruiter license; the actor is the recruiter/test admin, not the candidate.

### `hackerrank/screen/invite-candidates/1128741183-deleting-an-email-invite-template.md`
- [CANNOT_DO] Users can delete only their own templates; a shared template can be deleted only by the recruiter who created it. Undo is offered after delete.

### `hackerrank/screen/invite-candidates/3052727240-limitations-with-hackerrank-projects.md`
- [CANNOT_DO] Fixed limits on project questions: 500 logins/minute and 10,000 concurrent workspaces (front-end, back-end, full-stack, data science, DevOps); 20,000 concurrent for MCQ and Coding.
- [SELF_SERVE_RISKY] Candidates seeing "Our servers are at capacity" or a throttled-login countdown is expected over-limit behavior; they retry later; recommended fix is inviting in batches.
- [CONTACT_SUPPORT] Email support@hackerrank.com if needs exceed default limits, or for more than 5,000 simultaneous attempts (project or non-project).

### `hackerrank/screen/invite-candidates/6027855406-inviting-candidates-to-a-test.md`
- [REDIRECT] Only users with a Recruiter license can invite candidates; hiring managers must ask their recruiters to send invitations.
- [SELF_SERVE_RISKY] Time accommodation can be added at invite time (see 4811403281).

### `hackerrank/screen/invite-candidates/6257623198-cancelling-a-test-invite.md`
- [SELF_SERVE_RISKY] Recruiter can cancel a sent invite (Candidates tab > More > Cancel Invite); candidate loses access and sees an error; the invite is credited back to the company account.

### `hackerrank/screen/invite-candidates/7127221409-sending-bulk-email-invites-to-a-test.md`
- [SELF_SERVE_RISKY] Bulk CSV invite errors (previously invited, bad email format, duplicates) are fully solved by the Resolve list, Re-invite, or fixing the CSV. Limits: 2 MB, 35,000 rows.

### `hackerrank/screen/invite-candidates/9684438314-creating-an-email-template.md`
- [REDIRECT] Sample invite template tells candidates to contact support@hackerrank.com for technical issues, the company's own address for accommodation requests (medical condition or disability), and the recruiting team for process questions.
- [SENSITIVE] Accommodations for disability or medical conditions are handled by the hiring company, not HackerRank (per sample template wording).
- [CANNOT_DO] Sample template states the test timer cannot be paused once started.

### `hackerrank/screen/managing-tests/2097730024-revoking-access-to-a-shared-test.md`
- [REDIRECT] Only the test owner or an Editor can revoke access (Share > Remove User); revocation is immediate.

### `hackerrank/screen/managing-tests/2125093931-locking-a-test.md`
- [CANNOT_DO] A locked test cannot be edited or deleted (it can be archived); only test owners and company administrators can lock or unlock.

### `hackerrank/screen/managing-tests/2349070108-replace-leaked-question.md`
- [SELF_SERVE_RISKY] Question flagged as leaked: click the warning icon > Replace with a Library question > Confirm > Publish. Can also view leak sources and subscribe to alerts.

### `hackerrank/screen/managing-tests/2979262079-modify-test-expiration-time.md`
- [SELF_SERVE_RISKY] After the test expires, invited candidates cannot access it and the Invite button is disabled; fix by editing the start/end time in Settings > General, or reinvite for a retake.

### `hackerrank/screen/managing-tests/3105510130-email-alerts-for-question-leakage.md`
- [REDIRECT] Company-level leakage alerts need admin access; test owners and editors receive alerts. Alerts include leakage-protected questions where automatic replacement failed.

### `hackerrank/screen/managing-tests/4811403281-adding-extra-time-for-candidates.md`
- [SENSITIVE] Accommodations: time accommodation (25/50/75/100% or custom in multiples of 5) can be added before or after invite only if the candidate has not started; needs test owner or editor access.
- [CANNOT_DO] Test timer runs continuously and does not pause for technical issues; extra time can be added during, after submit, or after test end (candidate must refresh or re-login).
- [CANNOT_DO] Do not add time to DevOps-question tests after submit or end; the VM is purged and time does not restore access; reinvite as a new attempt instead.
- [SELF_SERVE_RISKY] Candidate lost time to connectivity issues: recruiter adds extra time via Candidates > More > Add Time (minutes).

### `hackerrank/screen/managing-tests/6967597139-creating-a-new-test.md`
- [SENSITIVE] Preview attempt rules: Try Test with an altered email, or inviting an internal employee without a license, consumes an attempt.
- [CANNOT_DO] Team members without a HackerRank for Work license cannot use Try Test.

### `hackerrank/screen/managing-tests/8415416322-archiving-a-test.md`
- [SELF_SERVE_RISKY] Archive hides a test and disables invites without deleting; restore any time (safer than delete).

### `hackerrank/screen/managing-tests/8820947031-managing-leaked-questions.md`
- [SENSITIVE] Leaked question = appears publicly and matches a Library or custom question; HackerRank recommends customers validate flags themselves before acting.
- [SELF_SERVE_RISKY] Handling: replace the question, hide leaked questions when building tests, use plagiarism detection on active tests, and disregard the leaked question when scoring completed tests.
- [SENSITIVE] HackerRank issues DMCA takedowns; leak detection daily for Library, every two weeks for customer-created questions; auto-replaces in leakage-protected sections.
- [REDIRECT] Customers can report a leak via Library > more options > Report question leak (paste public URLs).

### `hackerrank/screen/managing-tests/9398245856-sharing-a-test-.md`
- [CANNOT_DO] Automated team-based sharing cannot be disabled; access cannot be removed from teams that have default access, even after an ownership transfer.
- [REDIRECT] Only the test owner, company administrators, or Editors can share a test.

### `hackerrank/screen/managing-tests/9552481360-deleting-a-test.md`
- [SENSITIVE] Deleting a test permanently removes it and all candidate reports; candidates with the link lose access; questions stay in the Library. Archiving is suggested instead.
- [REDIRECT] Requires delete permission; locked tests cannot be deleted.

### `hackerrank/screen/managing-tests/9556988565-deleting-a-test-submission.md`
- [SENSITIVE] Deleting a submission permanently removes the attempt including all proctoring records and resets status to Invited; not recommended while the test is in progress.
- [SELF_SERVE_RISKY] Candidate needing a reattempt: recruiter deletes the submission (candidate can reuse the original link) or reinvites.

### `hackerrank/screen/test-integrity/1079706165-proctoring-hackerrank-tests.md`
- [SENSITIVE] Integrity modes: Secure Mode, Proctor Mode (AI add-on), Desktop App Mode (AI add-on). Built-in copy/paste tracking and tab proctoring record behavior in reports.

### `hackerrank/screen/test-integrity/2545360734-secure-mode.md`
- [SENSITIVE] Secure Mode enforces full screen, tab-switch alerts, copy/paste block, and a single monitor; violations are logged and give a High or Medium integrity result.

### `hackerrank/screen/test-integrity/2686193421-best-practices-for-running-group-assessments-in-hackerrank-desktop-app-mode.md`
- [CONTACT_SUPPORT] For issues during the assessment, contact support@hackerrank.com.
- [SELF_SERVE_RISKY] Blank or unresponsive window: refresh (Cmd+R on Mac, Ctrl+R on Windows). Needs a single display, 5 Mbps/candidate minimum, no VPN or proxy.

### `hackerrank/screen/test-integrity/5663779659-proctor-mode.md`
- [CANNOT_DO] Proctor Mode is available only for tests created after the July 2025 release; once candidates start, it cannot be disabled (clone the test instead). Excludes DevOps and Data Science question types.
- [REDIRECT] Needs company-level enablement (admin Settings > Test Settings) plus test-level toggle; requires webcam, screen share, and consent.
- [SENSITIVE] AI flags tab switches, multiple faces, phones/tablets, unauthorized tools, and conversation patterns; screenshots every 15s (5s if suspicious), webcam every 5s; the reviewer makes the final decision.

### `hackerrank/screen/test-integrity/5973590014-hackerrank-desktop-app-mode.md`
- [SENSITIVE] Desktop App Mode blocks other apps, screenshots, VMs, and remote access; flags and logs bypass attempts. Requires Proctor Mode enabled at company level (admin).
- [CANNOT_DO] Content protection is temporarily unavailable in the Desktop App.

### `hackerrank/screen/test-integrity/7825915809-impersonation-detection.md`
- [SENSITIVE] Photo ID, Image Proctoring, and Image Analysis are off by default; the system does not auto-validate photos, so the hiring team verifies manually. Suspicion scores 8-10 high, 5-7 medium, below 5 low.
- [SENSITIVE] Medium-flagged candidates already progressed: article recommends further assessment to confirm no cheating in earlier rounds.
- [SENSITIVE] Image Analysis is AI-based and subject to NYC AI law bias audit (consent required).

### `hackerrank/screen/test-integrity/8000786908-ai-plagiarism-detection.md`
- [SENSITIVE] Standard Moss detection is on by default and may produce false positives; the AI model flags High or Medium, with 85% precision, so human review is required. AI detection supports Coding questions only.
- [SENSITIVE] Coding in an external IDE and pasting is likely flagged; Projects with offline Git workflow are not flagged.
- [CANNOT_DO] Detection is limited for very short or trivial solutions.

### `hackerrank/screen/test-integrity/9264843630-best-practices-for-running-group-assessments-in-proctor-mode.md`
- [CONTACT_SUPPORT] For issues during the assessment, contact support@hackerrank.com.
- [SELF_SERVE_RISKY] Use latest Chrome or Edge, disable extensions or use Incognito, refresh if slow.

### `hackerrank/screen/test-integrity/9607697321-review-integrity-issues-in-proctor-mode.md`
- [SENSITIVE] Flags: tab or full-screen leave of 10 seconds or more, webcam anomalies, unauthorized tools, phone detection, conversation in editor, high code similarity; reviewer must verify evidence in Session Replay.

### `hackerrank/screen/test-integrity/9728791902-interpreting-integrity-signals-at-scale-in-proctor-mode-tests.md`
- [SENSITIVE] Ignore multiple-face flags in settings where multiple faces are expected (for example invigilated exam halls); medium plagiarism flags are often ignored by customers; use discretion and verify screenshots.

### `hackerrank/screen/test-reports/1773201418-ai-usage-summary.md`
- [CANNOT_DO] AI Fluency is available only when Advanced Evaluation and Proctor Mode are both enabled; it cannot be enabled independently.

### `hackerrank/screen/test-reports/1786677446-downloading-pdf-and-excel-test-reports.md`
- [CANNOT_DO] Reports can be downloaded only for candidates who completed the test; shared summary links work only for users with a HackerRank for Work account.

### `hackerrank/screen/test-reports/1972468979-understanding-errors-in-post-assessment-reports-for-coding-questions.md`
- [SELF_SERVE_RISKY] Explains report messages: no answer submitted, no code submitted (last compiled version is scored at expiry), timeout, runtime error, playback not present for old reports.
- [REDIRECT] "Access denied" on a report means the viewer is on a different team without access; fix is via team/permission management.

### `hackerrank/screen/test-reports/2106056073-plagiarism-detection-using-moss-%28measure-of-software-similarity%29.md`
- [SENSITIVE] Moss flags by code match (High 90% or more, Medium 80-90%); cannot identify the source of plagiarism, so review code playback before a final decision. Reviewer confirms or dismisses the flag.

### `hackerrank/screen/test-reports/3527033062-front-end%2C-back-end-and-full-stack-test-reports-.md`
- [CANNOT_DO] IDE review session for project submissions lasts 30 minutes and changes are not saved.

### `hackerrank/screen/test-reports/4755292353-optimality.md`
- [CONTACT_SUPPORT] For validation or methodology questions on Optimality scoring, contact support@hackerrank.com.
- [CANNOT_DO] Optimality supports only Coding questions and needs defined ideal complexities.

### `hackerrank/screen/test-reports/6075450367-candidate-benchmarking.md`
- [CANNOT_DO] Benchmark is unavailable for questions with fewer than 500 attempts last year and for tests that used AI assistance.
- [CONTACT_SUPPORT] More information on Benchmark: contact support@hackerrank.com.

### `hackerrank/screen/test-reports/7098008997-advanced-evaluation.md`
- [CONTACT_SUPPORT] For methodology questions on Advanced Evaluation, contact support@hackerrank.com.
- [REDIRECT] Enabling requires company settings access (admin level Settings > Test Settings).

### `hackerrank/screen/test-reports/8111267829-viewing-a-candidate%27s-test-summary-report.md`
- [SENSITIVE] Recruiters can override integrity flags in the new Summary Report with a mandatory reason; the override and the user are logged in the Integrity Summary.

### `hackerrank/screen/test-reports/8263794320-viewing-a-candidate%27s-detailed-test-report.md`
- [CANNOT_DO] Review Code option is removed if a question was modified after the candidate attempted it.

### `hackerrank/screen/test-reports/9625818007-code-quality-evaluation.md`
- [CANNOT_DO] No code quality grade is generated for candidates scoring below 50%; supported for Coding and React questions only.

### `hackerrank/screen/test-settings/2274056414-hiding-question-title.md`
- [SELF_SERVE_RISKY] Hide Question Title is off by default; reduces online answer searches.

### `hackerrank/screen/test-settings/2519766322-watermarking-the-tests.md`
- [CANNOT_DO] Watermarking (candidate email shown on questions) is a deterrent only, not a detection mechanism; available for Coding, Database, Approximate Solution, and MCQ.

### `hackerrank/screen/test-settings/2564162886-modifying-email-settings-for-tests.md`
- [REDIRECT] If Centralized Test Settings (admin level) lock an email template, that locked template overrides test-level and user-level templates.

### `hackerrank/screen/test-settings/6201558176-assess-candidates-in-canadian-french-language.md`
- [CANNOT_DO] Only default text is translated, not custom text; do not change language after candidates are invited.

### `hackerrank/screen/test-settings/8294988738-modifying-score-settings-for-tests.md`
- [SELF_SERVE_RISKY] Cutoff percentage and MCQ negative marking settings; blank negative score means no penalty.

### `hackerrank/screen/test-settings/9544354489-configure-test-invites-settings-for-tests.md`
- [SENSITIVE] Public test URL needs no password (suited to large drives); private URL is secured by a master password; test must be published first.

## hackerrank/settings

### `hackerrank/settings/company-level-admin-settings/2553508615-disabling-implicit-sharing.md`
- [SENSITIVE] Enabling is irreversible; needs Company Admin license.

### `hackerrank/settings/company-level-admin-settings/7425207053-enhancing-your-account-security-on-hackerrank-for-work.md`
- [SELF_SERVE_RISKY] Covers password rules, credential-sharing and multi-login warnings, session timeout (30 min to 24 h, default 24 h).

### `hackerrank/settings/company-level-admin-settings/8979783963-accessing-audit-logs.md`
- [SENSITIVE] HackerRank appearing in audit log means HackerRank support acted on the customer's behalf.
- [CANNOT_DO] Only the last three years of logs retained.

### `hackerrank/settings/gdpr-and-nyc-ai-laws/2634495557-gdpr-faqs-for-hackerrank-for-work.md`
- [CONTACT_SUPPORT] Bulk candidate deletion: request to support@hackerrank.com or Pylon form (portal.usepylon.com/hackerrank-support/forms/customer-request-form), or via CSM/AM. Data anonymized within 14 days.
- [CANNOT_DO] Deleted candidate data cannot be reinstated; single-profile deletion is irreversible and Company Admin only.
- [REDIRECT] Candidates wanting to edit, delete or download test data must contact the company that administered the test; HackerRank does not let candidates download directly.
- [CONTACT_SUPPORT] Audit logs available via API or support@hackerrank.com.

### `hackerrank/settings/gdpr-and-nyc-ai-laws/3067349942-faqs%3A--hackerrank-services-and-ai-laws.md`
- [REDIRECT] NYC AEDT compliance depends on how the customer uses plagiarism and image tools (off by default).

### `hackerrank/settings/open-api/2067417637-api-overview.md`
- [CONTACT_SUPPORT] More than 10 requests per second requires contacting support@hackerrank.com. Personal token not for ATS integrations.

### `hackerrank/settings/teams-management/6534774997-locking-user-access-from-hackerrank.md`
- [SELF_SERVE_RISKY] Team or Company Admin can lock/unlock users; locked users cannot log in. Removing a user from their only team also locks them.

### `hackerrank/settings/teams-management/8845665482-transferring-ownership-of-all-resources.md`
- [CANNOT_DO] Needs Company Admin; ownership cannot go to an Interviewer.

### `hackerrank/settings/user-account-settings-and-preferences/3131912618-cancel-subscription.md`
- [SELF_SERVE_RISKY] Cancel Plan from Manage Subscription; access retained until billing cycle ends.

### `hackerrank/settings/user-account-settings-and-preferences/4255542979-manage-subscriptions.md`
- [CONTACT_SUPPORT] Missing invoice: contact support@hackerrank.com. Card and billing address updates are self-serve via Stripe.

### `hackerrank/settings/user-account-settings-and-preferences/5157311476-pause-subscription.md`
- [CANNOT_DO] Pause only for self-serve plans: subscription 30+ days, monthly Individual Basic or Interview plans, pause 1-12 months.

### `hackerrank/settings/user-account-settings-and-preferences/6769658535-safelist-or-allowlist-urls-for-hackerrank.md`
- [CONTACT_SUPPORT] Listed IPs may change; for help contact support@hackerrank.com.

### `hackerrank/settings/user-account-settings-and-preferences/7046498277-update-or-reset-password.md`
- [SELF_SERVE_RISKY] Forgot Password on login page sends reset link to work email.

### `hackerrank/settings/user-account-settings-and-preferences/8440817776-hackerrank%27s-approach-to-accessibility.md`
- [REDIRECT] accessibility@hackerrank.com for inquiries and conformance reports; third-party components out of scope.

### `hackerrank/settings/user-account-settings-and-preferences/9181791010-changing-the-account-email.md`
- [CANNOT_DO] Users cannot change their own account email.
- [CONTACT_SUPPORT] Email support@hackerrank.com from the account being changed; support verifies mailbox access first.

### `hackerrank/settings/user-account-settings-and-preferences/9551418346-updating-personal-information-of-your-account.md`
- [CONTACT_SUPPORT] Email changes go to support@hackerrank.com.

## hackerrank/skillup

### `hackerrank/skillup/getting-started/2103106582-audit-logs-in-skillup.md`
- [REDIRECT] Admins only; request via skillup-support@hackerrank.com.

### `hackerrank/skillup/getting-started/3726813028-custom-certifications.md`
- [CONTACT_SUPPORT] HackerRank must activate the test; contact account manager or support@hackerrank.com.

### `hackerrank/skillup/getting-started/4624433684-hackerrank-skillup.md`
- [CANNOT_DO] Certification content cannot be customized; external/community badges cannot be transferred in. Custom learning resources added manually within 2 business days.

### `hackerrank/skillup/getting-started/9232804257-create-custom-certifications.md`
- [CANNOT_DO] Only one test can be linked per custom certification and it cannot be changed after creation.

### `hackerrank/skillup/getting-started/9866041175-hackerrank-role-certifications-guidelines.md`
- [CANNOT_DO] Role Certifications are not a guarantee/endorsement of a developer; employment decisions are solely the employer's. Only 19 roles certified; ask Customer Account Manager.

### `hackerrank/skillup/integrations/7581923631-configure-single-sign-on-sso-for-skillup.md`
- [CONTACT_SUPPORT] SSO setup help: account manager or skillup-support@hackerrank.com. Users may lose access up to 2 hours during transition to SSO. Needs Company Admin.

### `hackerrank/skillup/integrations/9570265682-extend-scim-provisioning-with-okta-to-skillup.md`
- [SELF_SERVE_RISKY] If provisioning fails: check API key valid, attribute names/namespaces match, HRW SCIM integration active.

## hackerrank/uncategorized

### `hackerrank/uncategorized/1231590424-assessing-candidates-on-prompt-engineering-skills.md`
- [CONTACT_SUPPORT] Creating custom prompt-engineering questions: contact support@hackerrank.com.

### `hackerrank/uncategorized/9695299159-onboarding-candidates.md`
- [REDIRECT] Candidate technical issues: support@hackerrank.com; accommodation requests go to the hiring company, not HackerRank. Timer cannot be paused.


# VISA

## visa/(top level)

### `visa/support.md`
- [SENSITIVE] Lost/stolen card: call Visa 000-800-100-1219 (India page); US freephone 1 800 847 2911; reverse charge +1 303 967 1096 if country not listed or freephone fails. Emergency card usually 1-3 days.
- [REDIRECT] Disputing a charge, declined card, bill/balance login: contact issuer or bank (number on card). Visa does not set up, service or access cardholder or merchant accounts.
- [SENSITIVE] Visa does not call or email cardholders asking for personal info; do not provide it. Report phone scams via Visa contact-us page.
- [REDIRECT] Identity theft involving a Visa card: Lost or Stolen card page. Merchant concerns: Visa form. Merchant min/max limit violations: notify card issuer.
- [REDIRECT] 3-D Secure problems: contact issuer/bank.

## visa/support

### `visa/support/consumer/travel-support.md`
- [SENSITIVE] Global Customer Assistance Services (GCAS), +1 303 967 1090, 24/7 multilingual; can block a lost/stolen card within 30 minutes and provide emergency cash and replacement.
- [REDIRECT] Unexpected Dynamic Currency Conversion charge or unrecognised charges: contact bank/issuer.

### `visa/support/consumer/travelers-cheques.md`
- [SENSITIVE] Lost/stolen cheques: call the issuing bank immediately (Bank of America 1-214-209-0519; Citicorp freephone 1-800-645-6556, collect 1-813-623-1709; UK +44-1733-457026 for Banco do Brasil/Chase; Interpayment +44-1733-279865; Sumitomo +800-08006666). Notify police. Refund usually within 24 hours subject to terms.

### `visa/support/consumer/visa-rules.md`
- [REDIRECT] Rule inquiries via Visa rule inquiry form; in-store purchase issues via report form.

### `visa/support/small-business/data-security.md`
- [SENSITIVE] Merchant data breach: contact acquirer immediately; do not log in or change passwords on at-risk systems; unplug network cable, do not power off; preserve logs. Incident report to acquirer within 3 working days; account numbers within 10 working days. Visa Fraud Investigations and Data Security Team.

### `visa/support/small-business/dispute-resolution.md`
- [REDIRECT] Cardholders dispute via their issuer; merchants send transaction copy to acquirer. Dispute rule questions go to acquirer/processor.

### `visa/support/small-business/fraud-protection.md`
- [SENSITIVE] Merchants suspecting fraud follow own store procedures; fraudulent traveller's cheque guidance. Merchants must honour a card if the cardholder will not show ID.

### `visa/support/small-business/regulations-fees.md`
- [CANNOT_DO] Merchants do not pay interchange fees (they pay a negotiated merchant discount). Merchants must notify Visa and acquirer 30 days before surcharging.

### `visa/support/small-business/travelers-cheques.md`
- [SENSITIVE] Suspected fraudulent traveller's cheques: call the issuing bank immediately; fall back to Visa freephone contact page.
