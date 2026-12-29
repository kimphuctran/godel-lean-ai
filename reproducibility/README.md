# What a Proof Checker Can Promise

## Finite calculations

Use CPython 3.8 or later with its standard library. The recorded runs used CPython 3.12.16 in isolated mode.

~~~text
python -I numerical_examples.py
python -I verify_examples.py
python -I check_observations.py
python -I check_timing.py
~~~

The four output files contain the observed standard output. The JSON run record also gives the interpreter, file hashes and exit codes.

The first script supplies the prime-power codes and the fixed substitution of a numeral into the three-token equality. Its small substitution routine covers that example only. The second script checks the integer arithmetic and the three finite doubling calculations below.

| Last index | Pair (b, c) | Stored remainders |
| --- | --- | --- |
| 0 | (1, 2) | 1 |
| 2 | (1562, 6) | 1, 2, 4 |
| 4 | (439986504706, 120) | 1, 2, 4, 8, 16 |

At index 2 the divisors are 7, 13 and 19. The checker verifies the three quotients and remainders. The same script verifies the 298/299 threshold using exact integer comparisons. Confidence endpoints use floating point.

The third script compares two decision rules' optima across every binary labeling of the six states. It enumerates the 27 coarse and 81 refined rules including deferral for each labeling. A denial counts as a decision. A separate exact enumeration prices the option of observing the revocation bit on class B for the article's original labeling. The query model is limited to the two histories at minute 2. At minute 3 a restored permission and an uninterrupted permission can have the same revocation bit.

The fourth script checks finite timing cases, delayed observation costs and the independent-session calculation. These are model calculations.

## Lean sources and observed validation

The recorded Lean version is **4.38.0-rc2**. The `lean-toolchain` file pins that version. Run the following commands from this directory with the matching version of Lean.

```text
lean LogicExample.lean
lean LeanExamples.lean
lean DynamicAccess.lean
```

No explicit library imports are needed. During validation a local Lean compiler was unavailable, so each source was checked using the official [Lean Web editor](https://live.lean-lang.org/), whose selected environment was labelled “Latest Mathlib with Lean v4.38.0-rc2”. None of the files imports Mathlib.

| Source | What was checked | Observed axiom dependencies |
| --- | --- | --- |
| `LogicExample.lean` | The article's ASCII modus-ponens example | None |
| `LeanExamples.lean` | Original modus ponens, and the original four-Boolean gate's soundness and exactness | None for modus ponens; `propext` for the two gate results |
| `DynamicAccess.lean` | State, policy and ticket definitions; exactness, soundness and three general rejection lemmas; three concrete traces | `propext` for five general results; none for three concrete trace proofs |

All three checks reported **zero errors and zero warnings**. The saved messages and JSON records document these checks. Public copies omit browser tab identifiers and editor URL fragments.

These are ordinary Lean checks with axiom dependencies inspected. **No independent external-kernel or Comparator audit was performed.** Neither `sorry` nor `native_decide` is used in the sources. The dynamic source's concrete trace proofs use ordinary `decide`, while its `#eval` commands separately display the outcomes. A computation printed by `#eval` is not being substituted for a theorem proof.

The general dynamic theorems quantify over natural-number times and epochs. The three trace theorems establish particular examples: stale cached permission after revocation, rejection of an old ticket after reapproval, and rejection exactly at expiry. The versioned model assumes a current authoritative snapshot, complete mediation, a fixed principal and operation, and no reuse or wraparound of epochs. It does not formalize a deployed server, ticket authenticity, distributed propagation, hardware, clocks or ongoing-session termination. The delayed-revocation bound and invariant argument in the article are mathematical exposition, separate from this Lean source.

The Gödel construction, representation theorem, second incompleteness theorem and probability propositions are **not claimed to be formalized** by any file in this directory.

## Source integrity

The Lean files and their recorded output retain their original bytes. Source hashes are listed in [provenance.json](provenance.json).

`SHA256SUMS.txt` lists all other files in this directory. On systems with `sha256sum`, verify package integrity with:

```text
sha256sum --check SHA256SUMS.txt
```

The hashes establish which bytes are supplied. They do not independently establish a proof's mathematical statement, the trustworthiness of a checker implementation, or the real-world assumptions of a deployed application.
