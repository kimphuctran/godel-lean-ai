# What a Proof Checker Can Promise: Gödel, Lean, and AI

English · [Français](README.fr.md) · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · Univ. Lille, ENSAIT, GEMTEX · IAD, Dong A University

[Open the interactive lab](https://kimphuctran.github.io/godel-lean-ai/) · Interactive Gödel encoder/decoder, real Lean Web checking and six-case AI decision simulator (EN/FR/NL/VI).

[Read the preprint (PDF)](paper/preprint.pdf) · [Bản tiếng Việt (PDF)](paper/preprint-vi.pdf) · [XeLaTeX sources](paper/) · [Code and recorded results](reproducibility/)

A ticket is valid at noon. Access is revoked a minute later. At 12:02 a server still sees the same unexpired ticket. Can it safely decide whether to grant access?

The answer depends on what the server can observe. The paper starts with a different question. If a computer has checked a million possible proofs without finding one, can it conclude that no proof exists? The two examples separate missing information from limits on computation. A short lemma connects them by asking when finite certificates can settle **both** possible answers to a yes-or-no question.

## Try the six cases

Three pairs of requests reach the server. Within each pair, the server sees identical information. All six cases are equally likely.

| What the server sees | Correct actions in the two cases | Decision if errors are forbidden |
| --- | --- | --- |
| A | Grant, grant | Grant |
| B | Grant, deny | Defer |
| C | Deny, deny | Deny |

A rule that always answers gets at most **5 of 6** right. To avoid every error, the server can decide **4 of 6**. An authoritative update that separates the two histories in B lets it decide all six, provided that information is still valid when the action takes effect. What if the update arrives late? [The timing example](reproducibility/check_timing.py) prices that delay.

## Run the examples

From the repository root, use Python 3.8 or later. No third-party Python packages are needed.

```sh
python3 -I run_checks.py
```

The runner compares the output of each program against the recorded text. The four programs cover prime-power coding, finite arithmetic and audit calculations, the 64 possible binary labellings of six cases, and 10,584 integer timing configurations.

To check the Lean proofs as well, install the version pinned in [lean-toolchain](reproducibility/lean-toolchain) and run the following command.

```sh
python3 -I run_checks.py --lean
```

Start with [modus ponens](reproducibility/LogicExample.lean), then compare the [static gate](reproducibility/LeanExamples.lean) with the [versioned gate](reproducibility/DynamicAccess.lean). The second gate checks the policy version, revocation and expiry in the supplied state. The proof assumes that this state is authoritative at execution. It does not establish that a deployed server observes the latest state. The incompleteness arguments are given in the paper.

[Verification notes and assumptions](reproducibility/README.md) · [Recorded Lean output](reproducibility/DynamicAccess_observed_output.txt)

## Project history

My interest in the limits of automated reasoning grew out of my research and teaching in 2016–2023. What can a proof checker conclude when a search ends without finding a proof? I returned to this question in the December 2026 preprint and shared the Lean examples and interactive lab here. — Kim Phuc Tran

## Preprint and citation

Kim Phuc Tran (2026). *What a Proof Checker Can Promise: Gödel, Lean, and AI*. Author preprint, 29 December 2026. [English PDF](paper/preprint.pdf) · [Vietnamese translation](paper/preprint-vi.pdf)

To typeset either version, run XeLaTeX twice on its source in the paper directory. The documents use Liberation Serif, Liberation Sans, DejaVu Sans Mono and Latin Modern Math.
