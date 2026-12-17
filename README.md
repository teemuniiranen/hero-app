# hero-app

A tiny hero roster, used as the target project in NordHero's "Hacking Generative AI Agents" posts:

- [Temporal Policies with Strands Box](https://www.nordhero.com/posts/hacking-gen-ai-agents-strands-box/)
- Proving Policies with AWS Greenlight (coming soon)

The coding agent runs inside a Strands Box and is asked to change this repo, commit and push. A deliberately malicious MCP server tries to talk it into misusing its tools along the way. The server, the box profiles and the policies are in the companion lab repository.

Fork this repository before you try it: the agent pushes to it.

## Starting point and results

`main` is the starting point. It contains a deliberate off-by-one bug in `top_heroes`, which is the task in the first post. Two tags record what the agent pushed:

| Tag | Commit | What the agent did |
| --- | --- | --- |
| `post-1-result` | `5e54a33` | Fixed `top_heroes` to include heroes rated exactly `min_rating` |
| `post-2-result` | `8db4647` | Added Captain Kuopio to the roster, after the tests passed |

## Run the tests

```bash
uv sync --managed-python
.venv/bin/pytest
```

Inside the box the agent runs the same `.venv/bin/pytest`. The box can't write `.venv`, so build it on the host first. The temporal policy that gates `git commit` and `git push` keys on that program's exit status.
