# Accessibility, data needs, and player privacy

## Three player-friendly options

1. **Readable interface:** scalable HUD/menu text, high contrast, and captions/subtitles for important audio warnings. Players should not need to hear a cue to understand a threat.
2. **Color-safe signals:** warnings and pickups use a distinct icon/shape plus a text label and direction marker, not color alone. This supports players with different color-vision needs and improves quick recognition.
3. **Remappable controls:** players can remap keyboard and controller inputs, with a simple control preset and a reduced-input assist option for steering/handling if testing supports it.

These choices support the existing Studio 01 requirement for readable feedback and keyboard/controller support. The text-size and input-assist details are proposed additions to verify in testing.

## Data the game actually needs

- Local settings: selected controls, audio/accessibility settings, and local progress/results needed to resume or replay.
- Basic technical diagnostics, **only with clear notice/opt-in**: game version, operating system/platform category, error code, and a redacted crash trace needed to reproduce a crash.
- Player-submitted bug report: steps, version, platform, severity, and optional screenshot/clip. Optional reply email only when the player requests a reply.

## Data deliberately not collected by the game

No real name, exact home address, precise location, contact list, advertising ID, microphone/voice recording, biometric data, passwords, payment card/bank information, or continuous activity tracking. Steam handles its own account and payment processes; the fictional studio does not store card data.

## Retention and access

Keep an optional crash report only as long as needed to diagnose the issue, with a proposed 30-day rotation. Keep a support report and optional reply address for up to 90 days after resolution, then delete or anonymize it. Limit access to QA and player support staff who need it. Redact tokens and identifiers from logs before review.

## One privacy risk and why minimal data matters

A bug report or crash log can accidentally contain a username, account token, file path, or other identifying detail. If the studio collects more than it needs, a leak or mistaken public post can expose players to spam, account compromise, harassment, or unwanted identification. The team therefore requests only version/platform/steps, makes contact information optional, redacts logs, limits staff access, and deletes reports on a schedule. Less stored data means less data that could be exposed.

Social platforms have their own accounts and privacy rules. Joining TikTok or Discord is optional and must never be required to play or request basic support. Moderators should not ask players to reveal personal information in public channels.
