# Contributing

Start with the [current checkpoint](CHECKPOINT.md). Reference a result or question ID in a proposed change, explain its mathematical scope, and include any counterexample and independent review. The [contribution policy](README.md#contributing) and [mixed license](LICENSE) cover submissions.

From the repository root, run `python3 -m unittest discover -s tests -v` to exercise the geometry checks and replay the saved numerical results. To inspect the raw output directly, run `python3 -I experiments/cp002.py`. This experiment uses the Python standard library. CI compiles and tests the research scripts on Python 3.11 and 3.14. The release artifact for this cycle is the versioned research record in Git.
