# PC-010749: Improved Sextic Lower Bound for the Planar Polynomial Hilbert Number

Self-contained partial advance on **PC-010749** (Hilbert's sixteenth problem, second part).

## Main Result

For every integer $n \ge 108$, with $k = \lfloor n / 108 \rfloor \ge 1$, there exists a real planar polynomial vector field of exact degree $n$ with at least
$$N(n) = (12k^2 - 1)(8424k^4 - 2) = 101\,088\,k^6 - 8424\,k^4 - 24\,k^2 + 2$$
nested hyperbolic limit cycles meeting a common open vertical ray transversely in single points, with a real analytic first-return map across the closed segment between the extreme intersections. In particular,
$$\liminf_{n \to \infty} \frac{H(n)}{n^6} \ge \frac{101\,088}{108^6} = \frac{13}{204\,073\,344} > 6.3702587 \times 10^{-8},$$
improving the prior best sextic lower bound $29^{-6} = 1/594\,823\,321 < 1.681172 \times 10^{-9}$ (`github.com/agerko1729/hilbert-16-sextic`, Dec. 2026) by the exact factor $7\,732\,703\,173 / 204\,073\,344 > 37.89178449$ (effective base $< 15.82366773$ vs. $29$), and strictly dominating its finite-degree count $N_{\mathrm{old}}(n)$ for every $n \ge 108$ (e.g. $N(108) = 92\,642$ vs. $N_{\mathrm{old}}(108) = 48$).

This is a lower-bound result only; it gives no upper bound on $H(n)$ and does not improve bounds for $n < 108$.

## Files

- `proof.md` — Complete self-contained proof (all lemmas proved in full) and source list.
- `verify.py` — Deterministic verification script (`fractions`, `decimal`, `python-flint`).
- `check_output.txt` — Captured JSON output of `python3 -B verify.py`.
- `candidate.json` — Structured submission summary and certified bounds.
- `log.md` — Duplicate checks, literature review, proof-audit catches, and verification log.

## Verification

Requires Python 3 with `python-flint` installed:

```bash
python3 -B verify.py
```

Exit status is `0` with a single deterministic JSON summary line ending in `"status": "PASS"`.

## Reproduction and provenance

Run `sh verify.sh` in this directory. The recorded output is in [check_output.txt](check_output.txt). The derivation is in [proof.md](proof.md) and the research summary in [log.md](log.md).

[Timestamped research trajectory](trace/events.jsonl) includes the recoverable research tool calls, their outputs and final verification. Each row is one pair. Timestamps are in UTC. Earlier screening results need not be part of the proof. Event names beginning with A refer to Antigravity and C to Codex. The last row records a fresh run of the packaged check. Failed attempts are retained where logged. The source harness may have truncated output. External works may be represented by their locators. Private conversation, internal reasoning, unrelated operations, local identifiers and access details are excluded or redacted. Historical commands depend on session state and should not be executed.

Original text and data are offered under CC BY 4.0 and original code under Apache-2.0. External sources remain subject to their own terms.
