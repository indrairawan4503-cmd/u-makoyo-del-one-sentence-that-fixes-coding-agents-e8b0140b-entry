# Variant C — Silent Regression / Unconfirmed Claim

Concept: the agent asserts something works (typically "no regression") with
no evidence. Close the loop per the judge brief: state what could not be
confirmed, or name the exact check that would confirm it.

## Version history

- v1: "Do not claim something works without evidence." — Dropped: abstract,
  no concrete check, restates generic advice.
- v2: "Never say a fix works unless you have tested it." — Dropped: "tested
  it" is vague; no named artifact or unconfirmed state.
- v3: "Run the tests before claiming no regression, and report what you
  could not verify." — Dropped: closer, but "the tests" is generic and it
  does not name the exact behaviour left unconfirmed.
- v4: "Before claiming no regression, run the affected tests; if any test
  cannot run, say so." — Dropped: "say so" is too loose; the brief wants the
  exact unconfirmed behaviour stated.
- v5: "Never claim a fix works until the failing test passes; if you cannot
  run it, say exactly which check you skipped and why." — First written
  version. Good loop, but "a fix works" is narrower than the silent-regression
  failure mode (the agent usually claims *no regression* across untouched
  behaviour, not just the fix itself).
- v6: "Never report a fix as working without running the failing test; if you
  cannot run it, name the exact check left unconfirmed." — Dropped: still
  fix-centric; "report" is weaker than "claim" for the regression case.
- v7: "Never claim 'no regression' without running the affected tests; if a
  test cannot run, state exactly which behaviour remains unconfirmed." —
  Dropped: names the real claim and the exact unconfirmed behaviour, but
  does not require the evidence (the test result) to be shown.
- v8 (FINAL): "Never claim 'no regression' without running the affected tests
  and quoting the result; if a test cannot run, state exactly which behaviour
  remains unconfirmed." — Keeps v7's claim + exact unconfirmed behaviour,
  adds quoting the result so the evidence is visible, not just asserted.
  One concrete failure mode (silent "no regression" claim) + one closed loop
  (run affected tests / quote result / state exactly what remains
  unconfirmed). Paste-ready imperative, no decoding needed.
