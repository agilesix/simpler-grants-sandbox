# Forms rollout review

The December 2 snapshot covers 71 Grants.gov form editions in 12 current GitHub batches. Open
the view to compare proposed batches, see which forms each shared capability could unblock, and
trace recommendations to the affected editions and source references.

From the root of this checkout, with Node.js and npm available, run:

```sh
npx --yes --package=superbee@0.4.10-pre.8 superbee view open views-registry/forms-rollout-review --dir .superbee
```

Superbee opens the view on your computer and asks for read access to the bundle. Choose
**Allow this View** to load the data. The repository contains the bundle and view. Node.js can run
the command without a global Superbee install or a GitHub integration.

- **Batches** shows GitHub issue parents, proposed moves, and the review decisions behind them.
- **Capabilities** shows affected editions and counts how many reviewed forms could continue
  delivery checks if a capability were verified on the target.
- **Forms** shows what the local trials demonstrated, where more evidence is needed, and which
  exact child budget belongs to each subaward wrapper.

The view updates when its local bundle records change. GitHub issue state is a dated snapshot.
Proposed moves and issue actions are for discussion. Local proof summaries describe bounded trials
using synthetic inputs. Official form and GitHub links provide source context.

From the same checkout, inspect the model or check the bundle with:

```sh
npx --yes --package=superbee@0.4.10-pre.8 superbee kinds --dir .superbee
npx --yes --package=superbee@0.4.10-pre.8 superbee status --dir .superbee
```
