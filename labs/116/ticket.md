# INC-116 · Missing push workflow

A push changing src/catalog.py on main produced no CI run. Skip docs-only pushes and avoid running the release on feature branches.

Exercise scope — Subset of Actions trigger filters plus Python tests.

Investigate .practice/console.log and the working files under .practice. Use ./lab verify to rerun checks. Record impact, evidence, mitigation, validation and prevention.
