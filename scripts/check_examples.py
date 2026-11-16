#!/usr/bin/env python3
"""Compile/run complete Markdown examples and boundary cases; unavailable lanes stay visible."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def snippet(relative: str, language: str) -> str:
    text = (ROOT / relative).read_text(encoding="utf-8")
    found = re.findall(r"```" + re.escape(language) + r"\n(.*?)\n```", text, re.S)
    if len(found) != 1:
        raise ValueError(f"expected one {language} example in {relative}")
    return found[0] + "\n"


def execute(command: list[str], cwd: Path) -> dict:
    proc = subprocess.run(command, cwd=cwd, text=True, capture_output=True, timeout=120,
                          env={**os.environ, "DOTNET_NOLOGO": "1", "DOTNET_CLI_TELEMETRY_OPTOUT": "1"})
    return {"command": command, "exitCode": proc.returncode,
            "output": (proc.stdout + proc.stderr)[-5000:]}


def check() -> list[dict]:
    results = []
    with tempfile.TemporaryDirectory(prefix="skills-examples-") as temp:
        base = Path(temp)

        def lane(name, executable, files, commands):
            tool = shutil.which(executable)
            if not tool:
                results.append({"language": name, "status": "Unavailable", "reason": executable + " is not on PATH"})
                return
            work = base / name
            work.mkdir()
            for filename, content in files.items():
                path = work / filename
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)
            runs = []
            try:
                for command in commands:
                    run = execute([tool if arg == executable else arg for arg in command], work)
                    runs.append(run)
                    if run["exitCode"]:
                        break
                status = "Pass" if runs and all(r["exitCode"] == 0 for r in runs) else "Fail"
                results.append({"language": name, "status": status, "runs": runs})
            except (OSError, subprocess.TimeoutExpired) as error:
                results.append({"language": name, "status": "Fail", "reason": str(error), "runs": runs})

        language = "skills/languages/"
        py = snippet(language + "python/idiomatic-python/references/decisions.md", "python")
        lane("python", "python3", {"example.py": py + '''
for value in [True, False, 0, -1, "2", None, 1.5]:
    assert isinstance(quantity(value), Rejected), value
assert quantity(2) == Accepted(2)
'''}, [["python3", "example.py"]])
        js = snippet(language + "javascript/idiomatic-javascript/references/decisions.md", "javascript")
        lane("javascript", "node", {"example.mjs": js + '''
import assert from 'node:assert/strict';
for (const value of [true, 0, -1, '2', null, 1.5, NaN, Infinity, Number.MAX_SAFE_INTEGER+1])
  assert.equal(quantity(value).kind, 'rejected');
assert.deepEqual(quantity(2), {kind:'accepted', value:2});
'''}, [["node", "example.mjs"]])
        ts = snippet(language + "typescript/idiomatic-typescript/references/decisions.md", "typescript")
        lane("typescript", "tsc", {"example.ts": ts + '''
for (const value of [true, 0, -1, '2', null, 1.5, NaN, Infinity]) {
  if (quantity(value).kind !== 'rejected') throw new Error('invalid accepted');
}
if (render(quantity(2)) !== '2') throw new Error('valid rejected');
''', "tsconfig.json": json.dumps({"compilerOptions": {"strict": True, "target": "ES2022", "module": "CommonJS"}, "files": ["example.ts"]})},
             [["tsc", "-p", "."], ["node", "example.js"]])
        rs = snippet(language + "rust/idiomatic-rust/references/decisions.md", "rust")
        lane("rust", "rustc", {"example.rs": rs + '''
fn main() {
    assert_eq!(Quantity::new(0), Err(QuantityError::NonPositive));
    assert_eq!(Quantity::new(2).unwrap().value(), 2);
}
'''}, [["rustc", "--edition=2021", "example.rs", "-o", "example"], ["./example"]])
        sw = snippet(language + "swift/idiomatic-swift/references/decisions.md", "swift")
        lane("swift", "swift", {"example.swift": sw + '''
assert((try? Quantity(0)) == nil)
assert((try? Quantity(-1)) == nil)
assert((try? Quantity(2))?.value == 2)
'''}, [["swift", "example.swift"]])
        kt = snippet(language + "kotlin/idiomatic-kotlin/references/decisions.md", "kotlin")
        lane("kotlin", "kotlinc", {"Example.kt": kt + '''
fun main() {
    check(quantity(0) is QuantityResult.Rejected)
    check(quantity(-1) is QuantityResult.Rejected)
    check(quantity(2) == QuantityResult.Accepted(2))
}
'''}, [["kotlinc", "Example.kt", "-include-runtime", "-d", "example.jar"], ["java", "-jar", "example.jar"]])
        java = snippet(language + "java/idiomatic-java/references/decisions.md", "java")
        lane("java", "javac", {"example/Quantity.java": java, "Main.java": '''
import example.Quantity;
class Main {
    public static void main(String[] args) {
        for (int n : new int[]{0, -1}) {
            try { new Quantity(n); throw new AssertionError("invalid accepted"); }
            catch (IllegalArgumentException expected) { }
        }
        if (new Quantity(2).value() != 2) throw new AssertionError("valid rejected");
    }
}
'''}, [["javac", "example/Quantity.java", "Main.java"], ["java", "Main"]])
        cpp = snippet(language + "cpp/idiomatic-cpp/references/decisions.md", "cpp")
        lane("cpp", "g++", {"example.cpp": cpp + '''
#include <cassert>
int main() {
    assert(!Quantity::make(0)); assert(!Quantity::make(-1));
    assert(Quantity::make(2)->value() == 2);
}
'''}, [["g++", "-std=c++17", "-Wall", "-Wextra", "-pedantic", "example.cpp", "-o", "example"], ["./example"]])
        fs = snippet(language + "fsharp/stylish-fsharp/references/decisions.md", "fsharp")
        lane("fsharp", "dotnet", {"Example.fs": fs, "test.fsx": '''
#load "Example.fs"
open OrderDomain
assert (quantity 0 = Error NonPositive)
assert (quantity -1 = Error NonPositive)
match quantity 2 with
| Ok q -> assert (quantityValue q = 2); assert (description (Submitted q) = "submitted:2")
| Error _ -> failwith "valid rejected"
assert (description Draft = "draft")
assert (description Cancelled = "cancelled")
'''}, [["dotnet", "fsi", "--exec", "test.fsx"]])
        cs = snippet(language + "csharp/functional-csharp/references/decisions.md", "csharp")
        lane("csharp", "dotnet", {"Example.cs": cs, "Program.cs": '''
using Example;
if (Quantities.Parse(0) is not Rejected || Quantities.Parse(-1) is not Rejected)
    throw new System.Exception("invalid accepted");
if (Quantities.Parse(2) is not Accepted { Value: 2 }) throw new System.Exception("valid rejected");
''', "Example.csproj": '<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>net10.0</TargetFramework><OutputType>Exe</OutputType></PropertyGroup></Project>'},
             [["dotnet", "run", "--project", "Example.csproj", "-p:RestoreIgnoreFailedSources=true"]])
        bash = snippet("skills/automation/bash/idiomatic-bash/references/cleanup.md", "bash")
        lane("bash", "bash", {"example.sh": bash}, [["bash", "-n", "example.sh"], ["bash", "example.sh"]])
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require", default="python,javascript,bash", help="comma-separated lanes that cannot be unavailable")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    results = check()
    report = {"scope": "Complete Markdown snippets plus boundary cases; no full Assay or mobile qualification", "results": results}
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + "\n")
    for row in results:
        print(f"{row['language']}: {row['status']}")
        if row["status"] == "Fail":
            print(json.dumps(row, indent=2))
    required = set(filter(None, args.require.split(",")))
    known = {row["language"] for row in results}
    return int(bool(required - known) or any(r["status"] == "Fail" or (r["language"] in required and r["status"] != "Pass") for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
