# Source and adaptations

Original orchestration guidance for this collection. It composes the maintained [review-software-change](../review-software-change/SKILL.md) and [verify-software-change](../verify-software-change/SKILL.md) workflows around the actual Git comparison. The optional local-hook example follows the [pre-commit configuration reference](https://pre-commit.com/#repository-local-hooks) and uses this repository's deterministic validator as an illustrative entry. No hook is installed by this skill.

History editing follows Git's [interactive rebase](https://git-scm.com/docs/git-rebase), [commit](https://git-scm.com/docs/git-commit), [range comparison](https://git-scm.com/docs/git-range-diff) and [push lease](https://git-scm.com/docs/git-push) documentation.
