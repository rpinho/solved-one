# Check it yourself

I use the same verifier locally and in GitHub Actions. Start with Git and Python 3.12 or later. Software problems also need Docker.

```sh
git clone https://github.com/rpinho/solved-one.git
cd solved-one
```

Choose a problem in the [verification index](https://rpinho.github.io/solved-one/verify/). Each row has its local command and check evidence. For example, replay the current Erdős #142 record with:

```sh
tools/run_ci_local.sh controls --problem erdos-142
```

Replace `erdos-142` with any problem directory name. To check a historical result, first check out its recording commit. For a new file, use the candidate command in the problem statement.

For a public witness, the controls invoke the problem verifier in baseline mode, try a duplicate, and run the problem’s negative controls. For a withheld certificate, the published source supplies the incumbent. CI exercises the threshold with synthetic controls. An open problem can have a replayable baseline. For a paused software problem, read the printed skips.

For software submissions, CI checks the allowed patch scope, output equivalence, pinned tests and the paired timing margin on the hosted workload. Local timing depends on the machine. For all submissions, CI checks the author and one-file diff and verifies the candidate against the current record. Follow the PR’s **solved-one / verify** status to its verification run.

The problem page links the recording commit or its run and the available control replay. A failed or pending workflow shows its reported status. An upstream PR documents the cited work. [Control runs](https://github.com/rpinho/solved-one/actions/workflows/controls.yml) · [Submission rules](CONTRIBUTING.md)
