# MorAz Local Reproduction Runbook

Status: prepared; **not executed** in this repository or the user's machine.

## Upstream identity

- Repository: https://github.com/berkeozenc/MorAz
- Branch: `master`
- Pinned commit inspected: `3c9b0e3b3af381ab45945dfe75f35fd1d0b3e4ba`
- Last commit date: 2018-04-24
- Build system: Makefile + HFST CLI
- Upstream repository has no visible LICENSE file; do not copy or redistribute source without permission/license clarification.

## 1. Check HFST in WSL

Run in Ubuntu/WSL:

```bash
for tool in hfst-lexc hfst-twolc hfst-compose-intersect hfst-invert hfst-fst2fst hfst-optimized-lookup; do
  printf '%-28s' "$tool"
  command -v "$tool" || true
done
```

If the tools are missing, Ubuntu package metadata currently identifies the package as `hfst`. Install it with:

```bash
sudo apt-get update
sudo apt-get install -y hfst make git
```

Then record versions:

```bash
hfst-lexc --version
hfst-twolc --version
hfst-compose-intersect --version
```

HFST download/install reference: https://hfst.github.io/downloads/

## 2. Clone exact upstream revision

```bash
mkdir -p ~/anc-third-party
cd ~/anc-third-party
git clone https://github.com/berkeozenc/MorAz.git
cd MorAz
git checkout 3c9b0e3b3af381ab45945dfe75f35fd1d0b3e4ba
git rev-parse HEAD
git status --short
```

The reported `git rev-parse HEAD` must equal the pinned commit above. Keep this checkout separate from the ANC repository; do not patch upstream files during the first reproduction.

## 3. Build

```bash
make comp
```

Expected output artifacts include `az.hfst`, `az.inv.hfst`, `az.ol`, and `az.inv.ol`. These are expectations based on the Makefile targets, not a claim that the build succeeds.

If the build fails, capture the complete first error and the output of:

```bash
make -n comp
hfst-lexc --version
hfst-twolc --version
```

Do not patch source or change tool versions until the first failure is recorded.

## 4. Smoke-test the lookup tools

After a successful build, test one known lexicon item and one inflected form:

```bash
printf 'kitab\nkitablar\nkitabımda\nsuyu\nsuyun\nnəyi\n' | hfst-optimized-lookup az.inv.ol
```

If the installed HFST version expects a different invocation, inspect `hfst-optimized-lookup --help` and record the exact command used.

This smoke test is exploratory only. Preserve every returned analysis, including multiple analyses and no-analysis outputs. Do not infer accuracy from this small batch.

## 5. Report back

Copy the following outputs into the next ANC work session:

1. HFST tool versions.
2. Exact pinned commit from `git rev-parse HEAD`.
3. Full `make comp` result (success or first failure).
4. Raw lookup output for the six smoke-test tokens.
5. OS/WSL version.

## Scope and safety

This procedure runs a third-party morphological transducer locally. It does not integrate MorAz into AZERLANG, does not grant permission to reuse its source, and does not make MorAz a dependency of ANC. The initial objective is reproducibility and evidence collection only.
