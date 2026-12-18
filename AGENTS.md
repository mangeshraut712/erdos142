# Project working instructions

## Verify as you work

- Verify your work after each meaningful change, using the smallest relevant check.
- For visual tasks, inspect the actual output using browser screenshots, 3D renders from multiple angles, or video playback, as appropriate to the task.
- Fix issues and check again before finishing. Report anything you could not verify.

## Research continuity

For questions about research status or restarting work, read [the research handoff](NEXT_AUTONOMOUS_ACTION.md) and check for later revisions first. Keep research paused unless the user explicitly resumes it.

## Repository documentation

See [REPOSITORY_GUIDE.md](REPOSITORY_GUIDE.md) for the documentation map and shared maintenance rules. Keep the project-specific instructions above in force.

## Review guidelines

- Distinguish finite verification from a general proof. Check stated bounds and avoid changing historical research records.
- Compare the change with the base branch and the project's documented behavior. Prioritize regressions, incorrect results, data loss, and changes that break existing callers.
- For each finding, cite the affected file and line, describe the input or condition that triggers it, and explain the impact. Suggest a focused fix or regression test. Skip style preferences and unrelated pre-existing issues.
- Check the changed behavior with a relevant test or example, including a failure case when applicable. State what you ran and what remains unverified.
- Apply the security review guidelines in [SECURITY.md](SECURITY.md). Keep sensitive details out of public review comments.
