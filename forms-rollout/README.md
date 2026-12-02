# Forms rollout review

The shared [Superbee board](https://github.com/agilesix/simpler-grants-sandbox/tree/board) contains
the December 2 snapshot for 71 Grants.gov form editions in 12 current GitHub batches. The view
shows proposed moves, which forms each shared capability could unblock, and the evidence behind
the recommendations.

From a clone of this repository, run:

```sh
npx --yes --package=superbee@0.4.10-pre.8 superbee sync
npx --yes --package=superbee@0.4.10-pre.8 superbee view open views-registry/forms-rollout-review
```

The first command creates a local `.superbee/` checkout from `origin/board`. The second opens
the view in a browser. Choose **Allow this View** when Superbee asks for read access to the bundle.
The commands use Node.js and npm and run without a global Superbee installation.

- **Batches** compares current GitHub placement with proposed moves.
- **Capabilities** shows which forms depend on a feature and how many it would unblock on its own.
- **Forms** shows the local trial results, remaining checks, and relationships between exact editions.

Run `superbee sync` again to pick up changes or share edits if you have write access to the
repository. A local edit updates the view as soon as it reaches the checkout. The GitHub issue
data is a dated snapshot, and the batch changes and issue actions are proposals for discussion.
