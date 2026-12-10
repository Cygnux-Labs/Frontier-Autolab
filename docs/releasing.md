# Releasing

A tag `v<version>` on main publishes that version to PyPI. The workflow ([ci.yml](../.github/workflows/ci.yml)) runs
the tests on Python 3.9 and 3.12, checks the tag matches `setup.cfg`, builds the package, installs it in a clean
environment and runs it (`autolab ask` on the offline model, `autolab serve` answering), then publishes by PyPI's
trusted publishing: no token is stored anywhere.

## Once

On pypi.org (an account with two-factor sign-in): Your account, Publishing, add a pending publisher for GitHub:

| Field | Value |
| --- | --- |
| PyPI project name | `frontier-autolab` |
| Owner | `Cygnux-Labs` |
| Repository name | `Frontier-Autolab` |
| Workflow name | `ci.yml` |
| Environment name | `pypi` |

The first publish creates the project and turns the pending publisher into its publisher. The `pypi` environment
appears in the repository's settings after the first release run; limit it to tags `v*` there.

## Each release

1. On a branch: the new version in `setup.cfg` and `CITATION.cff`, and a `CHANGELOG.md` section with the same version
   listing what changed. Open a pull request and merge it on green CI.
2. Tag main, only if main's version is the one you mean:

   ```sh
   V=0.2.1; git fetch origin && git show origin/main:setup.cfg | grep -qx "version = $V" && git tag "v$V" origin/main && git push origin "v$V"
   ```

3. Watch the run (`gh run watch`). A failed test, a tag that doesn't match, or a package that doesn't install and run
   stops it before PyPI.
4. Check it as a person would: pypi.org/project/frontier-autolab shows the version, and in a fresh environment
   `pip install frontier-autolab==<version>` then `autolab ask "How many mid-sized firms are in the first target region?"`
   prints `"status": "completed"`.
5. Publish the GitHub release with the changelog section as its notes: `gh release create v<version> --notes-file <file>`.
6. Check every other place that names a version or an install line: README, [install.md](install.md),
   [agent-install.md](agent-install.md), `CITATION.cff`, and the paper.
