#!/usr/bin/env python3
"""Run a skill's evals: answer each prompt with the skill loaded, grade against expected_output.

usage: python3 -I scripts/run-evals.py <skill> [--model M] [--grader-model G] [--only id,id] [--out file]

Answers and grades run as `claude -p` with no tools, no MCP servers (--tools "" alone keeps the
account's connectors) and no user settings, from an empty temp dir, so the answer shows the skill
on top of Claude Code's default prompt. The grader is a separate session that sees only the prompt,
the answer and expected_output. --out takes a path outside the repo; one JSON line per eval is
appended to it. Costs one answer call and one grader call per eval. One run is noisy: rerun a
changed verdict with --only before you trust it. A failed call or an unreadable grade is an ERROR
row, not a FAIL.

Limits: the skill is always loaded, so a pass on a "does not trigger" eval says nothing about the
description; <PLACEHOLDER>s in prompts go out as they are.
"""
import argparse, collections, concurrent.futures, json, pathlib, re, subprocess, sys, tempfile

ap = argparse.ArgumentParser()
ap.add_argument("skill")
ap.add_argument("--model", default="sonnet")
ap.add_argument("--grader-model", default="opus")
ap.add_argument("--only", default="")
ap.add_argument("--out", default="")
a = ap.parse_args()

root = pathlib.Path(__file__).resolve().parent.parent / a.skill
evals = json.loads((root / "evals" / "evals.json").read_text())["evals"]
if a.only:
    ids = set(a.only.split(","))
    evals = [e for e in evals if e["id"] in ids]
    if {e["id"] for e in evals} != ids:
        sys.exit("unknown id in --only")
loaded = "\n\n".join(p.read_text() for p in sorted(root.glob("*.md")) if p.name != "README.md")


def claude(model, system, prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", model, "--tools", "", "--strict-mcp-config", "--setting-sources", "local",
         "--no-session-persistence", "--disable-slash-commands", "--append-system-prompt", system],
        input=prompt, capture_output=True, text=True, cwd=tmp.name, timeout=600)
    if r.returncode:
        raise RuntimeError(f"claude exited {r.returncode}: {r.stdout[:300]} {r.stderr[:300]}")
    return r.stdout.strip()


SKILL_SYS = ("You are an agent with this skill loaded. Follow it for the user's request. You have no tools and "
             "no files: any plan file, repo or path the request names is not readable, so answer from the skill, "
             "say what you would do and in what order, and assume plausible contents where you need them.\n\n" + loaded)
GRADE_SYS = ("You grade one eval. Reply with exactly one line of JSON: "
             '{"pass": true|false, "reason": "<one sentence>"}. Judge only against expected_output.')
out = open(a.out, "a") if a.out else None
tmp = tempfile.TemporaryDirectory()


def run(e):
    answer = ""
    try:
        answer = claude(a.model, SKILL_SYS, e["prompt"])
        verdict = claude(a.grader_model, GRADE_SYS,
                         f"PROMPT:\n{e['prompt']}\n\nANSWER:\n{answer}\n\nEXPECTED_OUTPUT:\n{e['expected_output']}")
        m = re.search(r"\{.*\}", verdict, re.S)
        v = json.loads(m.group()) if m else {}
        if not isinstance(v.get("pass"), bool):
            raise ValueError(f"unreadable grade: {verdict[:200]}")
        return e["id"], "PASS" if v["pass"] else "FAIL", str(v.get("reason", "")), answer
    except (RuntimeError, ValueError, subprocess.TimeoutExpired) as err:
        return e["id"], "ERROR", str(err)[:700], answer


n = collections.Counter()
with concurrent.futures.ThreadPoolExecutor(4) as ex:
    for id_, result, why, answer in ex.map(run, evals):
        n[result] += 1
        print(f"{result} {id_}" + ("" if result == "PASS" else f" — {why}"), flush=True)
        if out:
            out.write(json.dumps({"id": id_, "model": a.model, "result": result, "reason": why, "answer": answer}) + "\n")
            out.flush()
print(f"{n['PASS']}/{len(evals)} passed, {n['ERROR']} errors ({a.model}, graded by {a.grader_model})")
sys.exit(1 if n["ERROR"] else 0)
