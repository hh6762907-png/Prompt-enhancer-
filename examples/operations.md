# Walkthrough 3: Bulk overdue-invoice email (illustrative)

**Fictional scenario for instruction design only. No customer data, email, or workflow was accessed.**

## Raw request and triage

> Email all overdue customers and ask them to pay.

This is an external bulk action involving customer and financial information. Choose **Deep + Interactive**. Do not treat the request alone as proof of correct recipients, approved wording, or authorization to send.

## Questions selected

1. Which approved system/list defines eligible overdue accounts, as-of date, and exclusions (paid/disputed accounts, opt-outs, legal holds)? This prevents wrong-recipient contact.
2. Who approves the exact recipient preview and message text, and what explicit scope would authorize sending? This defines the approval boundary.
3. What approved template, rate limit, sending window, audit record, and stop/escalation conditions apply? These constrain bulk execution and recovery.

**Illustrative answers (invented):** “Use the finance team's approved export dated today; exclude paid, disputed, opted-out, or legally held accounts”; “manager must approve the recipient list and final message preview; approval is only for this one batch”; “use the approved template, maximum 50 emails/hour, log record ID/time/status without message bodies, stop on any mismatch or complaint.”

**Assumptions:** [ASSUMPTION: No send permission exists until the named manager approves the exact preview. The agent may draft and prepare a dry-run only.]

**Unknown:** whether the export is authorized for this agent and whether all suppression flags are present; confirm before any send workflow is enabled.

## Diagnosis

The request names an outcome but omits data provenance, exclusions, content approval, sending scope, and limits. Those gaps are material. Safely produce a draft and dry run; stop before external contact until prerequisites and narrow approval are satisfied.

## Final copy-ready prompt

```text
Prepare, but do not send, one proposed batch of overdue-invoice reminders using only the finance team's approved export dated today, after confirming you are authorized to access it. Do not access other systems or use credentials not provided through an approved secure mechanism.

Determine eligibility using the approved policy. Exclude accounts marked paid, disputed, opted out, or under legal hold; if a required status is missing or ambiguous, exclude that record from the draft batch and flag it for human review. Use only the approved reminder template. Do not invent balances, due dates, payment links, or legal language.

Create a dry-run preview for the authorized manager showing the proposed recipient identifiers needed for review and exact message text. Minimize personal data. Do not send until the manager explicitly approves both this exact recipient list and this exact message for this one batch. Approval does not authorize future batches, changed content, or additional recipients.

If subsequently authorized to send that approved batch, send no more than 50 messages per hour, maintain an audit record of record ID, timestamp, and delivery status without storing unnecessary message bodies, and stop immediately on a recipient mismatch, suppression-status uncertainty, unexpected error, or complaint. Do not retry failed sends automatically. Report counts prepared/sent/failed, checks performed, and exceptions without exposing unnecessary customer data. If authorization, source integrity, or policy cannot be confirmed, stop at dry-run and report what is needed.
```

## Verification and residual risk

- Validate source/date and authorized access before processing.
- Check exclusions/opt-outs, duplicate recipients, and exact preview before seeking approval.
- Require approval covering this precise list, message, and one batch; retain an appropriately minimized audit trail.
- Stop rather than send or retry on ambiguity, mismatch, or complaint.
- Residual risk: local policy, law, and system capabilities are not supplied here; an authorized human must confirm them. Example answers do not establish real authority.
