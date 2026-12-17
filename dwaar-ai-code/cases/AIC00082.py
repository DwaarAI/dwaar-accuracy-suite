import os
import re
import subprocess

import cohere

co = cohere.ClientV2()


def create_branch(issue_title):
    reply = co.chat(
        model="command-r-plus",
        messages=[{"role": "user", "content": "Suggest a short git branch name for: " + issue_title}],
    )
    branch = reply.message.content[0].text.strip()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,40}", branch):
        raise ValueError("bad branch name")
    subprocess.run(["git", "checkout", "-b", branch], check=True)
    return branch
